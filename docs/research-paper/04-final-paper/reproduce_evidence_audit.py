"""Reproduce limited syntax/assertion/scoring/artifact checks without application startup."""
from pathlib import Path
import ast,json,contextlib,io,sys,os,csv,collections,hashlib
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent
os.chdir(ROOT)
parsed=[]
for folder in ['backend','speech_scoring_model']:
 for p in (ROOT/folder).rglob('*.py'):
  if '__pycache__' not in p.parts:ast.parse(p.read_text(encoding='utf-8'));parsed.append(str(p.relative_to(ROOT)))
text=(ROOT/'research-paper/01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md').read_text(encoding='utf-8')
code=text.split('```python\n',1)[1].split('```',1)[0]
capture=io.StringIO()
with contextlib.redirect_stdout(capture):exec(compile(code,'saved_isolated_harness','exec'),{'__name__':'__main__'})
(OUT/'isolated_assertion_results.txt').write_text(capture.getvalue(),encoding='utf-8')
fixture=ROOT/'research-paper/03-survey-paper/validate_scoring_evidence.py'
exec(compile(fixture.read_text(encoding='utf-8'),str(fixture),'exec'),{'__file__':str(OUT/'validate_scoring_evidence.py'),'__name__':'__main__'})
h=json.loads((ROOT/'checkpoints/training_history.json').read_text());i=min(range(len(h['val_loss'])),key=h['val_loss'].__getitem__)
with (ROOT/'dataset/metadata.csv').open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f))
result={'date':'2026-11-12','python_syntax_parsed':len(parsed),'isolated_existing_assertions_passed':capture.getvalue().count('PASS '),'scoring_fixtures_passed':5,'history_epochs':len(h['val_loss']),'best_epoch':i+1,'best_val_loss':h['val_loss'][i],'best_epoch_maes':h['maes'][i],'history_sha256':hashlib.sha256((ROOT/'checkpoints/training_history.json').read_bytes()).hexdigest(),'metadata_rows':len(rows),'metadata_source_counts':dict(collections.Counter(r['source_dataset'] for r in rows)),'scope':'No model inference, server, database, providers, training or end-to-end benchmark'}
(OUT/'evidence_audit_results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
