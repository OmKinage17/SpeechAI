"""Independent source/plot reconciliation; writes only validation_results.json."""
from pathlib import Path
import sys,os,json,csv,hashlib,collections,math,xml.etree.ElementTree as ET
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=ROOT/'research-paper/05-research-visualizations';DATA=OUT/'data'
os.environ['TORCH_HOME']=str(DATA/'torch-cache');os.environ['MPLCONFIGDIR']=str(DATA/'render-cache')
import numpy as np
from PIL import Image
# Reuse installed local pure-Python PDF inspection package without changing earlier artifacts.
sys.path.insert(0,str(ROOT/'research-paper/02-literature/analysis/_tools'))
from pypdf import PdfReader
checks=[]
def check(name,ok):checks.append({'check':name,'passed':bool(ok)})
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for data in iter(lambda:f.read(1024*1024),b''):h.update(data)
 return h.hexdigest()
def j(n):return json.loads((DATA/n).read_text(encoding='utf-8'))
def equal(a,b):return math.isclose(float(a),float(b),rel_tol=1e-12,abs_tol=1e-12)
C=j('plot_coordinates.json');manifest=j('figure_manifest.json');hist=json.loads((ROOT/'checkpoints/training_history.json').read_text());params=['wpm','filler_count','stammer_count','pause_count','clarity','wer']
check('raw history copy is byte-identical',(DATA/'training_history_raw.json').read_bytes()==(ROOT/'checkpoints/training_history.json').read_bytes())
check('raw scaler copy is byte-identical',(DATA/'scaler_raw.json').read_bytes()==(ROOT/'checkpoints/scaler.json').read_bytes())
check('F01 exact original losses and epochs',C['F01']['train_loss']==hist['train_loss'] and C['F01']['validation_loss']==hist['val_loss'] and C['F01']['epoch']==list(range(1,26)))
for n,k in enumerate(params,2):check(f'F{n:02d} exact original MAE series',C[f'F{n:02d}']['validation_mae']==[r[k] for r in hist['maes']] and C[f'F{n:02d}']['epoch']==list(range(1,26)))
original=read(ROOT/'dataset/metadata.csv');extract=read(DATA/'metadata_plot_values.csv')
check('all metadata numeric columns/source rows copied exactly',len(original)==len(extract) and all(str(i+1)==b['source_row'] and a['source_dataset']==b['source_dataset'] and all(a[k]==b[k] for k in params) for i,(a,b) in enumerate(zip(original,extract))))
counts=collections.Counter(r['source_dataset'] for r in original)
check('F08 source counts reconcile exactly',all(counts[k]==n for k,n in zip(C['F08']['source_dataset'],C['F08']['rows'])) and sum(C['F08']['rows'])==len(original))
labels=['Block','Prolongation','SoundRep','WordRep','Interjection']
for source,rawpath,extractname in [('UCLASS','dataset/archive (8)/clips/labels.csv','uclass_annotation_values.csv'),('SEP-28k','dataset/archive (10)/SEP-28k_labels.csv','sep28k_annotation_values.csv')]:
 raw=read(ROOT/rawpath);copied=read(DATA/extractname)
 check(source+' exact annotation numeric columns',len(raw)==len(copied) and all(int(b['source_row'])==i+1 and all(int(a[k])==int(b[k]) for k in labels) for i,(a,b) in enumerate(zip(raw,copied))))
 if source=='UCLASS':
  expected=[sum(int(r[k])>=1 for r in raw) for k in labels]
  check('F09 numerator/denominator/percentage source agreement',C['F09']['positive_rows']==expected and C['F09']['denominator']==len(raw) and all(equal(p,100*n/len(raw)) for p,n in zip(C['F09']['percent'],expected)))
 else:
  for threshold in [1,2]:
   expected=[sum(int(r[k])>=threshold for r in raw) for k in labels];s=C['F10']['threshold_series'][str(threshold)]
   check('F10 threshold '+str(threshold)+' exact coverage',s['positive_rows']==expected and C['F10']['denominator']==len(raw) and all(equal(p,100*n/len(raw)) for p,n in zip(s['percent'],expected)))
for k in params:
 for source,record in zip(['UCLASS','LibriStutter','SEP-28k'],C['F11'][k]):
  a=np.array([float(r[k]) for r in original if r['source_dataset']==source]);q=np.percentile(a,[25,50,75],method='linear')
  check('F11 '+k+'/'+source+' exact full-range/quartiles',record['label']==source and equal(record['whislo'],a.min()) and equal(record['whishi'],a.max()) and all(equal(record[x],v) for x,v in zip(['q1','med','q3'],q)))
# Recover metrics independently without model execution, arbitrary globals or application imports.
import torch
class AuditConfig:pass
allowed=torch.serialization.get_unsafe_globals_in_checkpoint(ROOT/'checkpoints/best_model.pt')
check('checkpoint has only approved inert configuration global',set(allowed)<={'speech_scoring_model.config.ScorerConfig'})
if set(allowed)<={'speech_scoring_model.config.ScorerConfig'}:
 with torch.serialization.safe_globals([(AuditConfig,'speech_scoring_model.config.ScorerConfig')]):cp=torch.load(ROOT/'checkpoints/best_model.pt',map_location='cpu',weights_only=True)
 for k in params:check('F12 '+k+' errors match checkpoint',C['F12'][k]['mae']==cp['val_maes'][k] and C['F12'][k]['rmse']==cp['val_rmses'][k] and C['F12'][k]['epoch']==cp['epoch'])
 selected=min(range(25),key=hist['val_loss'].__getitem__)
 check('checkpoint/history selected epoch and loss match',cp['epoch']==selected+1 and cp['val_loss']==hist['val_loss'][selected] and cp['val_maes']==hist['maes'][selected])
 check('recovered historical batch size is 2',vars(cp['config'])['batch_size']==2)
 del cp
size=(ROOT/'checkpoints/best_model.pt').stat().st_size
check('F13 exact physical bytes/MiB',C['F13']['file_bytes']==size and equal(C['F13']['file_MiB'],size/1048576))
# Recheck paired LibriStutter annotation files and count actual row labels again.
li=j('libristutter_annotation_inputs.json');lc=read(DATA/'libristutter_per_recording_label_counts.csv');all_libri_ok=True;file_hashes_ok=True
for ref,aggregate in zip(li['files'],lc):
 i=int(ref['metadata_source_row'])-1;meta=original[i];parts=list(Path(meta['audio_path'].replace('\\','/')).parts);parts[parts.index('LibriStutter Audio')]='LibriStutter Annotations';ann=(ROOT/'dataset'/Path(*parts)).with_suffix('.csv')
 file_hashes_ok &= sha(ann)==ref['annotation_sha256']
 with ann.open(encoding='utf-8-sig',newline='') as f:actual=collections.Counter(int(r[3]) for r in csv.reader(f) if r)
 all_libri_ok &= meta['source_dataset']=='LibriStutter' and int(aggregate['metadata_source_row'])==i+1 and all(actual[k]==int(aggregate[f'label_{k}_rows']) for k in range(6))
check('LibriStutter 4736 selected files/aggregates reconcile',len(li['files'])==len(lc)==counts['LibriStutter']==4736 and all_libri_ok)
check('LibriStutter original per-file hashes unchanged',file_hashes_ok and sha(ROOT/li['readme_path'])==li['readme_sha256'])
check('F14 denominator and positive counts',C['F14']['denominator']==len(lc) and C['F14']['positive_recordings']==[sum(int(r[f'label_{k}_rows'])>0 for r in lc) for k in range(1,6)] and all(equal(p,100*n/len(lc)) for p,n in zip(C['F14']['percent'],C['F14']['positive_recordings'])))
formats=[]
for fig in manifest:
 png,pdf,svg=[OUT/f for f in fig['files']];im=Image.open(png);dpi=im.info.get('dpi',(0,0));reader=PdfReader(pdf);width=float(reader.pages[0].mediabox.width)*25.4/72
 check(fig['id']+' PNG DPI/width',all(abs(d-300)<.1 for d in dpi) and abs(im.width-84/25.4*300)<=1.1)
 check(fig['id']+' one-page 84 mm vector PDF',len(reader.pages)==1 and abs(width-84)<.01 and b'/Subtype /Image' not in pdf.read_bytes())
 ET.parse(svg);check(fig['id']+' SVG parses and caption exists',svg.stat().st_size>500 and png.with_name(png.stem+'_CAPTION.md').is_file())
 formats.append({'figure':fig['id'],'png_pixels':list(im.size),'png_dpi':list(dpi),'pdf_width_mm':width,'files':fig['files']})
layout=j('layout_checks.json');check('all titles/labels/legend texts/annotations fit canvas',all(not v for v in layout.values()))
protected=j('preservation_snapshot.json');changed=[x['path'] for x in protected if not (ROOT/x['path']).exists() or sha(ROOT/x['path'])!=x['sha256']]
check('all protected inputs unchanged',not changed)
check('14 supported figures/42 exported files',len(manifest)==14 and all((OUT/f).is_file() for r in manifest for f in r['files']))
check('all four categories document missing evidence',all((OUT/c/'MISSING_EVIDENCE.md').is_file() for c in ['01-training-results','02-dataset-comparisons','03-model-accuracy','04-model-performance']))
result={'date':'2026-11-12','checks':checks,'passed':sum(x['passed'] for x in checks),'failed':sum(not x['passed'] for x in checks),'figures':len(manifest),'exports':3*len(manifest),'format_checks':formats,'protected_input_files':len(protected),'additional_libristutter_annotation_files_hashed':len(li['files']),'changed_protected_inputs':changed,'visual_layout_inspection':['F01','F09','F10','F11','F12','F13','F14'],'new_model_inference_or_training':False,'scope':'Source-value/format/preservation validation, not independent predictive accuracy or clinical validation'}
(DATA/'validation_results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k not in ['checks','format_checks']},indent=2))
assert result['failed']==0,[x for x in checks if not x['passed']]
