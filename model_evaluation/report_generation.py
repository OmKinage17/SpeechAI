"""Evidence-bound Markdown reports and target provenance for final inference results."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

PARAMETERS = ('wpm', 'filler_count', 'stammer_count', 'pause_count', 'clarity', 'wer')
COUNTS = PARAMETERS[1:4]
LABELS = dict(zip(PARAMETERS, ('Speech rate', 'Filler target', 'Stammer target', 'Pause target', 'Clarity', 'WER proxy')))
UNITS = dict(zip(PARAMETERS, ('words/min (estimated for UCLASS/SEP)', 'annotation/proxy units', 'annotation/proxy units', 'annotation/proxy units', 'score (0–10)', 'disfluency ratio (0–1)')))
SCOPE = ('Classification measures proxy-target nonzero agreement (actual > 0; prediction >= 0.5), '
         'not event detection ground truth. The threshold is predefined, not optimized. '
         'Dataset definitions differ: heterogeneous dataset macro summaries are not equivalent real-world tasks. '
         'WER is a disfluency proxy, not conventional transcription Word Error Rate.')


def ground_truth(datasets):
    methods = {
        'UCLASS': [
            '20 * max(1, 6.5 - 1.5*s - 0.5*f), rounded to 1 decimal; assumes 3 seconds',
            'Interjection annotation field',
            's = Block + Prolongation + SoundRep + WordRep',
            '1 if Block > 0 else 0; block proxy, not measured acoustic pauses',
            'clip(9.5 - 1.8*s - 0.8*f, 2.5, 9.8), rounded to 1 decimal',
            'clip(s / max(1, 6.5 - 1.5*s - 0.5*f), 0, .95), rounded to 3 decimals'],
        'SEP-28k': [
            '20 * max(1, 7 - 1.4*s - .6*f), rounded to 1 decimal; assumes 3 seconds',
            'Interjection annotator votes (0–3), not event counts',
            's = int(round((Block + Prolongation + SoundRep + WordRep) / 2)); vote-derived proxy',
            'NaturalPause annotator votes (0–3), not event counts',
            'clip(9.8 - 2*PoorAudioQuality - 2.5*DifficultToUnderstand - 1.2*s, 1.5, 9.8)',
            'clip((s + .5*f) / max(1, 7 - 1.4*s - .6*f), 0, .90), rounded to 3 decimals'],
        'LibriStutter': [
            '60 * number of non-STUTTER annotation rows / (max(end) - min(start))',
            'Constant zero assigned by preprocessing; absence is not independently annotated',
            'Number of rows with label > 0 OR word == STUTTER',
            'Count adjacent annotation gaps > .6 seconds after sorting by start',
            'clip(9.6 - 1.5*s, 3, 9.8), rounded to 1 decimal',
            'clip(s / max(1, non-STUTTER row count), 0, .85), rounded to 3 decimals']}
    rows = []
    for dataset in datasets:
        for i, parameter in enumerate(PARAMETERS):
            known = dataset in methods
            rows.append(dict(dataset=dataset, parameter=parameter,
                ground_truth_source=('Original annotation fields transformed by prepare_unified_dataset.py' if known else 'Unverified dataset'),
                target_generation_method=methods.get(dataset, ['Unknown'] * 6)[i],
                human_or_automatic='Automatically transformed annotation-derived target; no independent human verification established',
                evaluation_reliability='Agreement with stored training target only',
                known_limitations=('Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. '
                    'Annotation provenance alone does not establish clinical validity.'), units=UNITS[parameter]))
    return pd.DataFrame(rows)


def table(frame):
    """Markdown without an optional tabulate dependency."""
    def cell(value):
        if value is None or (isinstance(value, (float, np.floating)) and not np.isfinite(value)):
            return 'N/A'
        if isinstance(value, (float, np.floating)):
            return f'{value:.6g}'
        return str(value).replace('|', '\\|').replace('\n', ' ')
    return '\n'.join(['| ' + ' | '.join(map(str, frame.columns)) + ' |',
                       '| ' + ' | '.join(['---'] * len(frame.columns)) + ' |'] +
                      ['| ' + ' | '.join(cell(v) for v in row) + ' |' for row in frame.itertuples(index=False, name=None)])


def write_reports(folder: Path, predictions, regression, classification, comparison, provenance, gt, supplement=None):
    folder.mkdir(parents=True, exist_ok=True)
    combined = regression[(regression.dataset == 'Combined') & (regression.prediction_variant == 'predicted')]
    cls = classification[classification.dataset == 'Combined']
    reg_table = table(combined[['parameter', 'units', 'n', 'mae', 'mse', 'rmse', 'r2']])
    cls_table = table(cls[['parameter', 'accuracy', 'precision', 'recall', 'f1', 'balanced_accuracy', 'specificity', 'reason']])
    dataset_table = table(comparison)
    evidence = '\n\n'.join('### ' + name + ('\n\n[Raw evidence](' + value['raw_artifact'] + ')' if isinstance(value,dict) and 'raw_artifact' in value else '') + '\n\n```json\n' + json.dumps(value, indent=2, ensure_ascii=False) + '\n```'
                             for name, value in provenance.items())
    benchmark = provenance.get('benchmark.json', {})
    selected = benchmark.get('selected', {}) if isinstance(benchmark, dict) else {}
    benchmark_note = ('Benchmark selection unavailable; precision and batching are not inferred.' if not selected else
        'Benchmark-selected configuration: batch size ' + str(selected.get('batch_size', 'N/A')) +
        ', precision ' + str(selected.get('precision', 'N/A')) + ', workers ' + str(selected.get('workers', 'N/A')) +
        '. Selection rule: ' + str(benchmark.get('selection_rule', 'Unavailable')) +
        ' Benchmark timings are measured on the benchmark subset; estimated_full_seconds is an extrapolation, '
        'not measured final inference time. Final timing must be read from evaluation_summary.json. '
        'Batch padding context affects this model: keep the original ordered pair grouping for reproducibility. '
        'Rejected precision/batching trials are diagnostics, not publication prediction sources.')
    methods = '''The reporting stage consumes final inference rows and does not load or alter model weights.
Source implementation: Wav2Vec2 backbone, learned attention pooling, and a six-output regression head
(Linear, LayerNorm, GELU, dropout; default hidden dimensions 256 then 128).
Training source uses AdamW with head/pooling learning rate 1e-4, backbone 2e-5, cosine annealing,
weighted SmoothL1 loss, five frozen-backbone warmup epochs, and gradient clipping at 1.0.
These are source defaults, not proof of the checkpoint run configuration. The training CLI defaults
to 25 epochs while ScorerConfig defaults to 30; the actual checkpoint epoch and run settings must
come from the provenance below, and are unavailable if absent.

Training splits metadata row indices with sklearn train_test_split(shuffle=True), default seed 42,
validation fraction .2. Reproduction requires identical metadata ordering and filtering, not a fresh split.
The evaluator's split verification, exclusions, hashes and overlap findings are reproduced below;
missing audit fields remain unverified. Matching scaler statistics corroborates reconstruction but
does not independently prove absence of speaker or recording leakage.

Training preprocessing uses librosa mono resampling (default 16 kHz), first 15 seconds for validation,
peak normalization above 1e-4, batch zero padding and binary attention masks. Training uses random crops.
The target scaler fits training means and population standard deviations, replacing near-zero standard
deviations with 1. Inverse scaling is z*std+mean. Its standard inverse_transform clips outputs below zero,
clarity above 10 and WER proxy above 1. Primary reporting uses predicted_* exactly as supplied;
raw_predicted_* values, when present, are reported separately as sensitivity results without further clipping.
The output order is wpm, filler_count, stammer_count, pause_count, clarity, wer.

Only finite actual/predicted pairs contribute to each metric; valid and excluded pair counts are saved.
R² is N/A for fewer than two pairs or a constant actual target. Negative R² is preserved.
No MAE/MSE/RMSE average across incompatible output units is reported.
For binary targets, actual > 0 and predicted >= .5 define positive; negative actual labels are excluded.
Undefined denominators give N/A. Accuracy and confusion counts remain descriptive for one-class samples;
balanced accuracy and both-class macro/weighted summaries are N/A when actual classes are constant.
Unsupported rate, clarity and WER classifications are N/A: composite scoring reference ranges do not
establish independently validated class labels. Per-dataset cross-task macro summaries require both actual
classes and defined metrics for each included task. Their contributors are explicitly listed.
Figure 4 is descriptive proxy agreement, not a ranking of equivalent detection tasks.

For e = prediction - actual: MAE = mean(|e|), MSE = mean(e²), RMSE = sqrt(MSE),
R² = 1 - sum(e²)/sum((actual - mean(actual))²).
Accuracy = (TP+TN)/N; precision = TP/(TP+FP); recall = TP/(TP+FN);
F1 = 2TP/(2TP+FP+FN); specificity = TN/(TN+FP);
balanced accuracy = (recall+specificity)/2. Class macro means give equal weight to two labels;
class weighted means weight each label by actual support. Undefined terms are never filled with zero.
ROC AUC and average precision use continuous supplied predictions only when both classes exist.

Reproduce after final inference completes: `python -m model_evaluation.generate_graphs`.
Alternate input/output: `--predictions PATH --output-dir PATH`. Source CSV SHA-256 and available
evaluation_summary.json/audit.json are recorded in report_provenance.json. PNG figures use 600 dpi;
PDF exports preserve vector text. No inference, retraining, threshold optimization or fallback occurs here.
'''
    limitations = '''These are validation-set results, not independent test-set results. Selecting the checkpoint
on validation loss creates selection bias. Generalization to unseen speakers, recordings, microphones or
clinical populations is not established. Sample-level splitting can share speakers and source recordings;
absence of leakage must not be claimed without a matching audit. Duplicate or excluded audio can alter
coverage; see provenance. Missing audit information remains unavailable, not a clean bill of health.

Class imbalance can inflate accuracy; constant LibriStutter filler labels cannot establish filler detection.
SEP-28k fields encode annotator votes, not event counts. UCLASS pause is a block-derived indicator.
LibriStutter pauses are timing-gap rules and its filler target is hardcoded zero. WPM and clarity often
derive from formulas; WER is a disfluency ratio, never transcription WER. Agreement with these targets
does not independently validate speech-rate measurement, clinical clarity, or event detection.
Full-recording labels may mismatch the 15-second validation crop, particularly for LibriStutter.
Dataset target definitions and clip lengths differ, so combined metrics mix heterogeneous objectives.
Cross-task macro summaries can include different tasks and are descriptive only; Figure 4 is not an
equivalent-task benchmark. Unsupported classification thresholds remain N/A. Clipping changes errors;
raw prediction metrics, if supplied, help reveal this effect. No uncertainty intervals or significance
claims are made. An independently annotated, speaker-disjoint test set is needed for real-world claims.
'''
    methods += '\n\n' + benchmark_note + '\n'
    captions = '''1. Combined validation proxy-target nonzero agreement at a predefined threshold of .5; missing bars are N/A.
2. Regression errors on original target scales (MSE in squared units); axes differ and errors must not be averaged across outputs.
3. Confusion matrices for proxy-target nonzero agreement; rows actual, columns predicted, zero/nonzero target labels.
4. Descriptive dataset proxy-agreement macro metrics; heterogeneous definitions preclude equivalent-task ranking.
Supporting figures show actual/predicted pairs, residuals (prediction minus actual), label distributions,
dataset sample counts, and ROC/precision-recall curves only where both actual classes are available.
'''
    failures = []
    for p in PARAMETERS:
        a = pd.to_numeric(predictions['actual_' + p], errors='coerce')
        b = pd.to_numeric(predictions['predicted_' + p], errors='coerce')
        valid = np.isfinite(a) & np.isfinite(b)
        for idx in (b[valid] - a[valid]).abs().nlargest(3).index:
            failures.append(dict(parameter=p, sample_id=predictions.at[idx, 'sample_id'], dataset=predictions.at[idx, 'source_dataset'],
                                 actual=a[idx], predicted=b[idx], absolute_error=abs(b[idx]-a[idx])))
    interpretation = ('Larger absolute errors identify disagreement with stored targets, not clinically verified failures. '
                      'The table below lists the three largest errors per output without comparing their incompatible units. '
                      'Positive R² indicates improvement over a constant sample-mean reference; negative R² indicates worse squared error. '
                      'TN/FP/FN/TP refer to zero/nonzero proxy labels. High accuracy alone is not evidence of robust minority-class recall. '
                      'Strengths and weaknesses should be judged jointly from regression errors, class supports, and dataset-specific results.\n\n' + table(pd.DataFrame(failures)))
    common = '\n\n' + SCOPE + '\n\n## Regression\n\n' + reg_table + '\n\n## Classification\n\n' + cls_table + '\n\n## Dataset summaries\n\n' + dataset_table
    documents = {
        'MODEL_EVALUATION_REPORT.md': '# Model evaluation report\n\n' + f'Evaluated CSV rows: {len(predictions)}. Validation-set evaluation only.' + common + '\n\n## Method and configuration\n\n' + methods + '\n\n## Target reliability\n\n' + table(gt) + '\n\n## Interpretation and failure cases\n\n' + interpretation + '\n\n## Limitations and recommendations\n\n' + limitations + '\n\n## Run provenance\n\n' + evidence,
        'RESEARCH_PAPER_RESULTS.md': '# Results and discussion\n\n' + f'The supplied validation inference file contains {len(predictions)} evaluated samples. Regression is the primary evaluation.' + common + '\n\n## Experimental setup and equations\n\n' + methods + '\n\n## Discussion\n\n' + interpretation + '\n\n## Figure captions\n\n' + captions + '\n\n## Research limitations\n\n' + limitations + '\n\n## Run evidence\n\n' + evidence,
        'EVALUATION_METHODOLOGY.md': '# Evaluation methodology\n\n' + methods + '\n\n' + SCOPE + '\n\n## Ground truth definitions\n\n' + table(gt) + '\n\n## Provenance and verification evidence\n\n' + evidence,
        'LIMITATIONS.md': '# Limitations\n\n' + limitations + '\n\n' + SCOPE + '\n\n## Observed class supports\n\n' + table(classification[['dataset','parameter','positive_support','negative_support','reason']]) + '\n\n## Audit evidence\n\n' + evidence}
    for name, content in documents.items():
        notice = ('**Scope: full reconstructed validation diagnostics, affected by cross-split audio leakage; '
                  'not clean heldout or independent test results.** The historical training split manifest is absent. '
                  'Matching scaler statistics only corroborates a reconstruction from current metadata; it cannot '
                  'definitively verify historical row membership. Matching checkpoint/history metrics after rounding '
                  'would add reproduction evidence, not establish a leakage-free split.\n\n')
        audit = provenance.get('audit.json', {})
        audio = audit.get('audio', {})
        notice += ('Audit: ' + str(audio.get('duplicate_hash_groups','N/A')) + ' duplicate file-hash groups; ' +
                   str(audio.get('cross_train_val_hash_groups','N/A')) + ' cross-training/validation file-hash groups. '
                   'Detailed audit is linked in provenance, not reproduced in full.\n\n')
        extra = ''
        if supplement is not None:
            sr,sc,sd,counts = supplement
            extra = ('\n\n## Leakage-filtered supplementary analysis\n\n' + table(counts) +
                '\n\nValidation rows whose complete-file SHA-256 occurs in reconstructed training were excluded '
                'after inference. Predictions and original pair/padding context were preserved. '
                'This removes known byte-identical train/validation audio only; it does not remove differently '
                'encoded duplicate waveforms, speaker/recording overlap, checkpoint selection bias, or historical '
                'split uncertainty. It is a sensitivity analysis, not a clean independent test set. '
                'Exclusion reasons are in [leakage_excluded_samples.csv](../results/leakage_excluded_samples.csv).\n\n' +
                '### Supplementary combined regression\n\n' + table(sr[(sr.dataset == 'Combined') & (sr.prediction_variant == 'predicted')][['parameter','n','mae','mse','rmse','r2']]) +
                '\n\n### Supplementary combined proxy agreement\n\n' + table(sc[sc.dataset == 'Combined'][['parameter','n','accuracy','precision','recall','f1','reason']]) +
                '\n\n### Supplementary dataset comparison\n\n' + table(sd))
        (folder / name).write_text(notice + content + extra + '\n', encoding='utf-8')
