**Scope: full reconstructed validation diagnostics, affected by cross-split audio leakage; not clean heldout or independent test results.** The historical training split manifest is absent. Matching scaler statistics only corroborates a reconstruction from current metadata; it cannot definitively verify historical row membership. Matching checkpoint/history metrics after rounding would add reproduction evidence, not establish a leakage-free split.

Audit: 141 duplicate file-hash groups; 48 cross-training/validation file-hash groups. Detailed audit is linked in provenance, not reproduced in full.

# Model evaluation report

Evaluated CSV rows: 7474. Validation-set evaluation only.

Classification measures proxy-target nonzero agreement (actual > 0; prediction >= 0.5), not event detection ground truth. The threshold is predefined, not optimized. Dataset definitions differ: heterogeneous dataset macro summaries are not equivalent real-world tasks. WER is a disfluency proxy, not conventional transcription Word Error Rate.

## Regression

| parameter | units | n | mae | mse | rmse | r2 |
| --- | --- | --- | --- | --- | --- | --- |
| wpm | words/min (estimated for UCLASS/SEP) | 7474 | 13.4314 | 390.596 | 19.7635 | 0.635077 |
| filler_count | annotation/proxy units | 7474 | 0.301934 | 0.288832 | 0.537431 | 0.698969 |
| stammer_count | annotation/proxy units | 7474 | 0.413354 | 0.434468 | 0.659142 | 0.557449 |
| pause_count | annotation/proxy units | 7474 | 0.391471 | 0.316023 | 0.562159 | 0.248037 |
| clarity | score (0–10) | 7474 | 0.969451 | 2.36255 | 1.53706 | 0.383792 |
| wer | disfluency ratio (0–1) | 7474 | 0.116444 | 0.0358931 | 0.189455 | 0.514588 |

## Classification

| parameter | accuracy | precision | recall | f1 | balanced_accuracy | specificity | reason |
| --- | --- | --- | --- | --- | --- | --- | --- |
| wpm | N/A | N/A | N/A | N/A | N/A | N/A | No validated classification target/threshold; scoring ranges are not ground truth |
| filler_count | 0.870083 | 0.822876 | 0.69447 | 0.75324 | 0.817366 | 0.940262 |  |
| stammer_count | 0.809339 | 0.850044 | 0.757911 | 0.801338 | 0.810107 | 0.862303 |  |
| pause_count | 0.74806 | 0.649874 | 0.596072 | 0.621812 | 0.712533 | 0.828993 |  |
| clarity | N/A | N/A | N/A | N/A | N/A | N/A | No validated classification target/threshold; scoring ranges are not ground truth |
| wer | N/A | N/A | N/A | N/A | N/A | N/A | No validated classification target/threshold; scoring ranges are not ground truth |

## Dataset summaries

| dataset | evaluated_samples | aggregation | included_tasks | task_count | accuracy | precision | recall | f1 | evaluation_scope |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LibriStutter | 973 | unweighted across valid proxy tasks; heterogeneous meanings | stammer_count;pause_count | 2 | 0.961459 | 0.976492 | 0.894166 | 0.932208 | full_reconstructed_validation_diagnostic |
| SEP-28k | 5539 | unweighted across valid proxy tasks; heterogeneous meanings | filler_count;stammer_count;pause_count | 3 | 0.767106 | 0.738328 | 0.637384 | 0.684062 | full_reconstructed_validation_diagnostic |
| UCLASS | 962 | unweighted across valid proxy tasks; heterogeneous meanings | filler_count;stammer_count;pause_count | 3 | 0.884962 | 0.807573 | 0.76254 | 0.776302 | full_reconstructed_validation_diagnostic |
| Combined | 7474 | unweighted across valid proxy tasks; heterogeneous meanings | filler_count;stammer_count;pause_count | 3 | 0.809161 | 0.774265 | 0.682818 | 0.725463 | full_reconstructed_validation_diagnostic |

## Method and configuration

The reporting stage consumes final inference rows and does not load or alter model weights.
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


Benchmark-selected configuration: batch size 2, precision fp32, workers 0. Selection rule: Fastest stable FP32 original-pair configuration; changed padding context and mixed precision benchmarked but not used for publication. Benchmark timings are measured on the benchmark subset; estimated_full_seconds is an extrapolation, not measured final inference time. Final timing must be read from evaluation_summary.json. Batch padding context affects this model: keep the original ordered pair grouping for reproducibility. Rejected precision/batching trials are diagnostics, not publication prediction sources.


## Target reliability

| dataset | parameter | ground_truth_source | target_generation_method | human_or_automatic | evaluation_reliability | known_limitations | units |
| --- | --- | --- | --- | --- | --- | --- | --- |
| LibriStutter | wpm | Original annotation fields transformed by prepare_unified_dataset.py | 60 * number of non-STUTTER annotation rows / (max(end) - min(start)) | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | words/min (estimated for UCLASS/SEP) |
| LibriStutter | filler_count | Original annotation fields transformed by prepare_unified_dataset.py | Constant zero assigned by preprocessing; absence is not independently annotated | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | annotation/proxy units |
| LibriStutter | stammer_count | Original annotation fields transformed by prepare_unified_dataset.py | Number of rows with label > 0 OR word == STUTTER | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | annotation/proxy units |
| LibriStutter | pause_count | Original annotation fields transformed by prepare_unified_dataset.py | Count adjacent annotation gaps > .6 seconds after sorting by start | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | annotation/proxy units |
| LibriStutter | clarity | Original annotation fields transformed by prepare_unified_dataset.py | clip(9.6 - 1.5*s, 3, 9.8), rounded to 1 decimal | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | score (0–10) |
| LibriStutter | wer | Original annotation fields transformed by prepare_unified_dataset.py | clip(s / max(1, non-STUTTER row count), 0, .85), rounded to 3 decimals | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | disfluency ratio (0–1) |
| SEP-28k | wpm | Original annotation fields transformed by prepare_unified_dataset.py | 20 * max(1, 7 - 1.4*s - .6*f), rounded to 1 decimal; assumes 3 seconds | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | words/min (estimated for UCLASS/SEP) |
| SEP-28k | filler_count | Original annotation fields transformed by prepare_unified_dataset.py | Interjection annotator votes (0–3), not event counts | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | annotation/proxy units |
| SEP-28k | stammer_count | Original annotation fields transformed by prepare_unified_dataset.py | s = int(round((Block + Prolongation + SoundRep + WordRep) / 2)); vote-derived proxy | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | annotation/proxy units |
| SEP-28k | pause_count | Original annotation fields transformed by prepare_unified_dataset.py | NaturalPause annotator votes (0–3), not event counts | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | annotation/proxy units |
| SEP-28k | clarity | Original annotation fields transformed by prepare_unified_dataset.py | clip(9.8 - 2*PoorAudioQuality - 2.5*DifficultToUnderstand - 1.2*s, 1.5, 9.8) | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | score (0–10) |
| SEP-28k | wer | Original annotation fields transformed by prepare_unified_dataset.py | clip((s + .5*f) / max(1, 7 - 1.4*s - .6*f), 0, .90), rounded to 3 decimals | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | disfluency ratio (0–1) |
| UCLASS | wpm | Original annotation fields transformed by prepare_unified_dataset.py | 20 * max(1, 6.5 - 1.5*s - 0.5*f), rounded to 1 decimal; assumes 3 seconds | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | words/min (estimated for UCLASS/SEP) |
| UCLASS | filler_count | Original annotation fields transformed by prepare_unified_dataset.py | Interjection annotation field | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | annotation/proxy units |
| UCLASS | stammer_count | Original annotation fields transformed by prepare_unified_dataset.py | s = Block + Prolongation + SoundRep + WordRep | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | annotation/proxy units |
| UCLASS | pause_count | Original annotation fields transformed by prepare_unified_dataset.py | 1 if Block > 0 else 0; block proxy, not measured acoustic pauses | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | annotation/proxy units |
| UCLASS | clarity | Original annotation fields transformed by prepare_unified_dataset.py | clip(9.5 - 1.8*s - 0.8*f, 2.5, 9.8), rounded to 1 decimal | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | score (0–10) |
| UCLASS | wer | Original annotation fields transformed by prepare_unified_dataset.py | clip(s / max(1, 6.5 - 1.5*s - 0.5*f), 0, .95), rounded to 3 decimals | Automatically transformed annotation-derived target; no independent human verification established | Agreement with stored training target only | Dataset-specific proxies; labels cover full recording while model may see first 15 seconds. Annotation provenance alone does not establish clinical validity. | disfluency ratio (0–1) |

## Interpretation and failure cases

Larger absolute errors identify disagreement with stored targets, not clinically verified failures. The table below lists the three largest errors per output without comparing their incompatible units. Positive R² indicates improvement over a constant sample-mean reference; negative R² indicates worse squared error. TN/FP/FN/TP refer to zero/nonzero proxy labels. High accuracy alone is not evidence of robust minority-class recall. Strengths and weaknesses should be judged jointly from regression errors, class supports, and dataset-specific results.

| parameter | sample_id | dataset | actual | predicted | absolute_error |
| --- | --- | --- | --- | --- | --- |
| wpm | 19664 | SEP-28k | 32 | 132.812 | 100.812 |
| wpm | 13903 | SEP-28k | 28 | 128.083 | 100.083 |
| wpm | 32367 | SEP-28k | 28 | 119.542 | 91.5424 |
| filler_count | 26936 | SEP-28k | 3 | 0.0336684 | 2.96633 |
| filler_count | 22003 | SEP-28k | 3 | 0.0572839 | 2.94272 |
| filler_count | 25158 | SEP-28k | 3 | 0.0787469 | 2.92125 |
| stammer_count | 13903 | SEP-28k | 4 | 0.38576 | 3.61424 |
| stammer_count | 32367 | SEP-28k | 4 | 0.619074 | 3.38093 |
| stammer_count | 19664 | SEP-28k | 3 | 0.180166 | 2.81983 |
| pause_count | 7571 | LibriStutter | 3 | 0.130278 | 2.86972 |
| pause_count | 27801 | SEP-28k | 3 | 0.173345 | 2.82666 |
| pause_count | 11489 | SEP-28k | 3 | 0.188027 | 2.81197 |
| clarity | 14535 | SEP-28k | 1.5 | 9.47961 | 7.97961 |
| clarity | 12208 | SEP-28k | 1.5 | 9.22374 | 7.72374 |
| clarity | 32650 | SEP-28k | 1.5 | 9.09821 | 7.59821 |
| wer | 20257 | SEP-28k | 0.9 | 0.00242928 | 0.897571 |
| wer | 10994 | SEP-28k | 0.9 | 0.0110777 | 0.888922 |
| wer | 32587 | SEP-28k | 0.9 | 0.020552 | 0.879448 |

## Limitations and recommendations

These are validation-set results, not independent test-set results. Selecting the checkpoint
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


## Run provenance

### prediction_file

```json
"E:\\Speech_ML\\model_evaluation\\results\\predictions.csv"
```

### prediction_sha256

```json
"f2c9b323f54858e146bd667a7cf76c5a76061a6a83508555d00d55c79e779b34"
```

### evaluated_csv_rows

```json
7474
```

### classification_scope

```json
"Classification measures proxy-target nonzero agreement (actual > 0; prediction >= 0.5), not event detection ground truth. The threshold is predefined, not optimized. Dataset definitions differ: heterogeneous dataset macro summaries are not equivalent real-world tasks. WER is a disfluency proxy, not conventional transcription Word Error Rate."
```

### evaluation_summary.json

[Raw evidence](../results/evaluation_summary.json)

```json
{
  "status": "complete",
  "total_metadata_samples": 37370,
  "training_samples": 29896,
  "validation_samples": 7474,
  "evaluated_samples": 7474,
  "excluded_samples": 0,
  "checkpoint": "E:\\Speech_ML\\checkpoints\\best_model.pt",
  "checkpoint_epoch": 10,
  "model_config": {
    "backbone_name": "facebook/wav2vec2-base",
    "sample_rate": 16000,
    "max_audio_length_seconds": 15.0,
    "parameter_names": {
      "entry_count": 6
    },
    "num_parameters": 6,
    "hidden_dim": 256,
    "dropout": 0.2,
    "batch_size": 2,
    "learning_rate": 0.0001,
    "backbone_lr": 2e-05,
    "weight_decay": 0.01,
    "epochs": 25,
    "freeze_backbone_epochs": 5,
    "loss_type": "huber",
    "parameter_weights": {
      "wpm": 1.0,
      "filler_count": 1.2,
      "stammer_count": 1.2,
      "pause_count": 1.0,
      "clarity": 1.5,
      "wer": 1.5
    },
    "ideal_wpm_min": 120.0,
    "ideal_wpm_max": 150.0
  },
  "device": "cuda",
  "gpu": "NVIDIA GeForce RTX 3050 Laptop GPU",
  "inference_seconds": 384.111922696291,
  "model_forward_transfer_seconds": 354.4066993974848,
  "data_wait_seconds": 29.70522329880623,
  "wall_seconds_this_session": 392.302846400009,
  "samples_per_second": 19.457870371572742,
  "configuration": {
    "batch_size": 2,
    "precision": "fp32",
    "workers": 0,
    "pinned_memory": false,
    "samples": 100,
    "seconds": 3.283842300006654,
    "samples_per_second": 30.45213224758003,
    "data_wait_seconds": 0.36097969993716106,
    "transfer_forward_download_seconds": 2.920363599958364,
    "estimated_full_seconds": 245.43437350249732,
    "peak_allocated_mib": 753.5263671875,
    "peak_reserved_mib": 900.0,
    "gpu_utilization_mean_percent": 73.33333333333333,
    "gpu_utilization_peak_percent": 97.0,
    "nvidia_smi_peak_vram_mib": 987.0,
    "gpu_monitor_samples": 6,
    "max_normalized_difference": 0.0,
    "max_original_scale_difference_by_output": {
      "wpm": 0.0,
      "filler_count": 0.0,
      "stammer_count": 0.0,
      "pause_count": 0.0,
      "clarity": 0.0,
      "wer": 0.0
    },
    "consistency_pass": true,
    "count_threshold_changes": 0,
    "eligible_for_publication_run": true
  },
  "split_verified": "reconstructed using original algorithm/order and seed; all training scaler means/stds agree; original manifest absent, not cryptographic proof",
  "checkpoint_unchanged": true,
  "scaler_unchanged": true,
  "peak_allocated_mib": 753.5263671875,
  "gpu_utilization_mean_percent": 87.34548335974644,
  "gpu_utilization_peak_percent": 100.0,
  "nvidia_smi_peak_vram_mib": 997.0,
  "gpu_monitor_samples": 631,
  "raw_artifact": "../results/evaluation_summary.json"
}
```

### audit.json

[Raw evidence](../results/audit.json)

```json
{
  "created_utc": "2026-11-25T02:37:17.475756+00:00",
  "scope": "All physical audio files under configured dataset root, including files absent from metadata; headers only, no inference or decoding.",
  "metadata": "E:\\Speech_ML\\dataset\\metadata.csv",
  "metadata_rows": 37370,
  "source_counts": {
    "UCLASS": 4712,
    "LibriStutter": 4736,
    "SEP-28k": 27922
  },
  "split": {
    "seed": 42,
    "validation_fraction": 0.2,
    "train_rows": 29896,
    "val_rows": 7474,
    "implementation": "stdlib reproduction of NumPy RandomState MT19937 permutation and sklearn ShuffleSplit",
    "config_matches": true,
    "scaler_statistics": {
      "wpm": {
        "means": {
          "computed": 115.2436847738828,
          "stored": 115.2436847738828,
          "absolute_difference": 0.0,
          "match": true
        },
        "stds": {
          "computed": 32.66126776603654,
          "stored": 32.66126776603654,
          "absolute_difference": 0.0,
          "match": true
        },
        "mins": {
          "computed": 20.0,
          "stored": 20.0,
          "absolute_difference": 0.0,
          "match": true
        },
        "maxs": {
          "computed": 333.3,
          "stored": 333.3,
          "absolute_difference": 0.0,
          "match": true
        },
        "match": true
      },
      "filler_count": {
        "means": {
          "computed": 0.5271942734814022,
          "stored": 0.5271942734814022,
          "absolute_difference": 0.0,
          "match": true
        },
        "stds": {
          "computed": 0.9588797961486043,
          "stored": 0.9588797961486043,
          "absolute_difference": 0.0,
          "match": true
        },
        "mins": {
          "computed": 0.0,
          "stored": 0.0,
          "absolute_difference": 0.0,
          "match": true
        },
        "maxs": {
          "computed": 3.0,
          "stored": 3.0,
          "absolute_difference": 0.0,
          "match": true
        },
        "match": true
      },
      "stammer_count": {
        "means": {
          "computed": 0.8715881723307466,
          "stored": 0.8715881723307466,
          "absolute_difference": 0.0,
          "match": true
        },
        "stds": {
          "computed": 0.9924458282557634,
          "stored": 0.9924458282557634,
          "absolute_difference": 0.0,
          "match": true
        },
        "mins": {
          "computed": 0.0,
          "stored": 0.0,
          "absolute_difference": 0.0,
          "match": true
        },
        "maxs": {
          "computed": 4.0,
          "stored": 4.0,
          "absolute_difference": 0.0,
          "match": true
        },
        "match": true
      },
      "pause_count": {
        "means": {
          "computed": 0.41784854161091783,
          "stored": 0.41784854161091783,
          "absolute_difference": 0.0,
          "match": true
        },
        "stds": {
          "computed": 0.6439815237333819,
          "stored": 0.6439815237333819,
          "absolute_difference": 0.0,
          "match": true
        },
        "mins": {
          "computed": 0.0,
          "stored": 0.0,
          "absolute_difference": 0.0,
          "match": true
        },
        "maxs": {
          "computed": 4.0,
          "stored": 4.0,
          "absolute_difference": 0.0,
          "match": true
        },
        "match": true
      },
      "clarity": {
        "means": {
          "computed": 7.983348943002409,
          "stored": 7.983348943002409,
          "absolute_difference": 0.0,
          "match": true
        },
        "stds": {
          "computed": 1.9536642385986156,
          "stored": 1.9536642385986156,
          "absolute_difference": 0.0,
          "match": true
        },
        "mins": {
          "computed": 1.5,
          "stored": 1.5,
          "absolute_difference": 0.0,
          "match": true
        },
        "maxs": {
          "computed": 9.8,
          "stored": 9.8,
          "absolute_difference": 0.0,
          "match": true
        },
        "match": true
      },
      "wer": {
        "means": {
          "computed": 0.22464744447417714,
          "stored": 0.22464744447417714,
          "absolute_difference": 0.0,
          "match": true
        },
        "stds": {
          "computed": 0.2673650377705013,
          "stored": 0.2673650377705013,
          "absolute_difference": 0.0,
          "match": true
        },
        "mins": {
          "computed": 0.0,
          "stored": 0.0,
          "absolute_difference": 0.0,
          "match": true
        },
        "maxs": {
          "computed": 0.95,
          "stored": 0.95,
          "absolute_difference": 0.0,
          "match": true
        },
        "match": true
      }
    },
    "all_24_statistics_match": true,
    "validation_manifest": {
      "exists": true,
      "index_column": "sample_id",
      "historical_original_manifest_available": false,
      "ordered_indices_match": true,
      "metadata_rows_match": true
    },
    "uncertainty": "Scaler statistics corroborate the reconstructed split of CURRENT metadata, not cryptographic proof of original row ordering or historical membership. No original training split manifest is available. Identical six-target vectors may exchange row identities across train/val without changing any scaler statistic. Distinct vectors can also share aggregate moments/extrema; additional ambiguity is not exhaustively enumerated. Existing evaluation manifest is a derived consistency check, not historical proof.",
    "cross_split_identical_target_groups": 347,
    "rows_in_cross_split_identical_target_groups": 32729,
    "indistinguishable_memberships_log10_lower_bound": 6884.731857656203,
    "lower_bound_exact_definition": "Product over identical-target groups of binomial(group_size, current_validation_count); includes current assignment and ignores further aggregate-statistic collisions."
  },
  "audio": {
    "physical_files": 41787,
    "unreferenced_files": 4417,
    "resolution_counts": {
      "alias": 37370
    },
    "header_status_counts": {
      "ok": 41374,
      "empty_or_invalid_header": 413
    },
    "missing_metadata_audio_rows": 0,
    "rows_missing_or_invalid_labels": 0,
    "rows_missing_metadata_fields": 0,
    "duplicate_hash_groups": 141,
    "cross_train_val_hash_groups": 48,
    "hash_semantics": "SHA-256 of complete file bytes; differently encoded versions of the same waveform are not detected. Header success does not prove full payload decodability."
  },
  "identifiers": {
    "rules": "UCLASS recording = full prefix before _fluent/_dysfluent; speaker = anchored M/F_numeric subject token. Libri speaker/chapter parsed only from numeric speaker-chapter-utterance. SEP recording = show + episode parsed from show_episode_clip; speaker always unknown. These are filename identifiers, not verified real-person identities; unmatched names remain unknown.",
    "unknown_speaker_metadata_rows": 27922,
    "unknown_recording_metadata_rows": 0,
    "cross_split_overlap": {
      "speaker_id": {
        "Libri:103": {
          "train": {
            "entry_count": 81
          },
          "val": {
            "entry_count": 21
          }
        },
        "Libri:1088": {
          "train": {
            "entry_count": 91
          },
          "val": {
            "entry_count": 21
          }
        },
        "Libri:1334": {
          "train": {
            "entry_count": 83
          },
          "val": {
            "entry_count": 24
          }
        },
        "Libri:1502": {
          "train": {
            "entry_count": 109
          },
          "val": {
            "entry_count": 27
          }
        },
        "Libri:1743": {
          "train": {
            "entry_count": 83
          },
          "val": {
            "entry_count": 20
          }
        },
        "Libri:1867": {
          "train": {
            "entry_count": 107
          },
          "val": {
            "entry_count": 30
          }
        },
        "Libri:1926": {
          "train": {
            "entry_count": 105
          },
          "val": {
            "entry_count": 28
          }
        },
        "Libri:1963": {
          "train": {
            "entry_count": 104
          },
          "val": {
            "entry_count": 25
          }
        },
        "Libri:198": {
          "train": {
            "entry_count": 98
          },
          "val": {
            "entry_count": 28
          }
        },
        "Libri:2007": {
          "train": {
            "entry_count": 97
          },
          "val": {
            "entry_count": 26
          }
        },
        "Libri:2092": {
          "train": {
            "entry_count": 87
          },
          "val": {
            "entry_count": 19
          }
        },
        "Libri:2289": {
          "train": {
            "entry_count": 107
          },
          "val": {
            "entry_count": 23
          }
        },
        "Libri:2436": {
          "val": {
            "entry_count": 31
          },
          "train": {
            "entry_count": 85
          }
        },
        "Libri:2518": {
          "val": {
            "entry_count": 21
          },
          "train": {
            "entry_count": 91
          }
        },
        "Libri:2836": {
          "val": {
            "entry_count": 27
          },
          "train": {
            "entry_count": 82
          }
        },
        "Libri:289": {
          "val": {
            "entry_count": 18
          },
          "train": {
            "entry_count": 68
          }
        },
        "Libri:2893": {
          "train": {
            "entry_count": 86
          },
          "val": {
            "entry_count": 21
          }
        },
        "Libri:2952": {
          "train": {
            "entry_count": 100
          },
          "val": {
            "entry_count": 19
          }
        },
        "Libri:2989": {
          "train": {
            "entry_count": 115
          },
          "val": {
            "entry_count": 40
          }
        },
        "Libri:311": {
          "train": {
            "entry_count": 101
          },
          "val": {
            "entry_count": 21
          }
        },
        "Libri:3240": {
          "train": {
            "entry_count": 105
          },
          "val": {
            "entry_count": 22
          }
        },
        "Libri:3699": {
          "train": {
            "entry_count": 95
          },
          "val": {
            "entry_count": 22
          }
        },
        "Libri:4018": {
          "train": {
            "entry_count": 92
          },
          "val": {
            "entry_count": 18
          }
        },
        "Libri:412": {
          "train": {
            "entry_count": 77
          },
          "val": {
            "entry_count": 18
          }
        },
        "Libri:4137": {
          "train": {
            "entry_count": 82
          },
          "val": {
            "entry_count": 32
          }
        },
        "Libri:445": {
          "train": {
            "entry_count": 47
          },
          "val": {
            "entry_count": 13
          }
        },
        "Libri:4788": {
          "train": {
            "entry_count": 86
          },
          "val": {
            "entry_count": 21
          }
        },
        "Libri:4830": {
          "train": {
            "entry_count": 86
          },
          "val": {
            "entry_count": 21
          }
        },
        "Libri:4853": {
          "train": {
            "entry_count": 87
          },
          "val": {
            "entry_count": 24
          }
        },
        "Libri:5390": {
          "train": {
            "entry_count": 92
          },
          "val": {
            "entry_count": 24
          }
        },
        "Libri:5393": {
          "val": {
            "entry_count": 30
          },
          "train": {
            "entry_count": 95
          }
        },
        "Libri:5456": {
          "train": {
            "entry_count": 82
          },
          "val": {
            "entry_count": 30
          }
        },
        "Libri:5561": {
          "val": {
            "entry_count": 32
          },
          "train": {
            "entry_count": 102
          }
        },
        "Libri:5678": {
          "train": {
            "entry_count": 86
          },
          "val": {
            "entry_count": 22
          }
        },
        "Libri:6000": {
          "train": {
            "entry_count": 78
          },
          "val": {
            "entry_count": 10
          }
        },
        "Libri:625": {
          "val": {
            "entry_count": 11
          },
          "train": {
            "entry_count": 99
          }
        },
        "Libri:6437": {
          "train": {
            "entry_count": 82
          },
          "val": {
            "entry_count": 26
          }
        },
        "Libri:6925": {
          "val": {
            "entry_count": 16
          },
          "train": {
            "entry_count": 70
          }
        },
        "Libri:7067": {
          "train": {
            "entry_count": 87
          },
          "val": {
            "entry_count": 24
          }
        },
        "Libri:7113": {
          "val": {
            "entry_count": 25
          },
          "train": {
            "entry_count": 86
          }
        },
        "Libri:7517": {
          "train": {
            "entry_count": 81
          },
          "val": {
            "entry_count": 22
          }
        },
        "Libri:7780": {
          "train": {
            "entry_count": 86
          },
          "val": {
            "entry_count": 20
          }
        },
        "UCLASS:M_0030": {
          "train": {
            "entry_count": 151
          },
          "val": {
            "entry_count": 27
          }
        },
        "UCLASS:M_0061": {
          "train": {
            "entry_count": 77
          },
          "val": {
            "entry_count": 19
          }
        },
        "UCLASS:M_0078": {
          "val": {
            "entry_count": 21
          },
          "train": {
            "entry_count": 75
          }
        },
        "UCLASS:M_0107": {
          "train": {
            "entry_count": 76
          },
          "val": {
            "entry_count": 19
          }
        },
        "UCLASS:M_0121": {
          "val": {
            "entry_count": 58
          },
          "train": {
            "entry_count": 237
          }
        },
        "UCLASS:M_0553": {
          "train": {
            "entry_count": 152
          },
          "val": {
            "entry_count": 36
          }
        },
        "UCLASS:M_1022": {
          "train": {
            "entry_count": 63
          },
          "val": {
            "entry_count": 17
          }
        },
        "UCLASS:M_1023": {
          "train": {
            "entry_count": 45
          },
          "val": {
            "entry_count": 14
          }
        },
        "UCLASS:M_1064": {
          "val": {
            "entry_count": 35
          },
          "train": {
            "entry_count": 112
          }
        },
        "UCLASS:M_1099": {
          "train": {
            "entry_count": 472
          },
          "val": {
            "entry_count": 134
          }
        },
        "UCLASS:M_1100": {
          "train": {
            "entry_count": 666
          },
          "val": {
            "entry_count": 160
          }
        },
        "UCLASS:M_1101": {
          "train": {
            "entry_count": 221
          },
          "val": {
            "entry_count": 58
          }
        },
        "UCLASS:M_1103": {
          "train": {
            "entry_count": 253
          },
          "val": {
            "entry_count": 72
          }
        },
        "UCLASS:M_1104": {
          "train": {
            "entry_count": 261
          },
          "val": {
            "entry_count": 60
          }
        },
        "UCLASS:M_1105": {
          "train": {
            "entry_count": 769
          },
          "val": {
            "entry_count": 202
          }
        },
        "UCLASS:M_1106": {
          "val": {
            "entry_count": 30
          },
          "train": {
            "entry_count": 120
          }
        }
      },
      "recording_id": {
        "Libri:103:1240": {
          "train": {
            "entry_count": 46
          },
          "val": {
            "entry_count": 12
          }
        },
        "Libri:103:1241": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 9
          }
        },
        "Libri:1088:129236": {
          "train": {
            "entry_count": 24
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:1088:134315": {
          "val": {
            "entry_count": 11
          },
          "train": {
            "entry_count": 48
          }
        },
        "Libri:1088:134318": {
          "train": {
            "entry_count": 19
          },
          "val": {
            "entry_count": 3
          }
        },
        "Libri:1334:135589": {
          "train": {
            "entry_count": 83
          },
          "val": {
            "entry_count": 24
          }
        },
        "Libri:1502:122615": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:1502:122619": {
          "train": {
            "entry_count": 77
          },
          "val": {
            "entry_count": 20
          }
        },
        "Libri:1743:142912": {
          "train": {
            "entry_count": 26
          },
          "val": {
            "entry_count": 11
          }
        },
        "Libri:1743:142913": {
          "train": {
            "entry_count": 23
          },
          "val": {
            "entry_count": 8
          }
        },
        "Libri:1743:142914": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 1
          }
        },
        "Libri:1867:148436": {
          "train": {
            "entry_count": 39
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:1867:154071": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 14
          }
        },
        "Libri:1867:154075": {
          "train": {
            "entry_count": 37
          },
          "val": {
            "entry_count": 9
          }
        },
        "Libri:1926:143879": {
          "train": {
            "entry_count": 42
          },
          "val": {
            "entry_count": 5
          }
        },
        "Libri:1926:147979": {
          "train": {
            "entry_count": 41
          },
          "val": {
            "entry_count": 13
          }
        },
        "Libri:1926:147987": {
          "train": {
            "entry_count": 22
          },
          "val": {
            "entry_count": 10
          }
        },
        "Libri:1963:142393": {
          "train": {
            "entry_count": 45
          },
          "val": {
            "entry_count": 13
          }
        },
        "Libri:1963:142776": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 2
          }
        },
        "Libri:1963:147036": {
          "train": {
            "entry_count": 26
          },
          "val": {
            "entry_count": 10
          }
        },
        "Libri:198:126831": {
          "train": {
            "entry_count": 41
          },
          "val": {
            "entry_count": 13
          }
        },
        "Libri:198:129977": {
          "train": {
            "entry_count": 24
          },
          "val": {
            "entry_count": 9
          }
        },
        "Libri:198:209": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 6
          }
        },
        "Libri:2007:132570": {
          "train": {
            "entry_count": 50
          },
          "val": {
            "entry_count": 11
          }
        },
        "Libri:2007:149877": {
          "train": {
            "entry_count": 47
          },
          "val": {
            "entry_count": 15
          }
        },
        "Libri:2092:145706": {
          "train": {
            "entry_count": 68
          },
          "val": {
            "entry_count": 16
          }
        },
        "Libri:2092:145709": {
          "train": {
            "entry_count": 19
          },
          "val": {
            "entry_count": 3
          }
        },
        "Libri:2289:152253": {
          "train": {
            "entry_count": 22
          },
          "val": {
            "entry_count": 9
          }
        },
        "Libri:2289:152254": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 3
          }
        },
        "Libri:2289:152257": {
          "train": {
            "entry_count": 24
          },
          "val": {
            "entry_count": 4
          }
        },
        "Libri:2289:152258": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:2436:2476": {
          "val": {
            "entry_count": 12
          },
          "train": {
            "entry_count": 29
          }
        },
        "Libri:2436:2477": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 28
          }
        },
        "Libri:2436:2481": {
          "train": {
            "entry_count": 28
          },
          "val": {
            "entry_count": 10
          }
        },
        "Libri:2518:154825": {
          "val": {
            "entry_count": 12
          },
          "train": {
            "entry_count": 45
          }
        },
        "Libri:2518:154826": {
          "train": {
            "entry_count": 46
          },
          "val": {
            "entry_count": 9
          }
        },
        "Libri:2836:5354": {
          "val": {
            "entry_count": 17
          },
          "train": {
            "entry_count": 38
          }
        },
        "Libri:2836:5355": {
          "train": {
            "entry_count": 44
          },
          "val": {
            "entry_count": 10
          }
        },
        "Libri:289:121652": {
          "val": {
            "entry_count": 12
          },
          "train": {
            "entry_count": 27
          }
        },
        "Libri:289:121665": {
          "train": {
            "entry_count": 41
          },
          "val": {
            "entry_count": 6
          }
        },
        "Libri:2893:139310": {
          "train": {
            "entry_count": 44
          },
          "val": {
            "entry_count": 10
          }
        },
        "Libri:2893:139322": {
          "val": {
            "entry_count": 11
          },
          "train": {
            "entry_count": 42
          }
        },
        "Libri:2952:407": {
          "train": {
            "entry_count": 26
          },
          "val": {
            "entry_count": 2
          }
        },
        "Libri:2952:408": {
          "train": {
            "entry_count": 24
          },
          "val": {
            "entry_count": 6
          }
        },
        "Libri:2952:410": {
          "train": {
            "entry_count": 50
          },
          "val": {
            "entry_count": 11
          }
        },
        "Libri:2989:138028": {
          "train": {
            "entry_count": 55
          },
          "val": {
            "entry_count": 21
          }
        },
        "Libri:2989:138035": {
          "train": {
            "entry_count": 60
          },
          "val": {
            "entry_count": 19
          }
        },
        "Libri:311:124404": {
          "train": {
            "entry_count": 101
          },
          "val": {
            "entry_count": 21
          }
        },
        "Libri:3240:131231": {
          "train": {
            "entry_count": 71
          },
          "val": {
            "entry_count": 15
          }
        },
        "Libri:3240:131232": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:3699:175950": {
          "train": {
            "entry_count": 23
          },
          "val": {
            "entry_count": 3
          }
        },
        "Libri:3699:19401": {
          "train": {
            "entry_count": 23
          },
          "val": {
            "entry_count": 4
          }
        },
        "Libri:3699:19402": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 4
          }
        },
        "Libri:3699:47246": {
          "val": {
            "entry_count": 11
          },
          "train": {
            "entry_count": 22
          }
        },
        "Libri:4018:103416": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 8
          }
        },
        "Libri:4018:107312": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 4
          }
        },
        "Libri:4018:107338": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 6
          }
        },
        "Libri:412:126975": {
          "train": {
            "entry_count": 77
          },
          "val": {
            "entry_count": 18
          }
        },
        "Libri:4137:11701": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 18
          }
        },
        "Libri:4137:11702": {
          "train": {
            "entry_count": 47
          },
          "val": {
            "entry_count": 14
          }
        },
        "Libri:445:123857": {
          "train": {
            "entry_count": 26
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:445:123860": {
          "val": {
            "entry_count": 6
          },
          "train": {
            "entry_count": 21
          }
        },
        "Libri:4788:294466": {
          "train": {
            "entry_count": 25
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:4788:91208": {
          "train": {
            "entry_count": 28
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:4788:94904": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:4830:25898": {
          "train": {
            "entry_count": 45
          },
          "val": {
            "entry_count": 11
          }
        },
        "Libri:4830:25904": {
          "train": {
            "entry_count": 41
          },
          "val": {
            "entry_count": 10
          }
        },
        "Libri:4853:27670": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 10
          }
        },
        "Libri:4853:27671": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:4853:29413": {
          "train": {
            "entry_count": 26
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:5390:24512": {
          "train": {
            "entry_count": 42
          },
          "val": {
            "entry_count": 8
          }
        },
        "Libri:5390:30096": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:5390:30102": {
          "train": {
            "entry_count": 23
          },
          "val": {
            "entry_count": 9
          }
        },
        "Libri:5393:19218": {
          "val": {
            "entry_count": 16
          },
          "train": {
            "entry_count": 46
          }
        },
        "Libri:5393:19219": {
          "train": {
            "entry_count": 49
          },
          "val": {
            "entry_count": 14
          }
        },
        "Libri:5456:24741": {
          "train": {
            "entry_count": 16
          },
          "val": {
            "entry_count": 9
          }
        },
        "Libri:5456:58161": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 22
          }
        },
        "Libri:5456:62014": {
          "train": {
            "entry_count": 16
          },
          "val": {
            "entry_count": 3
          }
        },
        "Libri:5456:62043": {
          "val": {
            "entry_count": 11
          },
          "train": {
            "entry_count": 28
          }
        },
        "Libri:5561:39621": {
          "val": {
            "entry_count": 12
          },
          "train": {
            "entry_count": 34
          }
        },
        "Libri:5561:41615": {
          "train": {
            "entry_count": 37
          },
          "val": {
            "entry_count": 12
          }
        },
        "Libri:5561:41616": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 8
          }
        },
        "Libri:5678:43301": {
          "train": {
            "entry_count": 24
          },
          "val": {
            "entry_count": 4
          }
        },
        "Libri:5678:43302": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 8
          }
        },
        "Libri:5678:43303": {
          "val": {
            "entry_count": 10
          },
          "train": {
            "entry_count": 29
          }
        },
        "Libri:6000:55211": {
          "train": {
            "entry_count": 55
          },
          "val": {
            "entry_count": 7
          }
        },
        "Libri:6000:86686": {
          "val": {
            "entry_count": 3
          },
          "train": {
            "entry_count": 23
          }
        },
        "Libri:625:132112": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 50
          }
        },
        "Libri:625:132118": {
          "train": {
            "entry_count": 49
          },
          "val": {
            "entry_count": 2
          }
        },
        "Libri:6437:66172": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 10
          }
        },
        "Libri:6437:66173": {
          "train": {
            "entry_count": 47
          },
          "val": {
            "entry_count": 16
          }
        },
        "Libri:6925:80680": {
          "val": {
            "entry_count": 16
          },
          "train": {
            "entry_count": 70
          }
        },
        "Libri:7067:76047": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 15
          }
        },
        "Libri:7067:76048": {
          "train": {
            "entry_count": 52
          },
          "val": {
            "entry_count": 9
          }
        },
        "Libri:7113:86041": {
          "val": {
            "entry_count": 25
          },
          "train": {
            "entry_count": 86
          }
        },
        "Libri:7517:100429": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 6
          }
        },
        "Libri:7517:100437": {
          "train": {
            "entry_count": 25
          },
          "val": {
            "entry_count": 10
          }
        },
        "Libri:7517:100442": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 6
          }
        },
        "Libri:7780:274562": {
          "train": {
            "entry_count": 86
          },
          "val": {
            "entry_count": 20
          }
        },
        "SEP:HeStutters:0": {
          "val": {
            "entry_count": 2
          },
          "train": {
            "entry_count": 3
          }
        },
        "SEP:HeStutters:10": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 13
          }
        },
        "SEP:HeStutters:11": {
          "train": {
            "entry_count": 165
          },
          "val": {
            "entry_count": 43
          }
        },
        "SEP:HeStutters:12": {
          "train": {
            "entry_count": 184
          },
          "val": {
            "entry_count": 34
          }
        },
        "SEP:HeStutters:13": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:HeStutters:14": {
          "val": {
            "entry_count": 8
          },
          "train": {
            "entry_count": 32
          }
        },
        "SEP:HeStutters:15": {
          "val": {
            "entry_count": 31
          },
          "train": {
            "entry_count": 165
          }
        },
        "SEP:HeStutters:16": {
          "train": {
            "entry_count": 172
          },
          "val": {
            "entry_count": 42
          }
        },
        "SEP:HeStutters:17": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:HeStutters:18": {
          "train": {
            "entry_count": 167
          },
          "val": {
            "entry_count": 50
          }
        },
        "SEP:HeStutters:19": {
          "train": {
            "entry_count": 141
          },
          "val": {
            "entry_count": 42
          }
        },
        "SEP:HeStutters:1": {
          "train": {
            "entry_count": 155
          },
          "val": {
            "entry_count": 37
          }
        },
        "SEP:HeStutters:20": {
          "train": {
            "entry_count": 194
          },
          "val": {
            "entry_count": 67
          }
        },
        "SEP:HeStutters:21": {
          "train": {
            "entry_count": 173
          },
          "val": {
            "entry_count": 48
          }
        },
        "SEP:HeStutters:22": {
          "train": {
            "entry_count": 159
          },
          "val": {
            "entry_count": 48
          }
        },
        "SEP:HeStutters:23": {
          "train": {
            "entry_count": 175
          },
          "val": {
            "entry_count": 40
          }
        },
        "SEP:HeStutters:2": {
          "val": {
            "entry_count": 39
          },
          "train": {
            "entry_count": 177
          }
        },
        "SEP:HeStutters:3": {
          "val": {
            "entry_count": 5
          },
          "train": {
            "entry_count": 35
          }
        },
        "SEP:HeStutters:4": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:HeStutters:5": {
          "train": {
            "entry_count": 167
          },
          "val": {
            "entry_count": 32
          }
        },
        "SEP:HeStutters:6": {
          "train": {
            "entry_count": 246
          },
          "val": {
            "entry_count": 48
          }
        },
        "SEP:HeStutters:7": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:HeStutters:8": {
          "train": {
            "entry_count": 164
          },
          "val": {
            "entry_count": 38
          }
        },
        "SEP:HeStutters:9": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:HVSA:0": {
          "train": {
            "entry_count": 107
          },
          "val": {
            "entry_count": 30
          }
        },
        "SEP:HVSA:1": {
          "val": {
            "entry_count": 28
          },
          "train": {
            "entry_count": 160
          }
        },
        "SEP:HVSA:2": {
          "train": {
            "entry_count": 168
          },
          "val": {
            "entry_count": 32
          }
        },
        "SEP:HVSA:3": {
          "train": {
            "entry_count": 171
          },
          "val": {
            "entry_count": 40
          }
        },
        "SEP:IStutterSoWhat:0": {
          "train": {
            "entry_count": 167
          },
          "val": {
            "entry_count": 31
          }
        },
        "SEP:IStutterSoWhat:1": {
          "val": {
            "entry_count": 29
          },
          "train": {
            "entry_count": 111
          }
        },
        "SEP:IStutterSoWhat:2": {
          "train": {
            "entry_count": 158
          },
          "val": {
            "entry_count": 43
          }
        },
        "SEP:IStutterSoWhat:3": {
          "train": {
            "entry_count": 125
          },
          "val": {
            "entry_count": 34
          }
        },
        "SEP:IStutterSoWhat:4": {
          "train": {
            "entry_count": 133
          },
          "val": {
            "entry_count": 39
          }
        },
        "SEP:MyStutteringLife:0": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:MyStutteringLife:10": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 33
          }
        },
        "SEP:MyStutteringLife:11": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:MyStutteringLife:12": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:MyStutteringLife:13": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:MyStutteringLife:14": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:MyStutteringLife:15": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:MyStutteringLife:16": {
          "val": {
            "entry_count": 8
          },
          "train": {
            "entry_count": 32
          }
        },
        "SEP:MyStutteringLife:17": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:MyStutteringLife:18": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:MyStutteringLife:19": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:MyStutteringLife:1": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:MyStutteringLife:20": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:MyStutteringLife:21": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:MyStutteringLife:22": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:MyStutteringLife:23": {
          "train": {
            "entry_count": 150
          },
          "val": {
            "entry_count": 30
          }
        },
        "SEP:MyStutteringLife:24": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:MyStutteringLife:25": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:MyStutteringLife:26": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:MyStutteringLife:27": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:MyStutteringLife:28": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:MyStutteringLife:29": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:MyStutteringLife:2": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 33
          }
        },
        "SEP:MyStutteringLife:30": {
          "train": {
            "entry_count": 146
          },
          "val": {
            "entry_count": 33
          }
        },
        "SEP:MyStutteringLife:31": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:MyStutteringLife:32": {
          "train": {
            "entry_count": 134
          },
          "val": {
            "entry_count": 38
          }
        },
        "SEP:MyStutteringLife:33": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:MyStutteringLife:34": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:MyStutteringLife:35": {
          "train": {
            "entry_count": 180
          },
          "val": {
            "entry_count": 34
          }
        },
        "SEP:MyStutteringLife:36": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:MyStutteringLife:37": {
          "val": {
            "entry_count": 10
          },
          "train": {
            "entry_count": 30
          }
        },
        "SEP:MyStutteringLife:38": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 13
          }
        },
        "SEP:MyStutteringLife:39": {
          "val": {
            "entry_count": 6
          },
          "train": {
            "entry_count": 34
          }
        },
        "SEP:MyStutteringLife:3": {
          "train": {
            "entry_count": 28
          },
          "val": {
            "entry_count": 12
          }
        },
        "SEP:MyStutteringLife:4": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:MyStutteringLife:5": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:MyStutteringLife:6": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:MyStutteringLife:7": {
          "train": {
            "entry_count": 154
          },
          "val": {
            "entry_count": 40
          }
        },
        "SEP:MyStutteringLife:8": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:MyStutteringLife:9": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StrongVoices:0": {
          "train": {
            "entry_count": 37
          },
          "val": {
            "entry_count": 3
          }
        },
        "SEP:StrongVoices:10": {
          "train": {
            "entry_count": 177
          },
          "val": {
            "entry_count": 43
          }
        },
        "SEP:StrongVoices:11": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StrongVoices:12": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StrongVoices:13": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StrongVoices:14": {
          "val": {
            "entry_count": 6
          },
          "train": {
            "entry_count": 34
          }
        },
        "SEP:StrongVoices:15": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StrongVoices:16": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StrongVoices:17": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StrongVoices:18": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StrongVoices:19": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 33
          }
        },
        "SEP:StrongVoices:1": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StrongVoices:20": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StrongVoices:21": {
          "train": {
            "entry_count": 163
          },
          "val": {
            "entry_count": 35
          }
        },
        "SEP:StrongVoices:22": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StrongVoices:23": {
          "train": {
            "entry_count": 204
          },
          "val": {
            "entry_count": 68
          }
        },
        "SEP:StrongVoices:24": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StrongVoices:26": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StrongVoices:27": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StrongVoices:28": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StrongVoices:29": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StrongVoices:2": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StrongVoices:30": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StrongVoices:31": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StrongVoices:32": {
          "train": {
            "entry_count": 151
          },
          "val": {
            "entry_count": 52
          }
        },
        "SEP:StrongVoices:33": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StrongVoices:34": {
          "val": {
            "entry_count": 6
          },
          "train": {
            "entry_count": 34
          }
        },
        "SEP:StrongVoices:3": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:StrongVoices:4": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StrongVoices:5": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StrongVoices:6": {
          "train": {
            "entry_count": 173
          },
          "val": {
            "entry_count": 42
          }
        },
        "SEP:StrongVoices:7": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StrongVoices:8": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:StrongVoices:9": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 33
          }
        },
        "SEP:StutteringIsCool:0": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:10": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutteringIsCool:11": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutteringIsCool:12": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 13
          }
        },
        "SEP:StutteringIsCool:13": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:StutteringIsCool:14": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StutteringIsCool:15": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:16": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:17": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutteringIsCool:18": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutteringIsCool:19": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutteringIsCool:1": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutteringIsCool:20": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StutteringIsCool:21": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutteringIsCool:22": {
          "train": {
            "entry_count": 24
          },
          "val": {
            "entry_count": 16
          }
        },
        "SEP:StutteringIsCool:23": {
          "train": {
            "entry_count": 28
          },
          "val": {
            "entry_count": 12
          }
        },
        "SEP:StutteringIsCool:24": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:25": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:StutteringIsCool:26": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:27": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutteringIsCool:28": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 13
          }
        },
        "SEP:StutteringIsCool:29": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutteringIsCool:2": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutteringIsCool:30": {
          "train": {
            "entry_count": 37
          },
          "val": {
            "entry_count": 3
          }
        },
        "SEP:StutteringIsCool:31": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StutteringIsCool:32": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutteringIsCool:33": {
          "val": {
            "entry_count": 8
          },
          "train": {
            "entry_count": 32
          }
        },
        "SEP:StutteringIsCool:34": {
          "train": {
            "entry_count": 156
          },
          "val": {
            "entry_count": 41
          }
        },
        "SEP:StutteringIsCool:35": {
          "val": {
            "entry_count": 8
          },
          "train": {
            "entry_count": 32
          }
        },
        "SEP:StutteringIsCool:36": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutteringIsCool:37": {
          "val": {
            "entry_count": 10
          },
          "train": {
            "entry_count": 30
          }
        },
        "SEP:StutteringIsCool:38": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 13
          }
        },
        "SEP:StutteringIsCool:39": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:StutteringIsCool:3": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutteringIsCool:40": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutteringIsCool:41": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutteringIsCool:42": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:43": {
          "train": {
            "entry_count": 37
          },
          "val": {
            "entry_count": 3
          }
        },
        "SEP:StutteringIsCool:44": {
          "val": {
            "entry_count": 10
          },
          "train": {
            "entry_count": 30
          }
        },
        "SEP:StutteringIsCool:45": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutteringIsCool:46": {
          "train": {
            "entry_count": 156
          },
          "val": {
            "entry_count": 39
          }
        },
        "SEP:StutteringIsCool:47": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:48": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:49": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:4": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StutteringIsCool:50": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutteringIsCool:51": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:52": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutteringIsCool:53": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutteringIsCool:54": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:StutteringIsCool:55": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutteringIsCool:56": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutteringIsCool:57": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutteringIsCool:58": {
          "val": {
            "entry_count": 12
          },
          "train": {
            "entry_count": 28
          }
        },
        "SEP:StutteringIsCool:59": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutteringIsCool:5": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 13
          }
        },
        "SEP:StutteringIsCool:60": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:StutteringIsCool:61": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutteringIsCool:62": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 13
          }
        },
        "SEP:StutteringIsCool:63": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutteringIsCool:64": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StutteringIsCool:65": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutteringIsCool:66": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutteringIsCool:67": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutteringIsCool:68": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:StutteringIsCool:69": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:6": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:70": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutteringIsCool:71": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutteringIsCool:72": {
          "val": {
            "entry_count": 12
          },
          "train": {
            "entry_count": 28
          }
        },
        "SEP:StutteringIsCool:73": {
          "val": {
            "entry_count": 8
          },
          "train": {
            "entry_count": 32
          }
        },
        "SEP:StutteringIsCool:74": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutteringIsCool:75": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:StutteringIsCool:76": {
          "val": {
            "entry_count": 8
          },
          "train": {
            "entry_count": 32
          }
        },
        "SEP:StutteringIsCool:77": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutteringIsCool:78": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutteringIsCool:79": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutteringIsCool:7": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutteringIsCool:80": {
          "train": {
            "entry_count": 162
          },
          "val": {
            "entry_count": 47
          }
        },
        "SEP:StutteringIsCool:81": {
          "train": {
            "entry_count": 28
          },
          "val": {
            "entry_count": 12
          }
        },
        "SEP:StutteringIsCool:82": {
          "val": {
            "entry_count": 32
          },
          "train": {
            "entry_count": 140
          }
        },
        "SEP:StutteringIsCool:83": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StutteringIsCool:84": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:StutteringIsCool:8": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:StutteringIsCool:9": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutterTalk:0": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutterTalk:10": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutterTalk:11": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutterTalk:12": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:StutterTalk:13": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StutterTalk:14": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutterTalk:15": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 13
          }
        },
        "SEP:StutterTalk:16": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutterTalk:17": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:StutterTalk:18": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutterTalk:19": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutterTalk:1": {
          "val": {
            "entry_count": 10
          },
          "train": {
            "entry_count": 30
          }
        },
        "SEP:StutterTalk:20": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:StutterTalk:21": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StutterTalk:22": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutterTalk:23": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutterTalk:24": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutterTalk:25": {
          "val": {
            "entry_count": 38
          },
          "train": {
            "entry_count": 148
          }
        },
        "SEP:StutterTalk:26": {
          "train": {
            "entry_count": 160
          },
          "val": {
            "entry_count": 38
          }
        },
        "SEP:StutterTalk:27": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 33
          }
        },
        "SEP:StutterTalk:28": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutterTalk:29": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:StutterTalk:2": {
          "val": {
            "entry_count": 8
          },
          "train": {
            "entry_count": 32
          }
        },
        "SEP:StutterTalk:30": {
          "train": {
            "entry_count": 26
          },
          "val": {
            "entry_count": 14
          }
        },
        "SEP:StutterTalk:31": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutterTalk:32": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 33
          }
        },
        "SEP:StutterTalk:33": {
          "train": {
            "entry_count": 156
          },
          "val": {
            "entry_count": 48
          }
        },
        "SEP:StutterTalk:34": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:StutterTalk:35": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 33
          }
        },
        "SEP:StutterTalk:36": {
          "val": {
            "entry_count": 10
          },
          "train": {
            "entry_count": 30
          }
        },
        "SEP:StutterTalk:37": {
          "val": {
            "entry_count": 33
          },
          "train": {
            "entry_count": 159
          }
        },
        "SEP:StutterTalk:38": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutterTalk:39": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutterTalk:3": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:StutterTalk:40": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutterTalk:41": {
          "train": {
            "entry_count": 26
          },
          "val": {
            "entry_count": 14
          }
        },
        "SEP:StutterTalk:42": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:StutterTalk:43": {
          "train": {
            "entry_count": 174
          },
          "val": {
            "entry_count": 48
          }
        },
        "SEP:StutterTalk:44": {
          "train": {
            "entry_count": 37
          },
          "val": {
            "entry_count": 3
          }
        },
        "SEP:StutterTalk:45": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutterTalk:46": {
          "train": {
            "entry_count": 26
          },
          "val": {
            "entry_count": 14
          }
        },
        "SEP:StutterTalk:47": {
          "val": {
            "entry_count": 13
          },
          "train": {
            "entry_count": 27
          }
        },
        "SEP:StutterTalk:48": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutterTalk:49": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutterTalk:4": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutterTalk:50": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutterTalk:51": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StutterTalk:52": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:StutterTalk:53": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:StutterTalk:54": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutterTalk:55": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutterTalk:56": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:StutterTalk:57": {
          "val": {
            "entry_count": 8
          },
          "train": {
            "entry_count": 32
          }
        },
        "SEP:StutterTalk:58": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutterTalk:59": {
          "train": {
            "entry_count": 25
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutterTalk:5": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutterTalk:60": {
          "train": {
            "entry_count": 28
          },
          "val": {
            "entry_count": 12
          }
        },
        "SEP:StutterTalk:61": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutterTalk:62": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:StutterTalk:63": {
          "train": {
            "entry_count": 143
          },
          "val": {
            "entry_count": 32
          }
        },
        "SEP:StutterTalk:64": {
          "train": {
            "entry_count": 166
          },
          "val": {
            "entry_count": 40
          }
        },
        "SEP:StutterTalk:65": {
          "val": {
            "entry_count": 8
          },
          "train": {
            "entry_count": 32
          }
        },
        "SEP:StutterTalk:66": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutterTalk:67": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:StutterTalk:68": {
          "val": {
            "entry_count": 41
          },
          "train": {
            "entry_count": 179
          }
        },
        "SEP:StutterTalk:69": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StutterTalk:6": {
          "train": {
            "entry_count": 189
          },
          "val": {
            "entry_count": 42
          }
        },
        "SEP:StutterTalk:70": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutterTalk:71": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:StutterTalk:72": {
          "train": {
            "entry_count": 158
          },
          "val": {
            "entry_count": 43
          }
        },
        "SEP:StutterTalk:73": {
          "train": {
            "entry_count": 28
          },
          "val": {
            "entry_count": 12
          }
        },
        "SEP:StutterTalk:74": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:StutterTalk:75": {
          "val": {
            "entry_count": 6
          },
          "train": {
            "entry_count": 34
          }
        },
        "SEP:StutterTalk:76": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutterTalk:77": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutterTalk:78": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutterTalk:79": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutterTalk:7": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:StutterTalk:80": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:StutterTalk:81": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:StutterTalk:8": {
          "train": {
            "entry_count": 142
          },
          "val": {
            "entry_count": 47
          }
        },
        "SEP:StutterTalk:9": {
          "train": {
            "entry_count": 37
          },
          "val": {
            "entry_count": 3
          }
        },
        "SEP:WomenWhoStutter:0": {
          "val": {
            "entry_count": 37
          },
          "train": {
            "entry_count": 150
          }
        },
        "SEP:WomenWhoStutter:100": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:WomenWhoStutter:101": {
          "train": {
            "entry_count": 175
          },
          "val": {
            "entry_count": 40
          }
        },
        "SEP:WomenWhoStutter:102": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:WomenWhoStutter:103": {
          "val": {
            "entry_count": 34
          },
          "train": {
            "entry_count": 152
          }
        },
        "SEP:WomenWhoStutter:104": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:WomenWhoStutter:105": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:WomenWhoStutter:106": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:WomenWhoStutter:107": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:WomenWhoStutter:108": {
          "train": {
            "entry_count": 26
          },
          "val": {
            "entry_count": 14
          }
        },
        "SEP:WomenWhoStutter:109": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 33
          }
        },
        "SEP:WomenWhoStutter:10": {
          "val": {
            "entry_count": 34
          },
          "train": {
            "entry_count": 166
          }
        },
        "SEP:WomenWhoStutter:11": {
          "val": {
            "entry_count": 10
          },
          "train": {
            "entry_count": 30
          }
        },
        "SEP:WomenWhoStutter:12": {
          "train": {
            "entry_count": 28
          },
          "val": {
            "entry_count": 12
          }
        },
        "SEP:WomenWhoStutter:13": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:WomenWhoStutter:14": {
          "train": {
            "entry_count": 176
          },
          "val": {
            "entry_count": 34
          }
        },
        "SEP:WomenWhoStutter:15": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:WomenWhoStutter:16": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:WomenWhoStutter:17": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:WomenWhoStutter:18": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 33
          }
        },
        "SEP:WomenWhoStutter:19": {
          "train": {
            "entry_count": 171
          },
          "val": {
            "entry_count": 34
          }
        },
        "SEP:WomenWhoStutter:1": {
          "train": {
            "entry_count": 158
          },
          "val": {
            "entry_count": 36
          }
        },
        "SEP:WomenWhoStutter:20": {
          "val": {
            "entry_count": 11
          },
          "train": {
            "entry_count": 29
          }
        },
        "SEP:WomenWhoStutter:21": {
          "train": {
            "entry_count": 169
          },
          "val": {
            "entry_count": 43
          }
        },
        "SEP:WomenWhoStutter:22": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:WomenWhoStutter:23": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:WomenWhoStutter:24": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:WomenWhoStutter:25": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:WomenWhoStutter:26": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:WomenWhoStutter:27": {
          "val": {
            "entry_count": 8
          },
          "train": {
            "entry_count": 32
          }
        },
        "SEP:WomenWhoStutter:28": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:WomenWhoStutter:29": {
          "train": {
            "entry_count": 28
          },
          "val": {
            "entry_count": 12
          }
        },
        "SEP:WomenWhoStutter:2": {
          "train": {
            "entry_count": 172
          },
          "val": {
            "entry_count": 42
          }
        },
        "SEP:WomenWhoStutter:30": {
          "train": {
            "entry_count": 179
          },
          "val": {
            "entry_count": 29
          }
        },
        "SEP:WomenWhoStutter:31": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:WomenWhoStutter:32": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:WomenWhoStutter:33": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:WomenWhoStutter:34": {
          "val": {
            "entry_count": 43
          },
          "train": {
            "entry_count": 168
          }
        },
        "SEP:WomenWhoStutter:35": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:WomenWhoStutter:36": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:WomenWhoStutter:37": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:WomenWhoStutter:38": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:WomenWhoStutter:39": {
          "train": {
            "entry_count": 183
          },
          "val": {
            "entry_count": 49
          }
        },
        "SEP:WomenWhoStutter:3": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:WomenWhoStutter:40": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 13
          }
        },
        "SEP:WomenWhoStutter:41": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:WomenWhoStutter:42": {
          "train": {
            "entry_count": 225
          },
          "val": {
            "entry_count": 55
          }
        },
        "SEP:WomenWhoStutter:43": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:WomenWhoStutter:44": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:WomenWhoStutter:45": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:WomenWhoStutter:46": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:WomenWhoStutter:47": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:WomenWhoStutter:48": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:WomenWhoStutter:49": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:WomenWhoStutter:4": {
          "val": {
            "entry_count": 6
          },
          "train": {
            "entry_count": 34
          }
        },
        "SEP:WomenWhoStutter:50": {
          "train": {
            "entry_count": 408
          },
          "val": {
            "entry_count": 95
          }
        },
        "SEP:WomenWhoStutter:51": {
          "train": {
            "entry_count": 36
          },
          "val": {
            "entry_count": 4
          }
        },
        "SEP:WomenWhoStutter:52": {
          "train": {
            "entry_count": 28
          },
          "val": {
            "entry_count": 12
          }
        },
        "SEP:WomenWhoStutter:53": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:WomenWhoStutter:54": {
          "val": {
            "entry_count": 13
          },
          "train": {
            "entry_count": 27
          }
        },
        "SEP:WomenWhoStutter:55": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:WomenWhoStutter:56": {
          "train": {
            "entry_count": 152
          },
          "val": {
            "entry_count": 30
          }
        },
        "SEP:WomenWhoStutter:57": {
          "train": {
            "entry_count": 170
          },
          "val": {
            "entry_count": 36
          }
        },
        "SEP:WomenWhoStutter:58": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:WomenWhoStutter:59": {
          "train": {
            "entry_count": 27
          },
          "val": {
            "entry_count": 13
          }
        },
        "SEP:WomenWhoStutter:5": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:WomenWhoStutter:60": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:WomenWhoStutter:61": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:WomenWhoStutter:62": {
          "train": {
            "entry_count": 179
          },
          "val": {
            "entry_count": 44
          }
        },
        "SEP:WomenWhoStutter:63": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:WomenWhoStutter:64": {
          "val": {
            "entry_count": 9
          },
          "train": {
            "entry_count": 31
          }
        },
        "SEP:WomenWhoStutter:65": {
          "val": {
            "entry_count": 12
          },
          "train": {
            "entry_count": 28
          }
        },
        "SEP:WomenWhoStutter:66": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 33
          }
        },
        "SEP:WomenWhoStutter:67": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:WomenWhoStutter:68": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:WomenWhoStutter:69": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:WomenWhoStutter:6": {
          "train": {
            "entry_count": 163
          },
          "val": {
            "entry_count": 48
          }
        },
        "SEP:WomenWhoStutter:70": {
          "train": {
            "entry_count": 34
          },
          "val": {
            "entry_count": 6
          }
        },
        "SEP:WomenWhoStutter:71": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:WomenWhoStutter:72": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:WomenWhoStutter:73": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:WomenWhoStutter:74": {
          "train": {
            "entry_count": 163
          },
          "val": {
            "entry_count": 48
          }
        },
        "SEP:WomenWhoStutter:75": {
          "val": {
            "entry_count": 11
          },
          "train": {
            "entry_count": 29
          }
        },
        "SEP:WomenWhoStutter:76": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:WomenWhoStutter:77": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:WomenWhoStutter:78": {
          "train": {
            "entry_count": 29
          },
          "val": {
            "entry_count": 11
          }
        },
        "SEP:WomenWhoStutter:79": {
          "train": {
            "entry_count": 37
          },
          "val": {
            "entry_count": 3
          }
        },
        "SEP:WomenWhoStutter:7": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:WomenWhoStutter:80": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:WomenWhoStutter:81": {
          "train": {
            "entry_count": 157
          },
          "val": {
            "entry_count": 33
          }
        },
        "SEP:WomenWhoStutter:82": {
          "val": {
            "entry_count": 7
          },
          "train": {
            "entry_count": 33
          }
        },
        "SEP:WomenWhoStutter:83": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:WomenWhoStutter:84": {
          "train": {
            "entry_count": 32
          },
          "val": {
            "entry_count": 8
          }
        },
        "SEP:WomenWhoStutter:85": {
          "val": {
            "entry_count": 12
          },
          "train": {
            "entry_count": 28
          }
        },
        "SEP:WomenWhoStutter:86": {
          "train": {
            "entry_count": 133
          },
          "val": {
            "entry_count": 34
          }
        },
        "SEP:WomenWhoStutter:87": {
          "train": {
            "entry_count": 164
          },
          "val": {
            "entry_count": 42
          }
        },
        "SEP:WomenWhoStutter:88": {
          "train": {
            "entry_count": 181
          },
          "val": {
            "entry_count": 45
          }
        },
        "SEP:WomenWhoStutter:89": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:WomenWhoStutter:8": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:WomenWhoStutter:90": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:WomenWhoStutter:91": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:WomenWhoStutter:92": {
          "train": {
            "entry_count": 35
          },
          "val": {
            "entry_count": 5
          }
        },
        "SEP:WomenWhoStutter:93": {
          "train": {
            "entry_count": 31
          },
          "val": {
            "entry_count": 9
          }
        },
        "SEP:WomenWhoStutter:94": {
          "val": {
            "entry_count": 6
          },
          "train": {
            "entry_count": 34
          }
        },
        "SEP:WomenWhoStutter:95": {
          "train": {
            "entry_count": 30
          },
          "val": {
            "entry_count": 10
          }
        },
        "SEP:WomenWhoStutter:96": {
          "train": {
            "entry_count": 156
          },
          "val": {
            "entry_count": 40
          }
        },
        "SEP:WomenWhoStutter:97": {
          "train": {
            "entry_count": 162
          },
          "val": {
            "entry_count": 39
          }
        },
        "SEP:WomenWhoStutter:98": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "SEP:WomenWhoStutter:99": {
          "train": {
            "entry_count": 191
          },
          "val": {
            "entry_count": 40
          }
        },
        "SEP:WomenWhoStutter:9": {
          "train": {
            "entry_count": 33
          },
          "val": {
            "entry_count": 7
          }
        },
        "UCLASS:M_0030_16y4m_1": {
          "train": {
            "entry_count": 151
          },
          "val": {
            "entry_count": 27
          }
        },
        "UCLASS:M_0061_16y9m-1": {
          "train": {
            "entry_count": 77
          },
          "val": {
            "entry_count": 19
          }
        },
        "UCLASS:M_0078_16y5m_1": {
          "val": {
            "entry_count": 21
          },
          "train": {
            "entry_count": 75
          }
        },
        "UCLASS:M_0107_07y7m_1": {
          "train": {
            "entry_count": 76
          },
          "val": {
            "entry_count": 19
          }
        },
        "UCLASS:M_0121_11y1m_1": {
          "val": {
            "entry_count": 21
          },
          "train": {
            "entry_count": 94
          }
        },
        "UCLASS:M_0121_15y1m_1": {
          "train": {
            "entry_count": 143
          },
          "val": {
            "entry_count": 37
          }
        },
        "UCLASS:M_0553_10y0m_1": {
          "train": {
            "entry_count": 75
          },
          "val": {
            "entry_count": 18
          }
        },
        "UCLASS:M_0553_11y0m_1": {
          "val": {
            "entry_count": 18
          },
          "train": {
            "entry_count": 77
          }
        },
        "UCLASS:M_1022_11y3m_1": {
          "train": {
            "entry_count": 63
          },
          "val": {
            "entry_count": 17
          }
        },
        "UCLASS:M_1023_11y3m_1": {
          "train": {
            "entry_count": 45
          },
          "val": {
            "entry_count": 14
          }
        },
        "UCLASS:M_1064_47y0m_1": {
          "val": {
            "entry_count": 35
          },
          "train": {
            "entry_count": 112
          }
        },
        "UCLASS:M_1099_25y0m_1": {
          "train": {
            "entry_count": 472
          },
          "val": {
            "entry_count": 134
          }
        },
        "UCLASS:M_1100_28y0m_1": {
          "train": {
            "entry_count": 666
          },
          "val": {
            "entry_count": 160
          }
        },
        "UCLASS:M_1101_35y0m_1": {
          "train": {
            "entry_count": 221
          },
          "val": {
            "entry_count": 58
          }
        },
        "UCLASS:M_1103_20y0m_1": {
          "train": {
            "entry_count": 253
          },
          "val": {
            "entry_count": 72
          }
        },
        "UCLASS:M_1104_40y0m_1": {
          "train": {
            "entry_count": 261
          },
          "val": {
            "entry_count": 60
          }
        },
        "UCLASS:M_1105_21y0m_1": {
          "train": {
            "entry_count": 769
          },
          "val": {
            "entry_count": 202
          }
        },
        "UCLASS:M_1106_25y0m_1": {
          "val": {
            "entry_count": 30
          },
          "train": {
            "entry_count": 120
          }
        }
      }
    }
  },
  "ground_truth": {
    "source": "E:\\Speech_ML\\speech_scoring_model\\prepare_unified_dataset.py",
    "sha256": "80ae96bfe58e9a0ba204b5dbd938de0e45778072435ea77dc863978f1783e75d",
    "interpretation": "UCLASS counts derive from annotation fields; SEP stammer_count is rounded vote sum / 2, filler and pause are votes. UCLASS/SEP WPM estimates words in assumed 3 seconds. Libri WPM and pauses use annotation timing, fillers are fixed zero. All clarity and WER values are formula-derived proxies; WER is not transcript-alignment error. This audit validates metadata label presence/numeric finiteness, not raw-annotation agreement or clinical validity."
  },
  "preservation": {
    "algorithm": "SHA-256",
    "scope": "All non-audio files in frontend/backend/speech_scoring_model excluding dependency/cache/build directories and bytecode; all checkpoints directory files; configured checkpoint/scaler/metadata; dataset CSV/JSON/TXT annotations; existing validation manifest.",
    "changed_added_or_removed": {
      "entry_count": 0
    },
    "all_preserved": true
  },
  "raw_artifact": "../results/audit.json"
}
```

### benchmark.json

[Raw evidence](../results/benchmark.json)

```json
{
  "samples": 100,
  "first_audio_preprocessing_seconds": 0.5358417999814264,
  "trials": {
    "entry_count": 14
  },
  "selected": {
    "batch_size": 2,
    "precision": "fp32",
    "workers": 0,
    "pinned_memory": false,
    "samples": 100,
    "seconds": 3.283842300006654,
    "samples_per_second": 30.45213224758003,
    "data_wait_seconds": 0.36097969993716106,
    "transfer_forward_download_seconds": 2.920363599958364,
    "estimated_full_seconds": 245.43437350249732,
    "peak_allocated_mib": 753.5263671875,
    "peak_reserved_mib": 900.0,
    "gpu_utilization_mean_percent": 73.33333333333333,
    "gpu_utilization_peak_percent": 97.0,
    "nvidia_smi_peak_vram_mib": 987.0,
    "gpu_monitor_samples": 6,
    "max_normalized_difference": 0.0,
    "max_original_scale_difference_by_output": {
      "wpm": 0.0,
      "filler_count": 0.0,
      "stammer_count": 0.0,
      "pause_count": 0.0,
      "clarity": 0.0,
      "wer": 0.0
    },
    "consistency_pass": true,
    "count_threshold_changes": 0,
    "eligible_for_publication_run": true
  },
  "selection_rule": "Fastest stable FP32 original-pair configuration; changed padding context and mixed precision benchmarked but not used for publication.",
  "raw_artifact": "../results/benchmark.json"
}
```

### environment.json

[Raw evidence](../results/environment.json)

```json
{
  "python_executable": "C:\\Users\\omkin\\AppData\\Local\\Programs\\Python\\Python312\\python.exe",
  "python_version": "3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)]",
  "torch": "2.14.1+cu126",
  "cuda_runtime": "12.6",
  "gpu": "NVIDIA GeForce RTX 3050 Laptop GPU",
  "packages": {
    "librosa": "1.0.0",
    "numba": "0.67.0",
    "transformers": "5.22.1",
    "numpy": "2.5.3",
    "pandas": "3.1.1",
    "soundfile": "0.14.0",
    "scikit-learn": "1.9.1"
  },
  "diagnosed_bottleneck": "Sandbox denies Numba cache tempfile creation while librosa.core.notation imports; original waveform load stalls before GPU inference. Unsandboxed import succeeds.",
  "vscode_terminal_interpreter_matches_powershell": true,
  "vscode_selected_extension_interpreter": "No explicit workspace/user setting found; terminal interpreter verified, extension selection not independently exposed.",
  "raw_artifact": "../results/environment.json"
}
```

### run_provenance.json

[Raw evidence](../results/run_provenance.json)

```json
{
  "checkpoint_sha256": "85906f39fcc20d42ef271604891981543daf35492ebdce498da04d1cba8db5ad",
  "scaler_sha256": "a880e9e43481ffe80dbd712dd4c94dadbb654e45953e8e99fd225f3503c64d7c",
  "metadata_sha256": "816dffd6306908a6f8e348625efbd6039b51625e3ef233793c6ab074911bcc6e",
  "source_sha256": {
    "speech_scoring_model/model.py": "4c4c16bc5745f9b1fe3eddcabeeb90463d1f3b9366ad9e38105118bed70652a7",
    "speech_scoring_model/dataset.py": "121a953caec8c14f078680bdc6f0f8eebd21436cabe1fe2d33e93039ed3d530b",
    "speech_scoring_model/config.py": "b01f4fdbba358c2dde572e20ef0ca639220047b41d1555c78316e754a718d1f1"
  },
  "validation_ids": {
    "entry_count": 7474
  },
  "precision": "fp32",
  "batch_size": 2,
  "versions": {
    "librosa": "1.0.0",
    "numba": "0.67.0",
    "transformers": "5.22.1",
    "numpy": "2.5.3",
    "pandas": "3.1.1",
    "soundfile": "0.14.0",
    "scikit-learn": "1.9.1"
  },
  "torch": "2.14.1+cu126",
  "raw_artifact": "../results/run_provenance.json"
}
```

### enriched_prediction_sha256

```json
"f2c9b323f54858e146bd667a7cf76c5a76061a6a83508555d00d55c79e779b34"
```

### subset_counts

```json
[
  {
    "dataset": "LibriStutter",
    "full_diagnostic_samples": 973,
    "leakage_excluded_samples": 0,
    "leakage_filtered_samples": 973
  },
  {
    "dataset": "SEP-28k",
    "full_diagnostic_samples": 5539,
    "leakage_excluded_samples": 0,
    "leakage_filtered_samples": 5539
  },
  {
    "dataset": "UCLASS",
    "full_diagnostic_samples": 962,
    "leakage_excluded_samples": 48,
    "leakage_filtered_samples": 914
  },
  {
    "dataset": "Combined",
    "full_diagnostic_samples": 7474,
    "leakage_excluded_samples": 48,
    "leakage_filtered_samples": 7426
  }
]
```

### evaluation_scope

```json
"Full reconstructed validation is leakage-affected diagnostic evidence, not clean heldout evaluation. Hash-filtered supplement does not remove speaker/recording overlap or prove historical membership."
```

## Leakage-filtered supplementary analysis

| dataset | full_diagnostic_samples | leakage_excluded_samples | leakage_filtered_samples |
| --- | --- | --- | --- |
| LibriStutter | 973 | 0 | 973 |
| SEP-28k | 5539 | 0 | 5539 |
| UCLASS | 962 | 48 | 914 |
| Combined | 7474 | 48 | 7426 |

Validation rows whose complete-file SHA-256 occurs in reconstructed training were excluded after inference. Predictions and original pair/padding context were preserved. This removes known byte-identical train/validation audio only; it does not remove differently encoded duplicate waveforms, speaker/recording overlap, checkpoint selection bias, or historical split uncertainty. It is a sensitivity analysis, not a clean independent test set. Exclusion reasons are in [leakage_excluded_samples.csv](../results/leakage_excluded_samples.csv).

### Supplementary combined regression

| parameter | n | mae | mse | rmse | r2 |
| --- | --- | --- | --- | --- | --- |
| wpm | 7426 | 13.442 | 391.276 | 19.7807 | 0.629237 |
| filler_count | 7426 | 0.302335 | 0.289911 | 0.538434 | 0.699235 |
| stammer_count | 7426 | 0.41367 | 0.435524 | 0.659943 | 0.552299 |
| pause_count | 7426 | 0.391719 | 0.316704 | 0.562764 | 0.247933 |
| clarity | 7426 | 0.970747 | 2.37042 | 1.53962 | 0.376487 |
| wer | 7426 | 0.1163 | 0.0358939 | 0.189457 | 0.507763 |

### Supplementary combined proxy agreement

| parameter | n | accuracy | precision | recall | f1 | reason |
| --- | --- | --- | --- | --- | --- | --- |
| wpm | 0 | N/A | N/A | N/A | N/A | No validated classification target/threshold; scoring ranges are not ground truth |
| filler_count | 7426 | 0.870186 | 0.823004 | 0.694955 | 0.753579 |  |
| stammer_count | 7426 | 0.808241 | 0.84793 | 0.755075 | 0.798813 |  |
| pause_count | 7426 | 0.748586 | 0.648061 | 0.593677 | 0.619678 |  |
| clarity | 0 | N/A | N/A | N/A | N/A | No validated classification target/threshold; scoring ranges are not ground truth |
| wer | 0 | N/A | N/A | N/A | N/A | No validated classification target/threshold; scoring ranges are not ground truth |

### Supplementary dataset comparison

| dataset | evaluated_samples | aggregation | included_tasks | task_count | accuracy | precision | recall | f1 | evaluation_scope |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LibriStutter | 973 | unweighted across valid proxy tasks; heterogeneous meanings | stammer_count;pause_count | 2 | 0.961459 | 0.976492 | 0.894166 | 0.932208 | file_hash_leakage_filtered_supplement_not_independent_test |
| SEP-28k | 5539 | unweighted across valid proxy tasks; heterogeneous meanings | filler_count;stammer_count;pause_count | 3 | 0.767106 | 0.738328 | 0.637384 | 0.684062 | file_hash_leakage_filtered_supplement_not_independent_test |
| UCLASS | 914 | unweighted across valid proxy tasks; heterogeneous meanings | filler_count;stammer_count;pause_count | 3 | 0.887673 | 0.801932 | 0.76122 | 0.772115 | file_hash_leakage_filtered_supplement_not_independent_test |
| Combined | 7426 | unweighted across valid proxy tasks; heterogeneous meanings | filler_count;stammer_count;pause_count | 3 | 0.809004 | 0.772999 | 0.681236 | 0.724023 | file_hash_leakage_filtered_supplement_not_independent_test |
