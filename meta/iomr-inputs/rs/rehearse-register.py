import json, pathlib, sys, subprocess, shutil,re
from scl.service import ModelService
root=pathlib.Path(sys.argv[1]); src=pathlib.Path(sys.argv[2])
p=root/'meta/iomr-inputs/rs';p.mkdir(parents=True,exist_ok=True)
for f in src.glob('*'): shutil.copyfile(f,p/f.name)
service=ModelService(root)
source='meta/iomr-inputs/rs/appendix-e-main-source.md'
changes=[{'op':'declare_source','source':{'alias':'cbo-main-e','path':source,'ref':'d2084057006cc8cea61c244f848b9e74996c8a9a'}}]
rows=json.loads((p/'appendix-e-main-register.json').read_text())['rows']
# Avoid silently conflating near-duplicate propositions already in the experiment.
# Candidate IDs are traceable to source lines; existing propositions retained for reconciliation.
for r in rows:
 t=r['source_status']; st='unknown'; ad='undetermined'; role='source-statement'
 if t.startswith('Scriptural'):st='premise';ad='adopted';role='theological-constraint'
 elif t.startswith('Empirical'):st='observation';ad='adopted';role='empirical-observation'
 elif t.startswith('Mathematical'):st='observation';ad='provisional';role='mathematical-constraint'
 elif t.startswith('Ontological'):st='inference';ad='provisional';role='ontological-inference'
 elif t.startswith('RS working'):st='hypothesis';ad='provisional';role='working-hypothesis'
 elif t.startswith('Mechanism'):st='hypothesis';ad='provisional';role='mechanism-candidate'
 elif t.startswith('Working definition'):st='definition';ad='adopted';role='working-definition'
 elif t.startswith('Methodological'):st='premise';ad='adopted';role='methodological-principle'
 elif t.startswith('Rejected') or t.startswith('Excluded'):st='premise';ad='rejected';role='rejected-reading'
 elif t.startswith('Open question'):role='open-question'
 elif t.startswith('Candidate'):st='hypothesis';ad='provisional';role='candidate-coherence-factor'
 cite=f'cbo-main-e:{source}#L{r["source_line"]}'
 changes.append({'op':'add_record','record':{'id':'proposition-'+r['id'],'type':'Proposition','name':r['id']+' '+re.sub(r'[*]','',r['statement'])[:75],'description':r['statement'],'status':'proposed','metadata':{'basis':'stated','evidence':[cite],'epistemic':{'statement_type':st,'adoption':ad,'warrants':[{'kind':'unresolved','grounds':[],'rationale':'Register attribution is not evidence of the asserted warrant. Independent grounds remain to be mapped.'}],'roles':['cbo:'+role],'attribution':[cite],'applicability':t}}}})
# Proposal state is deliberately not approval of any individual proposition.
res=service.execute('propose_change',title='CBO main Appendix E complete status-register intake for reconciliation',changes=changes,expected_revision=service.execute('get_model_revision')['model_revision'],author='Codex')
print(json.dumps({k:v for k,v in res.items() if k!='data'},indent=2)); d=res.get('data',{}); print(json.dumps({k:d.get(k) for k in ['proposal_id','proposal_revision','validation_status','validation_findings','approval_verified']},indent=2)); 
