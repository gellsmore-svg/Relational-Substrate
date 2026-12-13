"""Assemble the unapproved CBO/RS 499-operation checkpoint to stdout.

Run from the RS review checkout with the reviewed SCL libraries:
  PYTHONPATH=/path/to/SCL/src/tooling python meta/iomr-inputs/rs/assemble-cbo-current-review.py > /tmp/cbo-review.json

Pass --checkpoint 508 to include the B2→B3 and factor-use overlays,
or --checkpoint 516 to include the M2.7 reconciliation as well.
Pass --checkpoint 519 or 520 for the Chapter 3 and Chapter 16 overlays.
Pass --checkpoint 522 for the Chapter 9 clock review, or 525 to add the
Chapter 4, 5 and 8 source-scope review. Use 529 or 531 for finite-model
warrants, and 544 to include the three programme-local requirements.
Add --correct-optical-anchors to --checkpoint 544 to use the corrected
optical citation ranges. Pass --checkpoint 545 to include those ranges and
pin eight questions to the 2.8.2 decision register. Checkpoints 546 and
547 add the Chapter 3 dependency and scriptural warrant respectively.
Checkpoint 548 includes the historical-status reconciliation and the
spatiality scope. Earlier replays remain unchanged.
Without a checkpoint option this emits the original 499-operation checkpoint.

SCL replay ref: b771e31fc4d9da619f1bdb3c08bb36d9865165be.
This assembles a review input. It does not validate, apply or approve it.
The CBO 2.8.2 source pin and the earlier 486-operation checkpoint stay intact.
"""
import argparse
import copy
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

DIRECTORY = Path('meta/iomr-inputs/rs')
BASE = ('assemble-rs-review.py', 'a83024c0763e54eae98215a1e9f4da488270e494')
OVERLAYS = (
    ('cbo-ch02-10-epistemic-coverage-amendment.json', '744e22146d2b43079a7cb18ad910443f34413991', 491),
    ('cbo-appendix-b-candidate-amendment.json', 'b436a3db624252ed7528763155f3d43ea1f260ce', 496),
    ('cbo-e12-question-amendment.json', 'a66ce4b07565dc6261a97bdde5031bb26de20bbd', 499),
)

def pinned_bytes(path, expected):
    data = path.read_bytes()
    sha = hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()
    if sha != expected:
        raise ValueError(f'Input drift at {path.name}: expected {expected}, found {sha}')
    return data

def index(ops, operation, key, id_field):
    result = {}
    for op in ops:
        if op['op'] != operation:
            continue
        node = op[key]
        identifier = node[id_field]
        if identifier in result:
            raise ValueError(f'Duplicate {operation}: {identifier}')
        result[identifier] = node
    return result

def replace_fields(lookup, replacements):
    for key, fields in replacements.items():
        for field, value in fields.items():
            node = lookup[key]
            *parents, leaf = field.split('.')
            for part in parents:
                node = node[part]
            if leaf not in node:
                raise ValueError(f'Unexpected replacement of absent field: {key}.{field}')
            node[leaf] = value

def assemble(root, checkpoint=499):
    from scl.foundations import foundation_violation
    from scl.service import ModelService

    base_path = root / DIRECTORY / BASE[0]
    pinned = pinned_bytes(base_path, BASE[1])
    namespace = {'__file__': str(base_path), '__name__': 'revision_pinned_base'}
    exec(compile(pinned, str(base_path), 'exec'), namespace)
    ops = namespace['assemble'](root)['changes']
    for name, sha, expected_count in OVERLAYS:
        delta = json.loads(pinned_bytes(root / DIRECTORY / name, sha))
        replace_fields(index(ops, 'add_record', 'record', 'id'), delta.get('record_field_replacements', {}))
        replace_fields(index(ops, 'add_question', 'question', 'Question'), delta.get('question_field_replacements', {}))
        ops.extend(delta['changes'])
        if len(ops) != expected_count:
            raise ValueError(f'Expected {expected_count} operations after {name}, found {len(ops)}')

    index(ops, 'add_record', 'record', 'id')
    index(ops, 'add_relationship', 'relationship', 'id')
    index(ops, 'declare_source', 'source', 'alias')
    questions = index(ops, 'add_question', 'question', 'Question')
    e12 = Counter(
        anchor.rsplit('#L', 1)[-1]
        for question in questions.values() if question['Status'] == 'open'
        for anchor in question['Evidence'].split('; ')
        if anchor.startswith('cbo282-appendix-e12:')
    )
    if len(questions) != 25 or e12 != Counter({'652': 1, '653': 1, '654': 1, '655': 1}):
        raise ValueError('Unexpected question count or missing/duplicate open E.12 source')

    # The 508 checkpoint extends rather than replaces the earlier replay.
    title = 'CBO and RS model review: 11 December checkpoint'
    if checkpoint >= 508:
        extension = (
            ('b2-b3-warrant-candidate-amendment.json', 'd2755445a24a5399b5454526f98d1fd06c23a597', 505),
            ('coherence-factor-admission-candidate-amendment.json', '99fa207ec33c00f15bce16c64351ccc8026ee367', 508),
        )
        for filename, oid, count in extension:
            delta = json.loads(pinned_bytes(root / DIRECTORY / filename, oid))
            records = index(ops, 'add_record', 'record', 'id')
            protected = (delta.get('checks', {}).get('unchanged', []) if count == 505 else
                         [key for key in records if key.startswith('proposition-')])
            before = {key: copy.deepcopy(records[key]) for key in protected}
            replace_fields(records, delta['record_field_replacements'])
            ops.extend(delta['changes'])
            after = index(ops, 'add_record', 'record', 'id')
            if len(ops) != count or any(after[key] != value for key, value in before.items()):
                raise ValueError(f'Count or protected proposition mismatch after {filename}')
        index(ops, 'declare_source', 'source', 'alias')
        index(ops, 'add_relationship', 'relationship', 'id')
        index(ops, 'add_question', 'question', 'Question')
        if checkpoint >= 516:
            delta = json.loads(pinned_bytes(
                root / DIRECTORY / 'cbo-m27-reconciled-candidate-amendment.json',
                '430bf24f33391dd690ddab001fc1969a01a29717'))
            replace_fields(index(ops, 'add_record', 'record', 'id'), delta['record_field_replacements'])
            replace_fields(index(ops, 'add_question', 'question', 'Question'), delta['question_field_replacements'])
            ops.extend(delta['changes'])
            if len(ops) != 516:
                raise ValueError('Unexpected operation count after M2.7 reconciliation')
            index(ops, 'add_record', 'record', 'id')
            index(ops, 'add_relationship', 'relationship', 'id')
            index(ops, 'add_question', 'question', 'Question')
        follow_up = (
            ('cbo-physical-foundation-candidate-amendment.json', 'ed71b903358ecb9bf714681e4f29df80c227a64f', 519, 26),
            ('cbo-ch16-closing-synthesis-amendment.json', '12946824b612bfadd9802ccf28a23bdd3cb98ffc', 520, 26),
            ('cbo-ch09-clock-scope-amendment.json', 'c2bffb44bfa477375468c83d67d0a16afcd72b51', 522, 26),
            ('cbo-ch04-05-08-scope-amendment.json', '1b80917dd65b54beac914e2f0562c0185bd0ce7f', 525, 26),
        )
        for filename, oid, count, expected_questions in follow_up:
            if checkpoint < count:
                break
            delta = json.loads(pinned_bytes(root / DIRECTORY / filename, oid))
            if delta['rehearsal']['operations'] != count:
                raise ValueError(f'Unexpected rehearsal size for {filename}')
            records = index(ops, 'add_record', 'record', 'id')
            epistemic = {
                key: (copy.deepcopy(item['metadata']['epistemic']['warrants']),
                      item['metadata']['epistemic']['adoption'])
                for key, item in records.items() if 'epistemic' in item['metadata']
            }
            replace_fields(records, delta['record_field_replacements'])
            question_lookup = index(ops, 'add_question', 'question', 'Question')
            replace_fields(question_lookup, delta.get('question_field_replacements', {}))
            ops.extend(delta['changes'])
            if len(ops) != count or any(value != (
                records[key]['metadata']['epistemic']['warrants'],
                records[key]['metadata']['epistemic']['adoption']
            ) for key, value in epistemic.items()):
                raise ValueError(f'Count, warrant or adoption changed after {filename}')
            index(ops, 'declare_source', 'source', 'alias')
            index(ops, 'add_relationship', 'relationship', 'id')
            if len(index(ops, 'add_question', 'question', 'Question')) != expected_questions:
                raise ValueError(f'Unexpected question count after {filename}')
        research = (
            ('cbo-gt-e056-warrant-amendment.json', '2e2138e7f6400d96ff5cc8f71a7e22410669da20', 529, {'proposition-cbo-e-056'}),
            ('cbo-gt-e057-g1-warrant-amendment.json', '0b5028a2ca08bb2fc74a5eb6400bc2898b4ac364', 531, {'proposition-cbo-e-057'}),
            ('rs-programme-local-research-amendment.json', '7a3b2a24dc0309c3313b332fd39a8ddfab4362b2', 544, set()),
        )
        for filename, oid, count, expected_warrant_changes in research:
            if checkpoint < count:
                break
            delta = json.loads(pinned_bytes(root / DIRECTORY / filename, oid))
            records = index(ops, 'add_record', 'record', 'id')
            before = {key: copy.deepcopy(record['metadata']['epistemic']) for key, record in records.items()
                      if 'epistemic' in record['metadata']}
            replace_fields(records, delta.get('record_field_replacements', {}))
            amended = {key for key, e in before.items()
                       if records[key]['metadata']['epistemic']['warrants'] != e['warrants']}
            if amended != expected_warrant_changes or any(
                records[key]['metadata']['epistemic']['adoption'] != e['adoption'] for key, e in before.items()
            ):
                raise ValueError(f'Unexpected warrant or adoption changes after {filename}')
            if count == 544:
                requirements = [op['record'] for op in delta['changes'] if op['op'] == 'add_record']
                if len(requirements) != 3 or any(
                    item['type'] != 'Requirement' or item['status'] != 'proposed' or
                    item['metadata']['authority'] != {'context': 'realisation-research', 'kind': 'realisation'}
                    for item in requirements
                ):
                    raise ValueError('Expected exactly three proposed research-local requirements')
            ops.extend(delta['changes'])
            if len(ops) != count or delta['rehearsal']['operations'] != count:
                raise ValueError(f'Unexpected operation count after {filename}')
            index(ops, 'add_record', 'record', 'id')
            index(ops, 'declare_source', 'source', 'alias')
            index(ops, 'add_relationship', 'relationship', 'id')
            if len(index(ops, 'add_question', 'question', 'Question')) != 26:
                raise ValueError(f'Unexpected question count after {filename}')
        title += f' ({checkpoint} operations)'

    # Keep existing classifications even when the live projection is missing.
    # Validation, not this script, determines whether the target supports them.
    snapshot = ModelService(root).storage.load()
    nodes = dict(snapshot.by_id)
    links = {link['id']: link for link in snapshot.relationships}
    for op in ops:
        if foundation_violation(snapshot, op, nodes, links):
            op['foundation_change'] = True
        if op['op'] == 'add_record':
            nodes[op['record']['id']] = op['record']
        if op['op'] == 'add_relationship':
            links[op['relationship']['id']] = op['relationship']
    return {'title': title, 'changes': ops}


def correct_optical_anchors(root, proposal):
    """Apply the reviewed locator-only delta to the exact pinned 544 replay."""
    delta = json.loads(pinned_bytes(
        root / DIRECTORY / 'cbo-optical-exact-anchor-correction.json',
        '9927e0ee80923812b9aeaa66289fc6f8d6aa8c85'))
    digest = hashlib.sha256(render(proposal).encode()).hexdigest()
    if digest != delta['input_544_sha256'] or delta['changes']:
        raise ValueError('Optical anchor correction requires the exact 544-operation replay')
    ops = proposal['changes']
    records = index(ops, 'add_record', 'record', 'id')
    expected = {
        'proposition-cbo-e-164': (('#L6', '#L7'), '#L7-L8'),
        'proposition-cbo-e-165': (('#L12', '#L13'), '#L13-L14'),
        'proposition-cbo-e-166': (('#L17', '#L18'), '#L18-L19'),
    }
    prefix = 'rs-optical-warrant-pilot:meta/iomr-inputs/rs/tcr-optical-warrant-pilot.md'
    fields = delta['record_field_replacements']
    if set(fields) != set(expected):
        raise ValueError('Unexpected optical correction record')
    def correct_tree(value, old, new):
        if isinstance(value, str):
            return prefix + new if value in {prefix + locator for locator in old} else value
        if isinstance(value, list):
            items = [correct_tree(item, old, new) for item in value]
            return [item for i, item in enumerate(items)
                    if item != prefix + new or item not in items[:i]]
        if isinstance(value, dict):
            return {key: correct_tree(item, old, new) for key, item in value.items()}
        return value
    before = {key: copy.deepcopy(records[key]) for key in expected}
    replace_fields(records, fields)
    for key, (old, new) in expected.items():
        want = correct_tree(before[key], old, new)
        if records[key] != want or records[key] == before[key]:
            raise ValueError(f'Optical edit is not locator-only for {key}')
    return proposal


def amend_question_provenance(root, proposal):
    """Use exact 2.8.2 decision-register anchors without resolving any questions."""
    delta = json.loads(pinned_bytes(
        root / DIRECTORY / 'cbo-545-question-provenance-amendment.json',
        'eee0cadf03ac9ef51123a22c3054d7f51b6d0b14'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_544_corrected_sha256']:
        raise ValueError('Question provenance requires the exact corrected 544 replay')
    ops = proposal['changes']
    questions = index(ops, 'add_question', 'question', 'Question')
    fields = delta['question_field_replacements']
    if len(fields) != 8 or any(
        'Evidence' not in edits or set(edits) - {'Evidence', 'Context'}
        for edits in fields.values()
    ):
        raise ValueError('Unexpected question-provenance replacement')
    if (len(delta['changes']) != 1 or delta['changes'][0]['op'] != 'declare_source'
            or delta['changes'][0]['source']['alias'] != 'cbo282-author-decisions'):
        raise ValueError('Expected only the author-decision source declaration')
    replace_fields(questions, fields)
    ops.extend(delta['changes'])
    index(ops, 'declare_source', 'source', 'alias')
    if len(ops) != 545 or len(questions) != 26:
        raise ValueError('Unexpected question-provenance replay size')
    proposal['title'] = 'CBO question-provenance review (545 operations)'
    return proposal


def amend_chapter_three(root, proposal, checkpoint):
    """Replay the scoped dependency and optionally the scriptural warrant."""
    digest = hashlib.sha256(render(proposal).encode()).hexdigest()
    dep = json.loads(pinned_bytes(root / DIRECTORY / 'cbo-546-ch03-dependency-amendment.json', '381f50e5b599bd27918df884a04177a65f916641'))
    if digest != dep['input_545_sha256']:
        raise ValueError('Chapter 3 changes require the exact 545 replay')
    ops = proposal['changes']
    ops.extend(dep['changes'])
    links = index(ops, 'add_relationship', 'relationship', 'id')
    expectation = dep['review_expectations']
    dependants = {r['from'] for r in links.values()
                  if r['type'] == 'depends_on' and r['to'] == expectation['withhold']}
    if dependants != set(expectation['reconsider_exclusion']) or dependants.intersection(expectation['do_not_retract']):
        raise ValueError('Unexpected scope of Chapter 3 dependency')
    proposal['title'] = 'CBO Chapter 3 dependency pilot (546 operations)'
    if checkpoint == 547:
        src = json.loads(pinned_bytes(root / DIRECTORY / 'cbo-547-ch03-theological-source-amendment.json', '3a942934444deb40a25cf338c16576715e968e20'))
        if digest != src['input_545_sha256']:
            raise ValueError('Chapter 3 warrant requires the exact 545 replay')
        items = index(ops, 'add_record', 'record', 'id')
        fields = src['record_field_replacements']
        target = 'proposition-cbo-e-027'
        if set(fields) != {target} or set(fields[target]) != {
            'metadata.evidence', 'metadata.epistemic.attribution', 'metadata.epistemic.warrants'
        }:
            raise ValueError('Unexpected Chapter 3 warrant scope')
        replace_fields(items, fields)
        e = items[target]['metadata']['epistemic']
        grounds = {ref for warrant in e['warrants'] for ref in warrant['grounds']}
        if (e['adoption'] != 'adopted' or e['statement_type'] != 'premise'
                or {warrant['kind'] for warrant in e['warrants']} != {'revelation', 'unresolved'}
                or grounds.intersection(e['attribution'])):
            raise ValueError('Chapter 3 changes conflate attribution, warrant or adoption')
        ops.extend(src['changes'])
        index(ops, 'declare_source', 'source', 'alias')
        proposal['title'] = 'CBO Chapter 3 theological source and dependency (547 operations)'
    if len(ops) != checkpoint:
        raise ValueError('Unexpected Chapter 3 replay size')
    return proposal


def amend_history_and_spatiality(root, proposal):
    digest = hashlib.sha256(render(proposal).encode()).hexdigest()
    filenames = (
        ('cbo-historical-standing-reconciliation.json', '2603a8b6acc0cb3030775d7bb429fe5f3b3cfe36',
         'proposition-cbo-e-059', {'metadata.epistemic.adoption', 'metadata.epistemic.applicability'}),
        ('cbo-548-substrate-spatiality-amendment.json', '4038f84846d143065ee4d4cb284f7607e6489c2e',
         'proposition-cbo-e-050', {'description', 'metadata.evidence',
                                  'metadata.epistemic.attribution', 'metadata.epistemic.applicability'}),
    )
    ops = proposal['changes']
    records = index(ops, 'add_record', 'record', 'id')
    for name, oid, record_id, allowed in filenames:
        delta = json.loads(pinned_bytes(root / DIRECTORY / name, oid))
        fields = delta['record_field_replacements']
        if digest != delta['input_547_sha256'] or set(fields) != {record_id} or set(fields[record_id]) != allowed:
            raise ValueError(f'Unexpected historical or spatiality amendment in {name}')
        replace_fields(records, fields)
        ops.extend(delta['changes'])
    if (len(ops) != 548 or
            records['proposition-cbo-e-059']['metadata']['epistemic']['adoption'] != 'undetermined' or
            records['proposition-cbo-e-050']['metadata']['epistemic']['adoption'] != 'undetermined'):
        raise ValueError('Expected one source and two unresolved records')
    index(ops, 'declare_source', 'source', 'alias')
    proposal['title'] = 'CBO scope of substrate spatiality (548 operations)'
    return proposal

def amend_direct_chapter_sources(root, proposal):
    digest = hashlib.sha256(render(proposal).encode()).hexdigest()
    name = 'cbo-551-identity-carriage-agency-source-amendment.json'
    delta = json.loads(pinned_bytes(root / DIRECTORY / name, '480da32cb93942c4cf641e795e42b637635507f1'))
    changes = delta['changes']
    fields = delta['record_field_replacements']
    if (digest != delta['input_548_sha256'] or len(fields) != 23
            or len(changes) != 3 or {op['op'] for op in changes} != {'declare_source'}):
        raise ValueError('Unexpected 551 chapter-source scope')
    ops = proposal['changes']
    records = index(ops, 'add_record', 'record', 'id')
    for record_id, patch in fields.items():
        if (set(patch) != {'metadata.evidence', 'metadata.epistemic.attribution'}
                or set(records[record_id]['metadata']['evidence']) - set(patch['metadata.evidence'])
                or set(records[record_id]['metadata']['epistemic']['attribution']) - set(patch['metadata.epistemic.attribution'])):
            raise ValueError('Chapter attribution may not remove an existing citation or change warrant')
    replace_fields(records, fields)
    ops.extend(changes)
    index(ops, 'declare_source', 'source', 'alias')
    if len(ops) != 551:
        raise ValueError('Expected three new direct manuscript sources')
    proposal['title'] = 'CBO identity, carriage and agency source review (551 operations)'
    return proposal


def amend_front_and_appendix_sources(root, proposal):
    delta = json.loads(pinned_bytes(root / DIRECTORY / 'cbo-555-front-and-appendix-sources.json', 'e2e6f1a0ec7115d57603d249bb7dac633fac4d82'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_551_sha256']:
        raise ValueError('Front and appendix anchors require the exact 551 replay')
    ops = proposal['changes']
    records = index(ops, 'add_record', 'record', 'id')
    fields = delta['record_field_replacements']
    for record_id, patch in fields.items():
        metadata = records[record_id]['metadata']
        old = {'metadata.evidence': metadata['evidence']}
        if records[record_id]['type'] == 'Proposition':
            old['metadata.epistemic.attribution'] = metadata['epistemic']['attribution']
        if (set(old) != set(patch)
                or any(set(values) - set(patch[field]) for field, values in old.items())
                or any(ref.startswith('cbo282-appd:') for ref in patch['metadata.evidence'])):
            raise ValueError('Expected append-only attribution; bibliography is not evidence')
    replace_fields(records, fields)
    if len(delta['changes']) != 4 or any(o['op'] != 'declare_source' for o in delta['changes']):
        raise ValueError('Expected four additional source declarations only')
    ops.extend(delta['changes'])
    index(ops, 'declare_source', 'source', 'alias')
    if len(ops) != 555:
        raise ValueError('Unexpected front and appendix replay size')
    proposal['title'] = 'CBO preface, divergence, glossary and bibliography review (555 operations)'
    return proposal


def amend_chapter_ten_comparison(root, proposal):
    delta = json.loads(pinned_bytes(root / DIRECTORY / 'cbo-557-ch10-comparative-form-amendment.json', '7e6519b2784aed90ef6d1cd4ec30b9c9a7d023e1'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_555_sha256']:
        raise ValueError('Chapter 10 comparison requires the exact 555 replay')
    ops = proposal['changes']
    fields = delta['record_field_replacements']
    if (set(fields) != {'proposition-cbo-e-030'}
            or any(set(patch) != {'metadata.evidence', 'metadata.epistemic.attribution'} for patch in fields.values())
            or [o['op'] for o in delta['changes']] != ['add_record', 'add_relationship']):
        raise ValueError('Unexpected Chapter 10 scope')
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'add_record', 'record', 'id')
    index(ops, 'add_relationship', 'relationship', 'id')
    if len(ops) != 557:
        raise ValueError('Expected one comparative inference and one dependency')
    proposal['title'] = 'CBO Chapter 10 conditional form comparison (557 operations)'
    return proposal


def amend_fossil_chronology(root, proposal):
    path = root / DIRECTORY / 'cbo-559-fossil-chronology-amendment.json'
    delta = json.loads(pinned_bytes(path, '602e2a66cf06fbb2017752d992464b65d8b9f8f6'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_557_sha256']:
        raise ValueError('Fossil chronology amendment requires the exact 557 replay')
    ops = proposal['changes']
    fields = delta['record_field_replacements']
    if (set(fields) != {'proposition-cbo-e-098'}
            or set(fields['proposition-cbo-e-098']) != {'metadata.evidence', 'metadata.epistemic.applicability'}
            or [o['op'] for o in delta['changes']] != ['declare_source', 'add_record']):
        raise ValueError('Expected a separate bounded inference without deciding E-098')
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'add_record', 'record', 'id')
    index(ops, 'declare_source', 'source', 'alias')
    if len(ops) != 559:
        raise ValueError('Expected one source and one scoped chronology inference')
    proposal['title'] = 'CBO bounded fossil chronology for open RS-D01 (559 operations)'
    return proposal


def amend_b2_organisational_novelty(root, proposal):
    path = root / DIRECTORY / 'cbo-560-b2-organisational-novelty-amendment.json'
    delta = json.loads(pinned_bytes(path, '2338bfb1ae8b877d2d8cac4b45f5c56399d5072f'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_559_sha256']:
        raise ValueError('Organisational novelty requires the exact 559 replay')
    ops = proposal['changes']
    fields = delta['record_field_replacements']
    if ({key: set(patch) for key, patch in fields.items()} != {
            'proposition-cbo-e-156': {'metadata.evidence', 'metadata.epistemic.warrants'},
            'proposition-cbo-e-168': {'metadata.evidence', 'metadata.epistemic.applicability'},
        } or [o['op'] for o in delta['changes']] != ['declare_source']):
        raise ValueError('Expected scoped positive evidence without deciding B2 origination')
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'declare_source', 'source', 'alias')
    if len(ops) != 560:
        raise ValueError('Expected one additional source')
    proposal['title'] = 'CBO Chapter 11 organisational novelty warrant (560 operations)'
    return proposal


def amend_bounded_search_provenance(root, proposal):
    path = root / DIRECTORY / 'cbo-561-bounded-search-provenance-amendment.json'
    delta = json.loads(pinned_bytes(path, '94e963db22c104bc1b3295595bf858e8b60ff2c3'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_560_sha256']:
        raise ValueError('Bounded search provenance requires the exact 560 replay')
    ops = proposal['changes']
    fields = delta['record_field_replacements']
    scope = {'metadata.evidence', 'metadata.epistemic.applicability'}
    if ({key: set(patch) for key, patch in fields.items()} != {
            'proposition-cbo-e-158': scope | {'metadata.epistemic.warrants'},
            'proposition-cbo-e-160': scope, 'proposition-cbo-e-167': scope,
        } or [o['op'] for o in delta['changes']] != ['declare_source']):
        raise ValueError('Expected documentary warrant only for the result of the reported search')
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'declare_source', 'source', 'alias')
    if len(ops) != 561:
        raise ValueError('Expected one additional research record source')
    proposal['title'] = 'CBO bounded search and expectation calibration (561 operations)'
    return proposal


def amend_creation_sustaining_governance(root, proposal):
    if hashlib.sha256(render(proposal).encode()).hexdigest() != '08e2f779e8e867dedffbcd22219b5a646a082e6c390d0843715258b9347f3352':
        raise ValueError('Creation/governance scope requires the exact 561 replay')
    name = 'cbo-creation-sustaining-governance-amendment.json'
    delta = json.loads(pinned_bytes(root / DIRECTORY / name, 'c3115745d10568efcfeba38e503b11bbd00555be'))
    affected = 'proposition-created-world'
    fields = delta['record_field_replacements']
    if (set(delta['update_record_evidence_append']) != {affected}
            or set(fields) != {'proposition-cbo-e-122'}
            or set(fields['proposition-cbo-e-122']) != {'metadata.epistemic.applicability'}
            or delta['changes']):
        raise ValueError('Expected scope-only change and new evidence anchors')
    ops = proposal['changes']
    matches = [op for op in ops if op['op'] == 'update_record' and op['id'] == affected]
    if len(matches) != 1:
        raise ValueError('Expected exactly one created-world update')
    evidence = matches[0]['patch']['metadata']['evidence']
    for locator in delta['update_record_evidence_append'][affected]:
        if locator not in evidence:
            evidence.append(locator)
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    proposal['title'] = 'CBO 561-operation review with creation, sustaining and governance scope'
    return proposal


def amend_ch12_expected_null(root, proposal):
    path = root / DIRECTORY / 'cbo-562-consciousness-prediction-amendment.json'
    delta = json.loads(pinned_bytes(path, 'f519ba63649510d6fa12358d8caea753dd25df8e'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_561_sha256']:
        raise ValueError('Chapter 12 warrant requires the exact 561 replay')
    ops = proposal['changes']
    fields = delta['record_field_replacements']
    if ({key: set(patch) for key, patch in fields.items()} != {
            'proposition-cbo-b3-visual-access-predictions': {
                'metadata.evidence', 'metadata.epistemic.attribution', 'metadata.epistemic.warrants'
            },
        } or [o['op'] for o in delta['changes']] != ['declare_source']):
        raise ValueError('Expected scoped change to one existing empirical warrant')
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'declare_source', 'source', 'alias')
    if len(ops) != 562:
        raise ValueError('Expected one additional primary-source review')
    proposal['title'] = 'CBO Chapter 12 expected-null calibration (562 operations)'
    return proposal


def amend_ch07_causal_roles(root, proposal):
    path = root / DIRECTORY / 'cbo-563-ch07-roles-and-enabling-amendment.json'
    delta = json.loads(pinned_bytes(path, '4ace0368172a09e1ccc563e2dfc74201a9276b2a'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_sha256']:
        raise ValueError('Chapter 7 distinctions require the exact 562 replay')
    fields = delta['record_field_replacements']
    if (set(fields) != {'proposition-cbo-e-035'}
            or set(fields['proposition-cbo-e-035']) != {
                'metadata.evidence', 'metadata.epistemic.attribution', 'metadata.epistemic.applicability'
            }
            or [(o['op'], o['record']['id']) for o in delta['changes']]
            != [('add_record', 'proposition-cbo-ch07-enabling-distinction')]):
        raise ValueError('Expected E-035 scope and one Chapter 7 definition')
    ops = proposal['changes']
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'add_record', 'record', 'id')
    if len(ops) != 563:
        raise ValueError('Expected one additional scope definition')
    proposal['title'] = 'CBO Chapter 7 roles and enabling distinctions (563 operations)'
    return proposal


def amend_ch02_knowing_boundaries(root, proposal):
    path = root / DIRECTORY / 'cbo-564-ch02-knowing-boundaries-amendment.json'
    delta = json.loads(pinned_bytes(path, '36954ac749152f41bb39e906547cb2af282f23e1'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_sha256']:
        raise ValueError('Chapter 2 distinctions require the exact 563 replay')
    fields = delta['record_field_replacements']
    if (set(fields) != {'proposition-cbo-e-074', 'proposition-cbo-e-135'}
            or any(set(f) != {
                'metadata.evidence', 'metadata.epistemic.attribution', 'metadata.epistemic.applicability'
            } for f in fields.values())
            or [(o['op'], o['record']['id']) for o in delta['changes']]
            != [('add_record', 'proposition-cbo-ch02-three-routes-to-knowledge')]):
        raise ValueError('Expected two scope repairs and one Chapter 2 definition')
    ops = proposal['changes']
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'add_record', 'record', 'id')
    if len(ops) != 564:
        raise ValueError('Expected one additional scope definition')
    proposal['title'] = 'CBO Chapter 2 knowing and accessibility boundaries (564 operations)'
    return proposal


def amend_fatigue_replay(root, proposal):
    path = root / DIRECTORY / 'cbo-566-fatigue-and-elasticity-amendment.json'
    delta = json.loads(pinned_bytes(path, '22efea07f24c4468e533ffa0b9814f06f9bac790'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_sha256']:
        raise ValueError('Fatigue calibration requires the exact 564 replay')
    fields = delta['record_field_replacements']
    if (set(fields) != {'proposition-cbo-appb-fatigue', 'proposition-cbo-e-032'}
            or set(fields['proposition-cbo-appb-fatigue']) != {
                'description', 'metadata.evidence', 'metadata.epistemic.attribution',
                'metadata.epistemic.applicability', 'metadata.epistemic.warrants'
            }
            or set(fields['proposition-cbo-e-032']) != {
                'metadata.evidence', 'metadata.epistemic.attribution', 'metadata.epistemic.applicability'
            }
            or [o['op'] for o in delta['changes']] != ['declare_source', 'declare_source']):
        raise ValueError('Expected two scoped edits and two research sources')
    ops = proposal['changes']
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'declare_source', 'source', 'alias')
    if len(ops) != 566:
        raise ValueError('Expected the two additional research sources')
    proposal['title'] = 'CBO fatigue calibration and explanatory elasticity (566 operations)'
    return proposal


def amend_bara_textual_warrant(root, proposal):
    path = root / DIRECTORY / 'cbo-567-e106-hebrew-warrant-amendment.json'
    delta = json.loads(pinned_bytes(path, '7a1ee494fe3b0b2dd03690a5697a297b311ba58b'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_sha256']:
        raise ValueError('Hebrew usage check requires the exact 566 replay')
    fields = delta['record_field_replacements']
    if ({k: set(v) for k, v in fields.items()} != {
            'proposition-cbo-e-106': {
                'metadata.evidence', 'metadata.epistemic.attribution',
                'metadata.epistemic.applicability', 'metadata.epistemic.warrants'
            },
            'proposition-cbo-e-107': {'metadata.epistemic.attribution'}
            } or [o['op'] for o in delta['changes']] != ['declare_source']):
        raise ValueError('Expected textual warrant only, with E-107 attribution preserved separately')
    ops = proposal['changes']
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'declare_source', 'source', 'alias')
    if len(ops) != 567:
        raise ValueError('Expected one additional Hebrew source check')
    proposal['title'] = 'CBO Hebrew usage and limits of lexical entailment (567 operations)'
    return proposal


def amend_subjection_textual_warrant(root, proposal):
    path = root / DIRECTORY / 'cbo-568-e094-subjection-warrant-amendment.json'
    delta = json.loads(pinned_bytes(path, 'e842ccdeb85453c692797b984fcfbcf5f326f49c'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_sha256']:
        raise ValueError('Subjection source check requires the exact 567 replay')
    fields = delta['record_field_replacements']
    if ({k: set(v) for k, v in fields.items()} != {
            'proposition-cbo-e-094': {
                'metadata.evidence', 'metadata.epistemic.attribution',
                'metadata.epistemic.applicability', 'metadata.epistemic.warrants'
            },
            'proposition-cbo-e-095': {'metadata.epistemic.attribution'}
            } or [o['op'] for o in delta['changes']] != ['declare_source']):
        raise ValueError('Expected E-094 source grounds, not a warrant for E-095')
    ops = proposal['changes']
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'declare_source', 'source', 'alias')
    if len(ops) != 568:
        raise ValueError('Expected one additional Hebrew and Greek source check')
    proposal['title'] = 'CBO scriptural subjection and the limits of its interpretation (568 operations)'
    return proposal


def amend_reconfiguration_warrant(root, proposal):
    path = root / DIRECTORY / 'cbo-573-reconfiguration-warrant-amendment.json'
    delta = json.loads(pinned_bytes(path, '3a835cd8a0beea52c647fb31d001fcfc588386c2'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_sha256']:
        raise ValueError('Reconfiguration check requires the exact 568 replay')
    fields = delta['record_field_replacements']
    if ({k: set(v) for k, v in fields.items()} != {
            'proposition-cbo-appb-reorganisation': {'metadata.evidence', 'metadata.epistemic.warrants'}
            } or [o['op'] for o in delta['changes']] != ['declare_source'] * 4 + ['add_record']
            or delta['changes'][-1]['record']['id'] != 'proposition-rs-n4-reconfiguration-probe'):
        raise ValueError('Expected model-local warrants and one bounded successor result')
    ops = proposal['changes']
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'declare_source', 'source', 'alias')
    index(ops, 'add_record', 'record', 'id')
    if len(ops) != 573:
        raise ValueError('Expected three research reports, the frozen table and one successor result')
    proposal['title'] = 'CBO bounded reconfiguration results (573 operations)'
    return proposal


def amend_memory_clock_warrant(root, proposal):
    path = root / DIRECTORY / 'cbo-576-memory-clock-warrant-amendment.json'
    delta = json.loads(pinned_bytes(path, 'd37a7281c83e965675f11a74e29f5db33b0175e4'))
    if hashlib.sha256(render(proposal).encode()).hexdigest() != delta['input_sha256']:
        raise ValueError('Memory-clock check requires the exact 573 replay')
    fields = delta['record_field_replacements']
    if ({k: set(v) for k, v in fields.items()} != {
            'proposition-cbo-e-021': {'metadata.epistemic.applicability'}
            } or [o['op'] for o in delta['changes']] != ['declare_source'] * 2 + ['add_record']
            or delta['changes'][-1]['record']['id'] != 'proposition-rs-lab-g3c-observation-clocks'):
        raise ValueError('Expected one bounded result without upgrading the physical-memory hypothesis')
    ops = proposal['changes']
    replace_fields(index(ops, 'add_record', 'record', 'id'), fields)
    ops.extend(delta['changes'])
    index(ops, 'declare_source', 'source', 'alias')
    index(ops, 'add_record', 'record', 'id')
    if len(ops) != 576:
        raise ValueError('Expected two research sources and one model-local finding')
    proposal['title'] = 'CBO projected memory under two observation clocks (576 operations)'
    return proposal


def render(proposal):
    return json.dumps(proposal, ensure_ascii=False, indent=2) + '\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='RS repository root')
    parser.add_argument('--checkpoint', type=int, choices=(499, 508, 516, 519, 520, 522, 525, 529, 531, 544, 545, 546, 547, 548, 551, 555, 557, 559, 560, 561, 562, 563, 564, 566, 567, 568, 573, 576), default=499)
    parser.add_argument('--correct-optical-anchors', action='store_true',
                        help='Apply the pinned locator-only correction to checkpoint 544')
    parser.add_argument('--include-governance-scope', action='store_true',
                        help='Add the optional Chapter 16 scope amendment to checkpoint 561')
    args = parser.parse_args()
    if args.correct_optical_anchors and args.checkpoint != 544:
        parser.error('--correct-optical-anchors requires --checkpoint 544')
    if args.include_governance_scope and args.checkpoint != 561:
        parser.error('--include-governance-scope requires --checkpoint 561')
    try:
        root = args.root.resolve()
        proposal = assemble(root, min(args.checkpoint, 544))
        if args.correct_optical_anchors or args.checkpoint >= 545:
            proposal = correct_optical_anchors(root, proposal)
        if args.checkpoint >= 545:
            proposal = amend_question_provenance(root, proposal)
        if args.checkpoint >= 546:
            proposal = amend_chapter_three(root, proposal, min(args.checkpoint, 547))
        if args.checkpoint >= 548:
            proposal = amend_history_and_spatiality(root, proposal)
        if args.checkpoint >= 551:
            proposal = amend_direct_chapter_sources(root, proposal)
        if args.checkpoint >= 555:
            proposal = amend_front_and_appendix_sources(root, proposal)
        if args.checkpoint >= 557:
            proposal = amend_chapter_ten_comparison(root, proposal)
        if args.checkpoint >= 559:
            proposal = amend_fossil_chronology(root, proposal)
        if args.checkpoint >= 560:
            proposal = amend_b2_organisational_novelty(root, proposal)
        if args.checkpoint >= 561:
            proposal = amend_bounded_search_provenance(root, proposal)
        if args.include_governance_scope:
            proposal = amend_creation_sustaining_governance(root, proposal)
        if args.checkpoint >= 562:
            proposal = amend_ch12_expected_null(root, proposal)
        if args.checkpoint >= 563:
            proposal = amend_ch07_causal_roles(root, proposal)
        if args.checkpoint >= 564:
            proposal = amend_ch02_knowing_boundaries(root, proposal)
        if args.checkpoint >= 566:
            proposal = amend_fatigue_replay(root, proposal)
        if args.checkpoint >= 567:
            proposal = amend_bara_textual_warrant(root, proposal)
        if args.checkpoint >= 568:
            proposal = amend_subjection_textual_warrant(root, proposal)
        if args.checkpoint >= 573:
            proposal = amend_reconfiguration_warrant(root, proposal)
        if args.checkpoint == 576:
            proposal = amend_memory_clock_warrant(root, proposal)
        rendered = render(proposal)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f'{exc}\n')
    sys.stdout.buffer.write(rendered.encode())
