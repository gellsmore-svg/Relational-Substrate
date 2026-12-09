import sys,json,pathlib
from scl.service import ModelService
root=pathlib.Path('/tmp/rs-rehearsal'); svc=ModelService(root)
p=json.load(open('/tmp/rs20.json')); intake=json.load(open(root/'.scl/proposals/proposal-c2b0984d8cfc420802b7bd3a.json'))
changes=intake['changes']+p['changes']
cite='history-rs:meta/iomr-inputs/rs/historical-constraints.md'
changes.append({'op':'declare_source','source':{'alias':'history-rs','path':'meta/iomr-inputs/rs/historical-constraints.md','ref':'Research conversation synthesis, November–December 2026; review pending'}})
items=[
('constraint-primary','Constraints organise creation; stochasticity operates within them','premise','adopted','Exploring Animal Life (16 November 2026)','stated'),
('nested-stochasticity','Stochastic processes couple across physical, chemical, organismic and ecological contexts','hypothesis','provisional','Exploring Animal Life (16 November 2026)','stated'),
('determinism-open','Whether deterministic processes share a fundamental mechanism with tightly bounded stochastic processes remains open','unknown','undetermined','Exploring Animal Life (16 November 2026)','stated'),
('sustenance-open','The boundary between direct divine sustenance and emergence through sustained order remains open','unknown','undetermined','Exploring Animal Life (16 November 2026)','stated'),
('restorative-responsibility','Creaturely moral and restorative responsibility are distinct; human restoration is not divine restoration','inference','provisional','Exploring Animal Life (16 November 2026)','stated'),
('moral-not-stochastic','Moral agency is not a stochastic domain','premise','adopted','Exploring Animal Life (16 November 2026)','stated'),
('sovereign-boundaries','God is not dependent on chance; he can determine intended outcomes by establishing or redefining constraints','premise','adopted','Proverbs and stochasticity (5 December 2026)','stated'),
('divine-assessment','Divine assessment of creation does not imply discovery of success or lack of foreknowledge','inference','provisional','Bara and progressive capability (November 2026)','inferred'),
('flood-physical','Rapid fossilisation under particular conditions is pertinent but cannot itself establish the entire geological chronology','inference','provisional','Flood and fossils (historical manuscript review)','inferred'),
('admissibility-dissonance','Earlier physical impossibility language and later admissibility-versus-reachability question must remain distinguishable','unknown','undetermined','Bara and progressive capability (November 2026)','derived')]
for id,statement,st,ad,anchor,basis in items:
 c=cite+'#'+anchor; meta={'basis':basis,'evidence':[c],'epistemic':{'statement_type':st,'adoption':ad,'warrants':[{'kind':'unresolved','grounds':[],'rationale':'Historical attribution captured; independent grounding has not yet been assessed.'}],'attribution':[c],'roles':['rs:historical-research']}}
 if basis=='inferred':meta['inference']='Candidate interpretation of the historical research exchange, not a new authorial decision.'
 changes.append({'op':'add_record','record':{'id':'proposition-rs-history-'+id,'type':'Proposition','name':'Historical: '+id,'description':statement,'status':'proposed','metadata':meta}})
res=svc.execute('propose_change',title='Unified RS intake rehearsal: Appendix E, editorial/shared inquiry, historical constraints',changes=changes,expected_revision=svc.execute('get_model_revision')['model_revision'],author='Codex')
d=res.get('data',{});print(json.dumps({k:d.get(k) for k in ['proposal_id','proposal_revision','validation_status','validation_findings','approval_verified']},indent=2)); print(res['status'],res['findings'])
