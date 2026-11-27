# SpeechAI research visualization report

Prepared: 12 November 2026. All new outputs are confined to this directory. The manuscript and previous analyses are unchanged.

## Evidence audit and boundaries

The audit read 63 prior Markdown documents: 20 Stage 1 files (19 core chapters plus index), 36 Stage 2 files including all 23 individual analyses, and seven Stage 3 reports. The comparison matrix, verification records and controlled references were reused as context. Literature metrics were not copied into experiment data or plotted as SpeechAI results. Source inputs include the training/model/dataset/evaluation scripts, backend scorer and video timing/scoring implementation, actual metadata/annotation CSVs, JSON logs/scaler and the existing binary checkpoint. Input hashes and symbols are saved in data/prior_analysis_inputs.json and data/implementation_inputs.json.

The actual local learned scorer is facebook/wav2vec2-base with project attentive pooling and six-output regression. Whisper base is the implemented ASR component, but no saved independent ASR error benchmark was found. MediaPipe provides visual geometry; fixed/default emotion and unpopulated grammar/vocabulary are not evaluated models. No in-house pretrained backbone, validated diagnostic classifier or new training experiment is claimed.

## Existing logs, recovered checkpoint values and newly derived measurements

| Evidence | Verified observation | Meaning and limit |
|---|---|---|
| Existing history | 25 epochs; minimum validation loss 0.25959766175660554 at epoch 10 | Recorded weighted SmoothL1 loss, not accuracy or independently reproduced training |
| Restricted checkpoint inspection | Stored epoch, loss and all six MAEs agree with the selected history entry; RMSE values recovered | Confirms artifact metadata agreement; does not validate original split/data/clinical targets |
| Stored configuration | Epochs=25, batch_size=2, Huber/SmoothL1, backbone facebook/wav2vec2-base, max span=15 s | Historical config object; distinguish batch size 2 from code's default 8. No model execution was performed |
| Current metadata | 37,370 rows: 4,712 UCLASS, 4,736 LibriStutter, 27,922 SEP-28k | Newly counted existing rows, not unique speakers or full-corpus sizes |
| Original annotations | UCLASS 4,712 rows; SEP-28k 28,177 raw rows; 4,736 selected LibriStutter paired files | Different observation/annotation units; multi-label coverage is not classifier accuracy |
| Checkpoint file | 379,688,882 physical bytes; approximately 362.10 MiB | Newly measured storage footprint, not runtime memory |

The checkpoint was inspected with `torch.load(weights_only=True, map_location='cpu')`, permitting only the known configuration global through an inert stand-in. No application classes were imported or arbitrary checkpoint code executed. No server/database was started, provider called, checkpoint changed or model retrained. State has 225 tensor entries and 94,898,695 logical elements including buffers; these are not claimed as trainable parameters. The plotting scripts do not use literature scores or synthetic data.

Checkpoint errors at epoch 10 are: WPM MAE/RMSE 13.431/19.763; filler 0.302/0.537; stammer 0.413/0.659; pause 0.391/0.562; clarity 0.969/1.537; proxy wer 0.116/0.189. In the inspected evaluation function, predicted standardized targets are inverse-transformed and constrained before original-unit MAE/RMSE calculation. Weighted SmoothL1 training loss uses standardized targets and a different aggregation. Error units must not be collapsed into one model accuracy percentage.

## Evaluation feasibility

NumPy, Matplotlib, PyTorch and Transformers import successfully; this was checked without downloading models. Restricted checkpoint inspection succeeds. However, no persisted historical split IDs, independently labeled unseen set or saved held-out prediction table was found. The existing evaluate.py evaluates every row in its supplied metadata; using the full current dataset would not establish independent generalization. Consequently no new predictive/latency benchmark was run and no independent model-accuracy graph was invented. New computations are descriptive metadata/annotation statistics and storage measurements; model errors remain historical validation evidence. A valid next evaluation protocol is specified in data/EVALUATION_PROTOCOL.md.

## Visual specifications

All 14 figures are 84 mm wide for single-column insertion, with white backgrounds, consistent DejaVu Serif typography, blue/orange/green accessible colors, labeled units and flat two-dimensional layouts. PNG is exported at 300 DPI. PDF/SVG preserve vector paths/text where practical. No smoothing, fabricated epochs, 3D/decorative effects, hypothetical bands or shared-axis mixing of target units is used. Each figure has a sibling CAPTION.md for direct manuscript integration. Final style must still be checked against the chosen journal's requirements.

## Figure-by-figure documentation


### F01 - Recorded training and validation loss

- **Files:** [01_training_validation_loss.png](01-training-results/01_training_validation_loss.png), [01_training_validation_loss.pdf](01-training-results/01_training_validation_loss.pdf), [01_training_validation_loss.svg](01-training-results/01_training_validation_loss.svg)
- **Purpose / recommended section:** Results and Discussion: historical training evidence
- **Exact original sources:** `checkpoints/training_history.json`; `checkpoints/best_model.pt`
- **Exact extracted plotting data:** `data/epoch_metrics.csv`
- **Metric definition / protocol:** 25 recorded integer epochs; weighted SmoothL1 loss on standardized targets; aggregate minimum validation epoch selected from recorded history.
- **Evidence status:** Existing logged results, re-extracted; no retraining
- **Caption:** Recorded training and validation loss over 25 epochs. The stored checkpoint and history agree on the minimum validation loss of 0.2596 at epoch 10.
- **Limitations:** No independent training reproduction, speaker-disjoint test, confidence interval or causal explanation of the gap. Loss is not accuracy.

### F02 - Recorded validation MAE: Speech rate

- **Files:** [02_validation_mae_wpm.png](01-training-results/02_validation_mae_wpm.png), [02_validation_mae_wpm.pdf](01-training-results/02_validation_mae_wpm.pdf), [02_validation_mae_wpm.svg](01-training-results/02_validation_mae_wpm.svg)
- **Purpose / recommended section:** Results and Discussion: epoch-wise regression progression
- **Exact original sources:** `checkpoints/training_history.json`
- **Exact extracted plotting data:** `data/epoch_metrics.csv`
- **Metric definition / protocol:** Mean absolute error against the original-unit metadata target, recorded at each of 25 epochs; highlighted epoch minimizes aggregate validation loss, not necessarily this target error.
- **Evidence status:** Existing logged validation results
- **Caption:** Epoch-wise recorded validation MAE for wpm, in words/min. The orange point marks epoch 10 selected by aggregate validation loss.
- **Limitations:** References are heterogeneous metadata proxies; no training MAE or independent test predictions exist. The wer field is not reference-conditioned ASR WER.

### F03 - Recorded validation MAE: Filler target

- **Files:** [03_validation_mae_filler_count.png](01-training-results/03_validation_mae_filler_count.png), [03_validation_mae_filler_count.pdf](01-training-results/03_validation_mae_filler_count.pdf), [03_validation_mae_filler_count.svg](01-training-results/03_validation_mae_filler_count.svg)
- **Purpose / recommended section:** Results and Discussion: epoch-wise regression progression
- **Exact original sources:** `checkpoints/training_history.json`
- **Exact extracted plotting data:** `data/epoch_metrics.csv`
- **Metric definition / protocol:** Mean absolute error against the original-unit metadata target, recorded at each of 25 epochs; highlighted epoch minimizes aggregate validation loss, not necessarily this target error.
- **Evidence status:** Existing logged validation results
- **Caption:** Epoch-wise recorded validation MAE for filler_count, in count-like units. The orange point marks epoch 10 selected by aggregate validation loss.
- **Limitations:** References are heterogeneous metadata proxies; no training MAE or independent test predictions exist. The wer field is not reference-conditioned ASR WER.

### F04 - Recorded validation MAE: Stammer target

- **Files:** [04_validation_mae_stammer_count.png](01-training-results/04_validation_mae_stammer_count.png), [04_validation_mae_stammer_count.pdf](01-training-results/04_validation_mae_stammer_count.pdf), [04_validation_mae_stammer_count.svg](01-training-results/04_validation_mae_stammer_count.svg)
- **Purpose / recommended section:** Results and Discussion: epoch-wise regression progression
- **Exact original sources:** `checkpoints/training_history.json`
- **Exact extracted plotting data:** `data/epoch_metrics.csv`
- **Metric definition / protocol:** Mean absolute error against the original-unit metadata target, recorded at each of 25 epochs; highlighted epoch minimizes aggregate validation loss, not necessarily this target error.
- **Evidence status:** Existing logged validation results
- **Caption:** Epoch-wise recorded validation MAE for stammer_count, in count-like units. The orange point marks epoch 10 selected by aggregate validation loss.
- **Limitations:** References are heterogeneous metadata proxies; no training MAE or independent test predictions exist. The wer field is not reference-conditioned ASR WER.

### F05 - Recorded validation MAE: Pause target

- **Files:** [05_validation_mae_pause_count.png](01-training-results/05_validation_mae_pause_count.png), [05_validation_mae_pause_count.pdf](01-training-results/05_validation_mae_pause_count.pdf), [05_validation_mae_pause_count.svg](01-training-results/05_validation_mae_pause_count.svg)
- **Purpose / recommended section:** Results and Discussion: epoch-wise regression progression
- **Exact original sources:** `checkpoints/training_history.json`
- **Exact extracted plotting data:** `data/epoch_metrics.csv`
- **Metric definition / protocol:** Mean absolute error against the original-unit metadata target, recorded at each of 25 epochs; highlighted epoch minimizes aggregate validation loss, not necessarily this target error.
- **Evidence status:** Existing logged validation results
- **Caption:** Epoch-wise recorded validation MAE for pause_count, in count-like units. The orange point marks epoch 10 selected by aggregate validation loss.
- **Limitations:** References are heterogeneous metadata proxies; no training MAE or independent test predictions exist. The wer field is not reference-conditioned ASR WER.

### F06 - Recorded validation MAE: Clarity proxy

- **Files:** [06_validation_mae_clarity.png](01-training-results/06_validation_mae_clarity.png), [06_validation_mae_clarity.pdf](01-training-results/06_validation_mae_clarity.pdf), [06_validation_mae_clarity.svg](01-training-results/06_validation_mae_clarity.svg)
- **Purpose / recommended section:** Results and Discussion: epoch-wise regression progression
- **Exact original sources:** `checkpoints/training_history.json`
- **Exact extracted plotting data:** `data/epoch_metrics.csv`
- **Metric definition / protocol:** Mean absolute error against the original-unit metadata target, recorded at each of 25 epochs; highlighted epoch minimizes aggregate validation loss, not necessarily this target error.
- **Evidence status:** Existing logged validation results
- **Caption:** Epoch-wise recorded validation MAE for clarity, in score units (0-10). The orange point marks epoch 10 selected by aggregate validation loss.
- **Limitations:** References are heterogeneous metadata proxies; no training MAE or independent test predictions exist. The wer field is not reference-conditioned ASR WER.

### F07 - Recorded validation MAE: WER proxy

- **Files:** [07_validation_mae_wer.png](01-training-results/07_validation_mae_wer.png), [07_validation_mae_wer.pdf](01-training-results/07_validation_mae_wer.pdf), [07_validation_mae_wer.svg](01-training-results/07_validation_mae_wer.svg)
- **Purpose / recommended section:** Results and Discussion: epoch-wise regression progression
- **Exact original sources:** `checkpoints/training_history.json`
- **Exact extracted plotting data:** `data/epoch_metrics.csv`
- **Metric definition / protocol:** Mean absolute error against the original-unit metadata target, recorded at each of 25 epochs; highlighted epoch minimizes aggregate validation loss, not necessarily this target error.
- **Evidence status:** Existing logged validation results
- **Caption:** Epoch-wise recorded validation MAE for wer, in fraction units. The orange point marks epoch 10 selected by aggregate validation loss.
- **Limitations:** References are heterogeneous metadata proxies; no training MAE or independent test predictions exist. The wer field is not reference-conditioned ASR WER.

### F08 - Unified metadata composition

- **Files:** [08_dataset_source_composition.png](02-dataset-comparisons/08_dataset_source_composition.png), [08_dataset_source_composition.pdf](02-dataset-comparisons/08_dataset_source_composition.pdf), [08_dataset_source_composition.svg](02-dataset-comparisons/08_dataset_source_composition.svg)
- **Purpose / recommended section:** Methodology: dataset composition
- **Exact original sources:** `dataset/metadata.csv`
- **Exact extracted plotting data:** `data/dataset_source_counts.csv`
- **Metric definition / protocol:** Count current CSV rows by source_dataset; total 37,370. A row is not necessarily a unique speaker, session or independently verified clinical sample.
- **Evidence status:** New descriptive aggregation of existing metadata; no new inference
- **Caption:** The unified metadata contains 4,712 UCLASS-labeled, 4,736 LibriStutter-labeled and 27,922 SEP-28k-labeled rows (37,370 total).
- **Limitations:** These are retained project metadata rows, not full original-corpus sizes, unique participants, class counts or evaluation split sizes.

### F09 - UCLASS annotation coverage

- **Files:** [09_uclass_multilabel_coverage.png](02-dataset-comparisons/09_uclass_multilabel_coverage.png), [09_uclass_multilabel_coverage.pdf](02-dataset-comparisons/09_uclass_multilabel_coverage.pdf), [09_uclass_multilabel_coverage.svg](02-dataset-comparisons/09_uclass_multilabel_coverage.svg)
- **Purpose / recommended section:** Methodology: annotation distribution
- **Exact original sources:** `dataset/archive (8)/clips/labels.csv`
- **Exact extracted plotting data:** `data/uclass_annotation_values.csv; data/annotation_prevalence.csv`
- **Metric definition / protocol:** For each binary annotation, count rows with value 1 divided by 4,712 rows. Labels may co-occur; these are not mutually exclusive model classes. Numbers on bars are positive-row counts.
- **Evidence status:** New descriptive aggregation of existing annotations
- **Caption:** Coverage of five binary UCLASS annotation labels across 4,712 source rows. Labels can co-occur, so percentages need not sum to 100%.
- **Limitations:** Positive-row counts are not event totals or classifier performance. Annotation validity and unique-speaker independence are not established.

### F10 - SEP-28k annotation vote coverage

- **Files:** [10_sep28k_vote_threshold_coverage.png](02-dataset-comparisons/10_sep28k_vote_threshold_coverage.png), [10_sep28k_vote_threshold_coverage.pdf](02-dataset-comparisons/10_sep28k_vote_threshold_coverage.pdf), [10_sep28k_vote_threshold_coverage.svg](02-dataset-comparisons/10_sep28k_vote_threshold_coverage.svg)
- **Purpose / recommended section:** Methodology: annotation uncertainty and class coverage
- **Exact original sources:** `dataset/archive (10)/SEP-28k_labels.csv`
- **Exact extracted plotting data:** `data/sep28k_annotation_values.csv; data/annotation_prevalence.csv`
- **Metric definition / protocol:** For each label compute rows with >=1 and >=2 positive votes divided by all 28,177 raw annotation rows. No model predictions, train/test filtering or clinical threshold is implied.
- **Evidence status:** New descriptive aggregation of existing annotation votes
- **Caption:** Five SEP-28k label coverages at one-or-more and two-or-more positive votes, using all 28,177 raw annotation rows. Multi-label coverages and different vote thresholds are shown separately.
- **Limitations:** The denominator is raw labels, not the 27,922 retained SEP metadata rows. Vote support is not event count, mutually exclusive class prevalence or model accuracy.

### F11 - Metadata target distributions by source

- **Files:** [11_metadata_target_distributions.png](02-dataset-comparisons/11_metadata_target_distributions.png), [11_metadata_target_distributions.pdf](02-dataset-comparisons/11_metadata_target_distributions.pdf), [11_metadata_target_distributions.svg](02-dataset-comparisons/11_metadata_target_distributions.svg)
- **Purpose / recommended section:** Methodology: target construction; Discussion: target heterogeneity
- **Exact original sources:** `dataset/metadata.csv`
- **Exact extracted plotting data:** `data/metadata_plot_values.csv; data/metadata_boxplot_statistics.csv`
- **Metric definition / protocol:** Separate native-unit panels; linear-interpolation quartiles, median line and full minimum-maximum whiskers from all rows. No outliers removed or synthetic samples added.
- **Evidence status:** New descriptive statistics of existing proxy metadata
- **Caption:** Source-specific distributions of six metadata targets. Boxes show the interquartile range and median; whiskers span the complete observed range. Axes use native units and vary by target.
- **Limitations:** Metadata constructs differ by corpus and are not comparable clinical measurements. wer is a constructed proxy; LibriStutter filler zero is a builder convention, not evidence that speech contains no fillers.

### F12 - Recorded validation errors at epoch 10

- **Files:** [12_checkpoint_validation_mae_rmse.png](03-model-accuracy/12_checkpoint_validation_mae_rmse.png), [12_checkpoint_validation_mae_rmse.pdf](03-model-accuracy/12_checkpoint_validation_mae_rmse.pdf), [12_checkpoint_validation_mae_rmse.svg](03-model-accuracy/12_checkpoint_validation_mae_rmse.svg)
- **Purpose / recommended section:** Results and Discussion: recorded regression errors
- **Exact original sources:** `checkpoints/best_model.pt`; `checkpoints/training_history.json`
- **Exact extracted plotting data:** `data/best_epoch_validation_errors.csv; data/checkpoint_inspection.json`
- **Metric definition / protocol:** MAE and RMSE stored in the epoch-10 checkpoint; history confirms corresponding MAEs and minimum aggregate validation loss. Each target has a separate native-unit axis.
- **Evidence status:** Existing checkpoint validation metrics, newly recovered by restricted inspection; no new predictive evaluation
- **Caption:** Stored validation MAE and RMSE for six regression targets at epoch 10. MAEs match the training-history entry. Separate panels preserve target-specific units; these are proxy-target validation errors, not classifier accuracy.
- **Limitations:** No saved predictions, split IDs, sample-level errors or intervals. Exact historical partition membership and speaker independence remain unverified. Not an independent test or model ranking.

### F13 - Checkpoint file storage footprint

- **Files:** [13_checkpoint_storage_footprint.png](04-model-performance/13_checkpoint_storage_footprint.png), [13_checkpoint_storage_footprint.pdf](04-model-performance/13_checkpoint_storage_footprint.pdf), [13_checkpoint_storage_footprint.svg](04-model-performance/13_checkpoint_storage_footprint.svg)
- **Purpose / recommended section:** Results and Discussion: artifact footprint / reproducibility
- **Exact original sources:** `checkpoints/best_model.pt`
- **Exact extracted plotting data:** `data/checkpoint_storage.csv; data/checkpoint_inspection.json`
- **Metric definition / protocol:** Physical checkpoint file length from filesystem stat, converted using 2^20 bytes/MiB. No timing, RAM/VRAM measurement, parameter-only size or cross-model comparison.
- **Evidence status:** New filesystem measurement of an existing checkpoint
- **Caption:** The stored best_model.pt checkpoint occupies 379,688,882 bytes (approximately 362.10 MiB). The package contains model state plus configuration and validation metadata; file storage does not represent inference memory.
- **Limitations:** No measured latency, RTF, throughput, resource profile or verified exported/deployed model size. Logical state tensors include buffers and are not a trainable-parameter count.

### F14 - LibriStutter annotation coverage

- **Files:** [14_libristutter_annotation_coverage.png](02-dataset-comparisons/14_libristutter_annotation_coverage.png), [14_libristutter_annotation_coverage.pdf](02-dataset-comparisons/14_libristutter_annotation_coverage.pdf), [14_libristutter_annotation_coverage.svg](02-dataset-comparisons/14_libristutter_annotation_coverage.svg)
- **Purpose / recommended section:** Methodology: source-specific label coverage
- **Exact original sources:** `dataset/metadata.csv`; `dataset/archive (9)/LibriStutter Annotations/**/*.csv`; `dataset/archive (9)/README.md`
- **Exact extracted plotting data:** `data/libristutter_per_recording_label_counts.csv; data/libristutter_annotation_prevalence.csv; data/libristutter_annotation_inputs.json`
- **Metric definition / protocol:** Use the 4,736 LibriStutter metadata rows to identify paired annotation files. For each README label code 1-5, count recordings containing at least one matching utterance row. Denominator is retained recordings, not utterances or independent speakers.
- **Evidence status:** New descriptive aggregation of existing synthetic-speech annotations
- **Caption:** Coverage of five LibriStutter annotation types across 4,736 retained recording annotations. A recording may contain more than one type; bar labels are recording counts, not utterance totals.
- **Limitations:** Local README describes artificially introduced stutters and prior audio/annotation mismatches. Source annotation validity, clinical realism and authoritative provenance are unverified. No pooling with other corpora or classifier evaluation is implied.

## Missing evidence and interpretation rules

Every category has MISSING_EVIDENCE.md. Missing graphs include training/validation accuracy, historical split distributions, matched cross-dataset/model evaluations, classification precision/recall/F1 and confusion matrices, latency/RTF/throughput, inference resource traces, and measured reference-conditioned WER/CER. Sample-count learning curves and repeat-run uncertainty also lack data.

Do not compare six regression target errors as if the units were identical. Do not describe multi-label annotation rates as mutually exclusive diagnostic classes. Do not assume a code default reconstructs historical partitions. The current metadata and checkpoint histories are hashed separately; no proof is supplied that every current metadata row matches the original training revision. Apparent source differences can arise from target construction, sampling and synthetic annotations rather than intrinsic clinical differences.

## Reproduction and validation

Run, from the repository root:

```powershell
python research-paper/05-research-visualizations/data/audit_and_extract.py
python research-paper/05-research-visualizations/data/plot_figures.py
python research-paper/05-research-visualizations/data/validate_figures.py
```

The extraction script preserves an immutable initial protected-input hash snapshot and fails if those inputs change. The data directory contains exact numeric source columns/epoch records used for plotting; audio filenames, transcribed words, speaker identifiers and secrets are not copied. Source-row numbers permit local reconciliation with originals. LibriStutter annotation hashes permit selected-file verification without exposing transcriptions.

Validation checks source-to-extract equality, all plotted series/statistics, original label denominators, checkpoint/history agreement, artifact file size, PNG DPI/dimensions, vector format presence and fixed PDF width. It also verifies protected application, original input/checkpoint and earlier analysis hashes. Results are saved in data/validation_results.json. Visual layout checks and representative raster inspection supplement numerical checks; they do not validate model accuracy or clinical outcomes.

No final Springer paper was generated or edited in this task. FIGURE_INDEX.md identifies candidate insertion locations rather than silently changing the manuscript.

## Completed validation summary

All **93 checks passed**, with zero failures. The package contains **14 figures / 42 image exports**: seven training-result figures, five dataset/annotation figures, one regression-error figure and one checkpoint-storage figure. PNG DPI and fixed 84 mm PDF widths were verified. Automated title/axis-label/legend/annotation bounds are within the canvas.

The 426 protected input files and 4,736 selected LibriStutter annotation hashes remain unchanged. No new model inference, retraining, clinical experiment or final-manuscript edit occurred. Complete machine-readable checks: [data/validation_results.json](data/validation_results.json).
