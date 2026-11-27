"""Measured CUDA evaluation; atomic batch checkpoints preserve original validation order."""
from __future__ import annotations
import argparse
import contextlib
import dataclasses
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess
import sys
import threading
import time

# Use the installed cached backbone; no network or dependency installation needed.
os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['TRANSFORMERS_OFFLINE'] = '1'
import numpy as np
import pandas as pd
import torch
from torch.utils.data import DataLoader, Subset
from tqdm import tqdm
from speech_scoring_model.dataset import SpeechScoringDataset, ParameterScaler, collate_speech_batch
from model_evaluation.evaluate_model import PARAMETERS, resolve_audio, verify_split
from speech_scoring_model.model import Wav2Vec2SpeechScorer

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / 'results'

def save_json(path, data):
    path = Path(path)
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(data, indent=2, allow_nan=False), encoding='utf-8')
    temp.replace(path)

def sha(path):
    with open(path, 'rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

class Monitor:
    def __init__(self):
        self.values = []
        self.stop = threading.Event()
    def __enter__(self):
        self.thread = threading.Thread(target=self.loop, daemon=True)
        self.thread.start()
        return self
    def loop(self):
        while not self.stop.is_set():
            try:
                result = subprocess.check_output(['nvidia-smi', '--query-gpu=utilization.gpu,memory.used', '--format=csv,noheader,nounits'], text=True, creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
                self.values.append([float(x.strip()) for x in result.strip().splitlines()[0].split(',')])
            except (OSError, ValueError, subprocess.CalledProcessError):
                pass
            self.stop.wait(.5)
    def __exit__(self, *exc):
        self.stop.set(); self.thread.join()
    def stats(self):
        a = np.asarray(self.values)
        return {'gpu_utilization_mean_percent': float(a[:,0].mean()) if len(a) else None,
                'gpu_utilization_peak_percent': float(a[:,0].max()) if len(a) else None,
                'nvidia_smi_peak_vram_mib': float(a[:,1].max()) if len(a) else None,
                'gpu_monitor_samples':len(a)}

def loader(dataset, indices, batch_size, workers=0, pinned=False):
    return DataLoader(Subset(dataset, indices), batch_size=batch_size, shuffle=False,
                      num_workers=workers, pin_memory=pinned, collate_fn=collate_speech_batch,
                      persistent_workers=workers > 0)

def forward(model, batch, precision, pinned):
    x = batch['input_values'].to('cuda', non_blocking=pinned)
    mask = batch['attention_mask'].to('cuda', non_blocking=pinned)
    assert x.is_cuda and mask.is_cuda and next(model.parameters()).is_cuda
    with torch.inference_mode(), torch.autocast('cuda', dtype=torch.float16, enabled=precision=='fp16'):
        p = model(x, attention_mask=mask)['predictions']
    if not torch.isfinite(p).all():
        raise RuntimeError('Nonfinite model predictions; no fallback is permitted')
    return p.float().cpu().numpy()

def trial(model, dataset, indices, bs, precision, workers, pinned):
    torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()
    dl = loader(dataset, indices, bs, workers, pinned)
    predictions = []; wait = compute = 0.
    started = time.perf_counter()
    with Monitor() as monitor:
        it = iter(dl)
        while True:
            t = time.perf_counter()
            try: b = next(it)
            except StopIteration: break
            wait += time.perf_counter()-t
            t=time.perf_counter(); predictions.append(forward(model,b,precision,pinned)); compute+=time.perf_counter()-t
        elapsed = time.perf_counter()-started
    result={'batch_size':bs,'precision':precision,'workers':workers,'pinned_memory':pinned,
            'samples':len(indices),'seconds':elapsed,'samples_per_second':len(indices)/elapsed,
            'data_wait_seconds':wait,'transfer_forward_download_seconds':compute,
            'estimated_full_seconds':7474*elapsed/len(indices),
            'peak_allocated_mib':torch.cuda.max_memory_allocated()/2**20,
            'peak_reserved_mib':torch.cuda.max_memory_reserved()/2**20,**monitor.stats()}
    return result,np.vstack(predictions)

def benchmark(model,dataset,scaler):
    indices=list(range(min(100,len(dataset))))
    # Original validation batching is the numeric reference: Wav2Vec2 group norm
    # can make a changed padding context alter predictions even with attention masks.
    t=time.perf_counter(); first=dataset[0]; preprocessing=time.perf_counter()-t
    forward(model,collate_speech_batch([first, dataset[1]]),'fp32',False)
    results=[]; reference=None; selected=None
    combos=[(2,'fp32',0,False)]+[(bs,p,0,True) for p in ['fp32','fp16'] for bs in [1,2,4,8,16]]
    combos += [(2,'fp32',w,True) for w in [1,2,4]]
    for bs,p,w,pin in combos:
        print(f'BENCHMARK bs={bs} precision={p} workers={w} pinned={pin}',flush=True)
        try:
            r,preds=trial(model,dataset,indices,bs,p,w,pin)
            if reference is None: reference=preds.copy()
            difference=np.abs(preds-reference)
            original_diff=np.abs(scaler.inverse_transform(preds)-scaler.inverse_transform(reference))
            r.update(max_normalized_difference=float(difference.max()),max_original_scale_difference_by_output=dict(zip(PARAMETERS,original_diff.max(axis=0).astype(float))),
                     consistency_pass=bool(np.allclose(preds,reference,rtol=1e-4,atol=1e-4)),
                     count_threshold_changes=int(np.sum((scaler.inverse_transform(preds)[:,1:4]>=.5)!=(scaler.inverse_transform(reference)[:,1:4]>=.5))))
            # Always retain original pair grouping and FP32 for publication; workers/pinning
            # can safely improve throughput without changing padding or numeric precision.
            r['eligible_for_publication_run']=bs==2 and p=='fp32' and r['consistency_pass']
            if r['eligible_for_publication_run'] and (selected is None or r['samples_per_second']>selected['samples_per_second']): selected=r
        except torch.cuda.OutOfMemoryError:
            torch.cuda.empty_cache(); r={'batch_size':bs,'precision':p,'workers':w,'pinned_memory':pin,'status':'CUDA out of memory','eligible_for_publication_run':False}
        results.append(r)
        save_json(OUT/'benchmark.json',{'samples':len(indices),'first_audio_preprocessing_seconds':preprocessing,'trials':results,'selected':selected,
                 'selection_rule':'Fastest stable FP32 original-pair configuration; changed padding context and mixed precision benchmarked but not used for publication.'})
        print(json.dumps(r),flush=True)
    return selected

def acquire_lock():
    # Kernel-owned lock is released even on crash; a second process cannot evaluate concurrently.
    import msvcrt
    f=open(OUT/'evaluation.lock','a+b'); f.seek(0)
    if f.read(1)==b'': f.write(b'0'); f.flush()
    f.seek(0)
    try: msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
    except OSError: raise RuntimeError('Another evaluation process owns evaluation.lock; do not launch a duplicate')
    return f

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--device',choices=['cuda'],default='cuda')
    ap.add_argument('--benchmark',action='store_true')
    ap.add_argument('--benchmark-only',action='store_true')
    ap.add_argument('--resume',action='store_true')
    args=ap.parse_args()
    OUT.mkdir(exist_ok=True)
    lock=acquire_lock()
    if not torch.cuda.is_available(): raise RuntimeError('CUDA explicitly requested but unavailable; refusing CPU fallback')
    torch.set_num_threads(4)
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    env={'python_executable':sys.executable,'python_version':sys.version,'torch':torch.__version__,'cuda_runtime':torch.version.cuda,
         'gpu':torch.cuda.get_device_name(0),'packages':{p:importlib.metadata.version(p) for p in ['librosa','numba','transformers','numpy','pandas','soundfile','scikit-learn']},
         'diagnosed_bottleneck':'Sandbox denies Numba cache tempfile creation while librosa.core.notation imports; original waveform load stalls before GPU inference. Unsandboxed import succeeds.',
         'vscode_terminal_interpreter_matches_powershell':True,'vscode_selected_extension_interpreter':'No explicit workspace/user setting found; terminal interpreter verified, extension selection not independently exposed.'}
    save_json(OUT/'environment.json',env); print(json.dumps(env),flush=True)
    cfg=json.loads((HERE/'config.json').read_text()); metadata=ROOT/'dataset/metadata.csv'; checkpoint=ROOT/'checkpoints/best_model.pt'; scaler_path=ROOT/'checkpoints/scaler.json'
    df=pd.read_csv(metadata); train_idx,val_idx=verify_split(df,scaler_path,cfg['validation_fraction'],cfg['random_seed'])
    val=df.iloc[val_idx].copy().reset_index(names='sample_id')
    val['resolved_audio_path']=[str(resolve_audio(ROOT/'dataset',str(p)) or '') for p in val.audio_path]
    if (val.resolved_audio_path=='').any(): raise RuntimeError('Missing validation audio; audit and explicit exclusion report required')
    val.to_csv(OUT/'validation_split_manifest.csv',index=False)
    effective=val.copy(); effective['audio_path']=effective.resolved_audio_path
    effective.to_csv(OUT/'_eligible_metadata.csv',index=False)
    scaler=ParameterScaler.load(str(scaler_path))
    print('Loading checkpoint and constructing model once',flush=True)
    ckpt=torch.load(checkpoint,map_location='cpu',weights_only=False)
    model=Wav2Vec2SpeechScorer(ckpt['config']); model.load_state_dict(ckpt['model_state_dict'],strict=True)
    model.to('cuda').eval(); del ckpt['model_state_dict']
    assert all(p.is_cuda for p in model.parameters())
    dataset=SpeechScoringDataset(str(OUT/'_eligible_metadata.csv'),str(ROOT/'dataset'),config=ckpt['config'],scaler=scaler,is_training=False)
    if args.benchmark or args.benchmark_only: selected=benchmark(model,dataset,scaler)
    elif (OUT/'benchmark.json').exists(): selected=json.loads((OUT/'benchmark.json').read_text())['selected']
    else: selected={'workers':0,'pinned_memory':True,'batch_size':2,'precision':'fp32'}
    if args.benchmark_only: return
    assert selected['batch_size']==2 and selected['precision']=='fp32'
    provenance={'checkpoint_sha256':sha(checkpoint),'scaler_sha256':sha(scaler_path),'metadata_sha256':sha(metadata),
                'source_sha256':{p:sha(ROOT/p) for p in ['speech_scoring_model/model.py','speech_scoring_model/dataset.py','speech_scoring_model/config.py']},
                'validation_ids':val.sample_id.tolist(),'precision':'fp32','batch_size':2,'versions':env['packages'],'torch':torch.__version__}
    signature=hashlib.sha256(json.dumps(provenance,sort_keys=True).encode()).hexdigest()
    batch_dir=OUT/'batches'; batch_dir.mkdir(exist_ok=True)
    saved=list(batch_dir.glob('batch_*.json'))
    if saved and not args.resume: raise RuntimeError('Batch checkpoints exist; use --resume to preserve completed work')
    completed={}
    for path in saved:
        b=json.loads(path.read_text())
        if b['signature']!=signature: raise RuntimeError('Resume provenance mismatch; refusing to mix predictions')
        completed[b['batch_index']]=b
    n_batches=(len(val)+1)//2
    remaining=[i for i in range(len(val)) if i//2 not in completed]
    save_json(OUT/'run_provenance.json',provenance)
    dl=loader(dataset,remaining,2,selected['workers'],selected['pinned_memory'])
    started=time.perf_counter(); new_seconds=0.; wait_seconds=0.; rows_done=sum(len(b['rows']) for b in completed.values())
    print(f'Starting CUDA evaluation: {rows_done}/{len(val)} restored; configuration {selected}',flush=True)
    torch.cuda.reset_peak_memory_stats()
    with Monitor() as monitor, tqdm(total=len(val),initial=rows_done,desc='Validation',unit='sample') as progress:
        it=iter(dl)
        for offset in range(0,len(remaining),2):
            t=time.perf_counter(); batch=next(it); loading=time.perf_counter()-t; wait_seconds+=loading
            t=time.perf_counter(); normalized=forward(model,batch,'fp32',selected['pinned_memory']); compute=time.perf_counter()-t
            clipped=scaler.inverse_transform(normalized)
            raw=normalized*np.array([scaler.stds[p] for p in PARAMETERS])+np.array([scaler.means[p] for p in PARAMETERS])
            ids=remaining[offset:offset+2]; rows=[]
            for j,idx in enumerate(ids):
                row=val.iloc[idx].to_dict(); row['sample_id']=int(row['sample_id']); row['dataset']=row['source_dataset']
                for k,p in enumerate(PARAMETERS):
                    row['actual_'+p]=float(row[p]); row['predicted_'+p]=float(clipped[j,k]); row['raw_predicted_'+p]=float(raw[j,k])
                rows.append(row)
            batch_index=ids[0]//2
            b={'signature':signature,'batch_index':batch_index,'seconds':loading+compute,'load_seconds':loading,'compute_seconds':compute,'rows':rows}
            save_json(batch_dir/f'batch_{batch_index:06d}.json',b); completed[batch_index]=b
            new_seconds+=loading+compute; rows_done+=len(ids); progress.update(len(ids))
            if batch_index%25==0:
                state={'pid':os.getpid(),'completed_samples':rows_done,'total_samples':len(val),'elapsed_this_session_seconds':time.perf_counter()-started,'last_batch':batch_index}
                save_json(OUT/'progress.json',state); print(json.dumps(state),flush=True)
        elapsed=time.perf_counter()-started
    if len(completed)!=n_batches: raise RuntimeError('Incomplete batch set')
    rows=[row for i in range(n_batches) for row in completed[i]['rows']]
    result=pd.DataFrame(rows)
    if result.sample_id.tolist()!=val.sample_id.tolist(): raise RuntimeError('Validation order mismatch')
    result.to_csv(OUT/'predictions.csv',index=False)
    duration=sum(b['seconds'] for b in completed.values())
    summary={'status':'complete','total_metadata_samples':len(df),'training_samples':len(train_idx),'validation_samples':len(val),'evaluated_samples':len(result),'excluded_samples':0,
             'checkpoint':str(checkpoint),'checkpoint_epoch':ckpt['epoch'],'model_config':dataclasses.asdict(ckpt['config']),'device':'cuda','gpu':env['gpu'],
             'inference_seconds':duration,'model_forward_transfer_seconds':sum(b['compute_seconds'] for b in completed.values()),'data_wait_seconds':sum(b['load_seconds'] for b in completed.values()),
             'wall_seconds_this_session':elapsed,'samples_per_second':len(result)/duration,'configuration':selected,
             'split_verified':'reconstructed using original algorithm/order and seed; all training scaler means/stds agree; original manifest absent, not cryptographic proof',
             'checkpoint_unchanged':sha(checkpoint)==provenance['checkpoint_sha256'],'scaler_unchanged':sha(scaler_path)==provenance['scaler_sha256'],
             'peak_allocated_mib':torch.cuda.max_memory_allocated()/2**20,**monitor.stats()}
    save_json(OUT/'evaluation_summary.json',summary)
    print(json.dumps(summary,indent=2),flush=True)
    # Report generation can also be rerun independently without model inference.
    from model_evaluation.generate_graphs import main as generate
    generate()
    lock.close()

if __name__=='__main__': main()
