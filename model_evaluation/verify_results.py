"""Read-only integrity checks of real inference, with a saved verification report."""
from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'model_evaluation/results'
PARAMETERS=['wpm','filler_count','stammer_count','pause_count','clarity','wer']

def main():
    predictions=pd.read_csv(OUT/'predictions.csv')
    manifest=pd.read_csv(OUT/'validation_split_manifest.csv')
    original=pd.read_csv(ROOT/'dataset/metadata.csv')
    summary=json.loads((OUT/'evaluation_summary.json').read_text())
    provenance=json.loads((OUT/'run_provenance.json').read_text())
    assert len(predictions)==len(manifest)==7474
    assert predictions.sample_id.is_unique
    assert predictions.sample_id.tolist()==manifest.sample_id.tolist()==provenance['validation_ids']
    checks={'sample_count':7474,'unique_ids_and_original_validation_order':True,'targets_exactly_match_metadata':True}
    for p in PARAMETERS:
        np.testing.assert_array_equal(predictions['actual_'+p].values,original.iloc[predictions.sample_id][p].values)
        assert np.isfinite(predictions['predicted_'+p]).all()
        assert np.isfinite(predictions['raw_predicted_'+p]).all()
    metrics=pd.read_csv(OUT/'regression_metrics.csv')
    for p in PARAMETERS:
        row=metrics[(metrics.dataset=='Combined') & (metrics.parameter==p) & (metrics.prediction_variant=='predicted')].iloc[0]
        y=predictions['actual_'+p].values; z=predictions['predicted_'+p].values
        expected=[mean_absolute_error(y,z),mean_squared_error(y,z),np.sqrt(mean_squared_error(y,z)),r2_score(y,z)]
        np.testing.assert_allclose(row[['mae','mse','rmse','r2']].to_numpy(dtype=float),expected,rtol=1e-10,atol=1e-10)
    checks['all_six_combined_regression_metrics_match_sklearn']=True
    for filename,key in [('checkpoints/best_model.pt','checkpoint_sha256'),('checkpoints/scaler.json','scaler_sha256'),('dataset/metadata.csv','metadata_sha256')]:
        with (ROOT/filename).open('rb') as f: digest=hashlib.file_digest(f,'sha256').hexdigest()
        assert digest==provenance[key]
    checks['checkpoint_scaler_metadata_unchanged']=True
    audit=json.loads((OUT/'audit.json').read_text())
    before=audit['preservation']['before']
    for path, info in before.items():
        with (ROOT/path).open('rb') as f:
            digest=hashlib.file_digest(f,'sha256').hexdigest()
        assert digest==info['sha256'], f'Original file changed: {path}'
    checks['original_files_preserved_after_full_inference']=len(before)
    checks['all_predictions_finite']=True
    checks['all_batch_checkpoints_present']=len(list((OUT/'batches').glob('batch_*.json')))==3737
    checks['cuda_device']=summary['device']
    assert checks['all_batch_checkpoints_present'] and checks['cuda_device']=='cuda'
    (OUT/'verification.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')
    (OUT/'progress.json').write_text(json.dumps({'status':'complete','completed_samples':7474,'total_samples':7474,'verification':'verification.json'},indent=2),encoding='utf-8')
    print(json.dumps(checks,indent=2))

if __name__=='__main__': main()
