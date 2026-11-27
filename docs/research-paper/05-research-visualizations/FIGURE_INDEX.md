# Figure index for the Springer single-column manuscript

Figures are standalone candidates; the manuscript is unchanged. Use vector PDF for LaTeX and 300-DPI PNG for Word. Each caption carries its evidence limits.

| Figure | PDF | Recommended section | Evidence category |
|---|---|---|---|
| F01 - Recorded training and validation loss | [PDF](01-training-results/01_training_validation_loss.pdf) | Results and Discussion: historical training evidence | Existing logged results, re-extracted; no retraining |
| F02 - Recorded validation MAE: Speech rate | [PDF](01-training-results/02_validation_mae_wpm.pdf) | Results and Discussion: epoch-wise regression progression | Existing logged validation results |
| F03 - Recorded validation MAE: Filler target | [PDF](01-training-results/03_validation_mae_filler_count.pdf) | Results and Discussion: epoch-wise regression progression | Existing logged validation results |
| F04 - Recorded validation MAE: Stammer target | [PDF](01-training-results/04_validation_mae_stammer_count.pdf) | Results and Discussion: epoch-wise regression progression | Existing logged validation results |
| F05 - Recorded validation MAE: Pause target | [PDF](01-training-results/05_validation_mae_pause_count.pdf) | Results and Discussion: epoch-wise regression progression | Existing logged validation results |
| F06 - Recorded validation MAE: Clarity proxy | [PDF](01-training-results/06_validation_mae_clarity.pdf) | Results and Discussion: epoch-wise regression progression | Existing logged validation results |
| F07 - Recorded validation MAE: WER proxy | [PDF](01-training-results/07_validation_mae_wer.pdf) | Results and Discussion: epoch-wise regression progression | Existing logged validation results |
| F08 - Unified metadata composition | [PDF](02-dataset-comparisons/08_dataset_source_composition.pdf) | Methodology: dataset composition | New descriptive aggregation of existing metadata; no new inference |
| F09 - UCLASS annotation coverage | [PDF](02-dataset-comparisons/09_uclass_multilabel_coverage.pdf) | Methodology: annotation distribution | New descriptive aggregation of existing annotations |
| F10 - SEP-28k annotation vote coverage | [PDF](02-dataset-comparisons/10_sep28k_vote_threshold_coverage.pdf) | Methodology: annotation uncertainty and class coverage | New descriptive aggregation of existing annotation votes |
| F11 - Metadata target distributions by source | [PDF](02-dataset-comparisons/11_metadata_target_distributions.pdf) | Methodology: target construction; Discussion: target heterogeneity | New descriptive statistics of existing proxy metadata |
| F14 - LibriStutter annotation coverage | [PDF](02-dataset-comparisons/14_libristutter_annotation_coverage.pdf) | Methodology: source-specific label coverage | New descriptive aggregation of existing synthetic-speech annotations |
| F12 - Recorded validation errors at epoch 10 | [PDF](03-model-accuracy/12_checkpoint_validation_mae_rmse.pdf) | Results and Discussion: recorded regression errors | Existing checkpoint validation metrics, newly recovered by restricted inspection; no new predictive evaluation |
| F13 - Checkpoint file storage footprint | [PDF](04-model-performance/13_checkpoint_storage_footprint.pdf) | Results and Discussion: artifact footprint / reproducibility | New filesystem measurement of an existing checkpoint |

Suggested compact main-paper selection: F01 (recorded loss), F08 (metadata composition), F12 (native-unit MAE/RMSE). F09/F10/F14 support source-label discussion; F11 supports target-heterogeneity discussion. F02-F07 are suitable supplementary epoch-wise curves. F13 is an optional artifact-storage figure; do not treat it as a speed/resource benchmark.

Missing evidence is documented in each category. A full narrative and individual captions appear in [VISUALIZATION_REPORT.md](VISUALIZATION_REPORT.md). Reproduction scripts/data and verification results are in [data/README.md](data/README.md).

Validation: 93 checks passed; 14 supported figures exported in three formats (42 files). Original source/checkpoint/data and earlier analyses remain unchanged. Four category-specific missing-evidence reports document unsupported graph requests.
