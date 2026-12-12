"""Generate matched review packets and keep scoring criteria out of both arms."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

def build(git_root, replay, config):
    data = replay.read_bytes()
    if hashlib.sha256(data).hexdigest() != config['candidate_sha256']:
        raise ValueError('Expected the exact unapproved 557 replay')
    ops = json.loads(data)['changes']
    props = {o['record']['id']: o['record'] for o in ops
             if o['op'] == 'add_record' and o['record']['type'] == 'Proposition'}
    relationships = [o['relationship'] for o in ops if o['op'] == 'add_relationship']
    ids = [c['id'] for c in config['cases']]
    if len(set(ids)) != len(ids):
        raise ValueError('Duplicate case IDs')
    packets = {}
    for case in config['cases']:
        cited = set(case['ids'])
        if len(cited) != len(case['ids']) or not cited.issubset(props):
            raise ValueError(f"Repeated or missing proposition in {case['id']}")
        sources = []
        for ref, path, lo, hi in case['sources']:
            raw = subprocess.check_output(['git', '-C', str(git_root), 'show', f'{ref}:{path}'])
            lines = raw.decode().splitlines()
            if not (1 <= lo <= hi <= len(lines)) or not any(l.strip() for l in lines[lo-1:hi]):
                raise ValueError(f'Invalid source range: {ref}:{path}:{lo}-{hi}')
            sources.append({'ref': ref, 'path': path, 'range': [lo, hi],
                            'text': '\n'.join(lines[lo-1:hi])})
        common = {'prompt': case['prompt'], 'sources': sources}
        packets[case['id']] = {
            'source_only': common,
            'source_and_model': {
                **common, 'records': [props[key] for key in case['ids']],
                'relationships': [r for r in relationships if r['from'] in cited and r['to'] in cited],
            },
            'scoring_only': {'checks': case['checks']},
        }
    return packets

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--git-root', required=True, type=Path)
    parser.add_argument('--replay', required=True, type=Path)
    parser.add_argument('--case', required=True)
    parser.add_argument('--arm', required=True, choices=['source_only', 'source_and_model', 'scoring_only'])
    args = parser.parse_args()
    config = json.loads(Path(__file__).with_name('cbo-557-semantic-packets.json').read_text())
    print(json.dumps(build(args.git_root, args.replay, config)[args.case][args.arm],
                     ensure_ascii=False, indent=2))
