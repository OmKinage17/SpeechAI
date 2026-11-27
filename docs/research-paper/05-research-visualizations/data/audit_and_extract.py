"""Read-only evidence inventory and exact numeric extraction. Writes only to Stage 5."""
from pathlib import Path
import csv,json,hashlib,os,sys,zipfile,collections,math,ast
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'research-paper/05-research-visualizations';DATA=OUT/'data'
DATA.mkdir(parents=True,exist_ok=True)
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for part in iter(lambda:f.read(1024*1024),b''):h.update(part)
 return h.hexdigest()
def save(name,x):(DATA/name).write_text(json.dumps(x,indent=2),encoding='utf-8')
def csvout(name,fields,rows):
 with (DATA/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def csvread(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
inputs=[]
for stage in ['01-project-analysis','02-literature/analysis','03-survey-paper']:
 for p in sorted((ROOT/'research-paper'/stage).rglob('*.md')):
  if '_tools' in p.parts:continue
  text=p.read_text(encoding='utf-8');inputs.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'characters_read':len(text),'headings':[s for s in text.splitlines() if s.startswith('#')]})
save('prior_analysis_inputs.json',inputs)
# Preserve protected source/earlier output integrity. No .env, secret values or dependency payloads.
protected=[]
for base in ['backend','frontend','speech_scoring_model','research-paper/01-project-analysis','research-paper/02-literature/analysis','research-paper/03-survey-paper','research-paper/04-final-paper']:
 for parent,dirs,files in os.walk(ROOT/base):
  dirs[:]=[d for d in dirs if d not in ['node_modules','_tools','__pycache__','dist','.venv','venv','render-cache','temp_media']]
  for name in files:
   p=Path(parent)/name
   if p.suffix.lower() not in ['.py','.ts','.tsx','.md','.json','.csv','.bib','.txt','.tex','.docx','.pdf','.svg','.png','.toml','.yaml','.yml']:continue
   protected.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)})
sources=['checkpoints/training_history.json','checkpoints/scaler.json','checkpoints/best_model.pt','dataset/metadata.csv','dataset/archive (8)/clips/labels.csv','dataset/archive (10)/SEP-28k_labels.csv']
for path in sources:protected.append({'path':path,'sha256':sha(ROOT/path)})
if (DATA/'preservation_snapshot.json').exists():
 assert json.loads((DATA/'preservation_snapshot.json').read_text())==protected,'Protected inputs changed since initial extraction; preserve audit and investigate'
else:save('preservation_snapshot.json',protected)
# Read the full relevant implementation without executing it.
implementation=[]
for p in sorted((ROOT/'speech_scoring_model').glob('*.py')):
 s=p.read_text(encoding='utf-8');tree=ast.parse(s);implementation.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'symbols':[n.name for n in ast.walk(tree) if isinstance(n,(ast.FunctionDef,ast.ClassDef))]})
for path in ['backend/ml_model/inference.py','backend/video_module/jobs.py','backend/video_module/scoring.py']:
 p=ROOT/path;ast.parse(p.read_text(encoding='utf-8'));implementation.append({'path':path,'sha256':sha(p)})
save('implementation_inputs.json',implementation)
# Preserve raw histories byte-for-byte and extract every recorded epoch.
(DATA/'training_history_raw.json').write_bytes((ROOT/sources[0]).read_bytes())
(DATA/'scaler_raw.json').write_bytes((ROOT/sources[1]).read_bytes())
h=json.loads((ROOT/sources[0]).read_text());params=['wpm','filler_count','stammer_count','pause_count','clarity','wer'];n=len(h['train_loss'])
assert n==len(h['val_loss'])==len(h['maes']) and n>0
history=[]
for i in range(n):
 row={'epoch':i+1,'train_loss':h['train_loss'][i],'validation_loss':h['val_loss'][i]}
 row.update({k+'_validation_mae':h['maes'][i][k] for k in params});assert all(math.isfinite(float(v)) for v in row.values());history.append(row)
csvout('epoch_metrics.csv',list(history[0]),history)
# Restrict checkpoint deserialization: only tensors/builtins and an inert config object.
os.environ['TORCH_HOME']=str(DATA/'torch-cache');os.environ['HF_HUB_OFFLINE']='1';os.environ['TRANSFORMERS_OFFLINE']='1'
import torch
checkpoint=ROOT/'checkpoints/best_model.pt';globals_=torch.serialization.get_unsafe_globals_in_checkpoint(checkpoint)
assert set(globals_)<= {'speech_scoring_model.config.ScorerConfig'},'Unexpected checkpoint globals; investigate without unsafe loading'
class AuditConfig:pass
with torch.serialization.safe_globals([(AuditConfig,'speech_scoring_model.config.ScorerConfig')]):c=torch.load(checkpoint,map_location='cpu',weights_only=True)
state=c['model_state_dict'];inspect={'method':'torch.load weights_only=True, CPU, explicit inert config stand-in; no application imports or model inference','unsafe_globals':globals_,'top_level_keys':list(c),'epoch':c['epoch'],'val_loss':c['val_loss'],'val_maes':c['val_maes'],'val_rmses':c['val_rmses'],'config':vars(c['config']),'state_tensor_entries':len(state),'state_tensor_elements_including_buffers':sum(v.numel() for v in state.values()),'state_logical_tensor_bytes':sum(v.numel()*v.element_size() for v in state.values())}
best=min(range(n),key=h['val_loss'].__getitem__)
assert c['epoch']==best+1 and c['val_loss']==h['val_loss'][best]
for k in params:assert c['val_maes'][k]==h['maes'][best][k] and c['val_rmses'][k]>=c['val_maes'][k]
save('checkpoint_inspection.json',inspect)
csvout('best_epoch_validation_errors.csv',['parameter','epoch','mae','rmse'],[{'parameter':k,'epoch':c['epoch'],'mae':c['val_maes'][k],'rmse':c['val_rmses'][k]} for k in params])
del state,c
with zipfile.ZipFile(checkpoint) as z:payload=sum(a.file_size for a in z.infolist() if '/data/' in a.filename)
assert payload==inspect['state_logical_tensor_bytes']
storage={'artifact':'checkpoints/best_model.pt','file_bytes':checkpoint.stat().st_size,'file_MiB':checkpoint.stat().st_size/1048576,'serialized_tensor_payload_bytes':payload,'logical_tensor_elements_including_buffers':inspect['state_tensor_elements_including_buffers'],'scope':'Stored checkpoint artifact, not runtime RAM/VRAM or a model-to-model comparison'}
save('checkpoint_storage.json',storage);csvout('checkpoint_storage.csv',['artifact','file_bytes','file_MiB','serialized_tensor_payload_bytes'],[{k:storage[k] for k in ['artifact','file_bytes','file_MiB','serialized_tensor_payload_bytes']}])
# Exact numeric plotting subset; no audio filenames or speaker identifiers are copied.
metadata=csvread(ROOT/'dataset/metadata.csv');numeric=[]
for i,r in enumerate(metadata):
 values={k:float(r[k]) for k in params};assert all(math.isfinite(v) for v in values.values())
 numeric.append({'source_row':i+1,'source_dataset':r['source_dataset'],**{k:r[k] for k in params}})
csvout('metadata_plot_values.csv',['source_row','source_dataset']+params,numeric)
counts=collections.Counter(r['source_dataset'] for r in metadata)
csvout('dataset_source_counts.csv',['source_dataset','rows','fraction'],[{'source_dataset':k,'rows':v,'fraction':v/len(metadata)} for k,v in counts.items()])
# Original annotation labels are multi-label. Do not turn them into a confusion matrix.
events=['Block','Prolongation','SoundRep','WordRep','Interjection'];annotations=[]
for source,path,name,thresholds in [('UCLASS','dataset/archive (8)/clips/labels.csv','uclass_annotation_values.csv',[1]),('SEP-28k','dataset/archive (10)/SEP-28k_labels.csv','sep28k_annotation_values.csv',[1,2])]:
 raw=csvread(ROOT/path);values=[]
 for i,r in enumerate(raw):
  v={k:int(r[k]) for k in events};assert all(0<=x<= (1 if source=='UCLASS' else 3) for x in v.values());values.append({'source_row':i+1,**v})
 csvout(name,['source_row']+events,values)
 for threshold in thresholds:
  for label in events:
   positive=sum(int(r[label])>=threshold for r in raw);annotations.append({'source_dataset':source,'source_file':path,'label':label,'threshold':threshold,'positive_rows':positive,'all_annotation_rows':len(raw),'fraction':positive/len(raw)})
csvout('annotation_prevalence.csv',list(annotations[0]),annotations)
# LibriStutter retains utterance labels 0-5; aggregate per retained recording, without exporting words/IDs.
libri=[];libri_inputs=[]
for i,r in enumerate(metadata):
 if r['source_dataset']!='LibriStutter':continue
 audio=Path(r['audio_path'].replace('\\','/'));parts=list(audio.parts)
 assert 'LibriStutter Audio' in parts
 parts[parts.index('LibriStutter Audio')]='LibriStutter Annotations'
 ann=(ROOT/'dataset'/Path(*parts)).with_suffix('.csv')
 with ann.open(encoding='utf-8-sig',newline='') as f:raw=list(csv.reader(f))
 counts_=collections.Counter(int(row[3]) for row in raw if row)
 assert set(counts_)<=set(range(6))
 libri.append({'metadata_source_row':i+1,**{f'label_{k}_rows':counts_[k] for k in range(6)}})
 libri_inputs.append({'metadata_source_row':i+1,'annotation_sha256':sha(ann),'annotation_rows':sum(counts_.values())})
csvout('libristutter_per_recording_label_counts.csv',list(libri[0]),libri)
save('libristutter_annotation_inputs.json',{'readme_path':'dataset/archive (9)/README.md','readme_sha256':sha(ROOT/'dataset/archive (9)/README.md'),'files':libri_inputs,'note':'Annotation path is reconstructed from the original metadata row; no words or speaker IDs copied.'})
libri_prevalence=[]
for code,label in [(1,'Interjections'),(2,'Sound repetitions'),(3,'Word repetitions'),(4,'Phrase repetitions'),(5,'Prolongations')]:
 positive=sum(r[f'label_{code}_rows']>0 for r in libri)
 libri_prevalence.append({'label_code':code,'label':label,'positive_recordings':positive,'all_recordings':len(libri),'fraction':positive/len(libri),'utterance_label_rows':sum(r[f'label_{code}_rows'] for r in libri)})
csvout('libristutter_annotation_prevalence.csv',list(libri_prevalence[0]),libri_prevalence)

summary={'date':'2026-11-12','prior_markdown_files_read':len(inputs),'core_project_chapters':19,'individual_paper_analyses':sum('/01_INDIVIDUAL_PAPER_SUMMARIES/' in x['path'] for x in inputs),'survey_reports':sum('/03-survey-paper/' in x['path'] for x in inputs),'history_epochs':n,'best_epoch':best+1,'metadata_rows':len(metadata),'source_counts':dict(counts),'raw_annotation_rows':{k:max(r['all_annotation_rows'] for r in annotations if r['source_dataset']==k) for k in ['UCLASS','SEP-28k']},'checkpoint_batch_size':inspect['config']['batch_size'],'model':'facebook/wav2vec2-base with project attentive pooling and six-output regression','new_predictive_or_latency_evaluation':False,'evaluation_feasibility':'Imports available, but no persisted split identifiers, independent target set or saved held-out predictions. Current evaluate.py evaluates all supplied rows. No generalization benchmark inferred from resubstitution.','protected_inputs':len(protected)}
save('evidence_inventory.json',summary)
print(json.dumps(summary,indent=2))
