"""Check proposal locators at their declared immutable sources, not their meaning."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess

def check(git_root, manifest_root, replay_path):
    from scl.service import ModelService
    ops = json.loads(replay_path.read_text())['changes']
    sources = {}
    for source in [*ModelService(manifest_root).storage.load().sources,
                   *(o['source'] for o in ops if o['op'] == 'declare_source')]:
        if source['alias'] in sources:
            raise ValueError(f"Repeated source alias {source['alias']}")
        sources[source['alias']] = source
    locators = set()
    for o in ops:
        for md in (o.get('record', {}).get('metadata', {}),
                   o.get('patch', {}).get('metadata', {})):
            locators.update(md.get('evidence', []))
            ep = md.get('epistemic', {})
            locators.update(ep.get('attribution', []))
            for warrant in ep.get('warrants', []):
                locators.update(warrant.get('grounds', []))
        for q in (o.get('question', {}), o.get('patch', {})):
            locators.update(s for s in q.get('Evidence', '').split('; ') if s)

    def git(*args):
        return subprocess.check_output(['git', '-C', str(git_root), *args], text=True)

    count, errors, cache = Counter(), [], {}
    for loc in sorted(locators):
        try:
            alias, spec = loc.split(':', 1)
            path, sep, fragment = spec.partition('#')
            source = sources[alias]
            if path != source['path']:
                raise ValueError('locator and alias paths differ')
            ref = source['ref']
            if not re.fullmatch('[0-9a-f]{40}', ref):
                raise ValueError('source is not an immutable Git object ID')
            if alias not in cache:
                kind = git('cat-file', '-t', ref).strip()
                if kind == 'blob':
                    # This historical alias pins CBO 2.8.1 by blob, not commit.
                    historical_ref = 'edf1519b8d8a66c56873967009aea9eb31e07beb'
                    if alias != 'cbo-second-edition' or git('rev-parse', f'{historical_ref}:{path}').strip() != ref:
                        raise ValueError('historical blob is not registered at this path')
                    cache[alias] = git('cat-file', '-p', ref).splitlines()
                elif kind == 'commit':
                    cache[alias] = git('show', f'{ref}:{path}').splitlines()
                else:
                    raise ValueError(f'unexpected Git object type {kind}')
            lines = cache[alias]
            if (m := re.fullmatch(r'L(\d+)(?:-L(\d+))?', fragment)):
                lo, hi = int(m[1]), int(m[2] or m[1])
                if not (1 <= lo <= hi <= len(lines) and any(l.strip() for l in lines[lo-1:hi])):
                    raise ValueError('empty or invalid line span')
                count['line spans'] += 1
            elif fragment:
                if not any(fragment.casefold() in l.casefold() for l in lines):
                    raise ValueError('text anchor not found')
                count['text anchors'] += 1
            elif not sep:
                count['whole source'] += 1
            else:
                raise ValueError('empty fragment')
        except (KeyError, ValueError, subprocess.CalledProcessError) as exc:
            errors.append({'locator': loc, 'reason': str(exc)})
    return {'declared aliases': len(sources), 'distinct locators': len(locators),
            'resolved aliases': len(cache), 'counts': dict(count), 'errors': errors}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ('--git-root', '--manifest-root', '--replay'):
        parser.add_argument(flag, required=True, type=Path)
    args = parser.parse_args()
    report = check(args.git_root, args.manifest_root, args.replay)
    print(json.dumps(report, indent=2))
    raise SystemExit(bool(report['errors']))
