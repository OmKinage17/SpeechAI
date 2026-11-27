# Baseline Comparison Report

## Baselines
- Mean baseline: training-set mean per parameter (n=29896).
- Median baseline: training-set median per parameter (primary for MAE significance).
- Majority-class baseline: training-set majority for binary proxy-target (actual > 0).

## Regression Comparison (vs Median Baseline)
| Parameter | Mean Baseline MAE | Median Baseline MAE | Proposed MAE | MAE Reduction % | RMSE Reduction % |
| --- | --- | --- | --- | --- | --- |
| Speech rate | 26.8554 | 26.8196 | 13.4314 | 49.92% | 39.62% |
| Filler count | 0.7715 | 0.5454 | 0.3019 | 44.64% | 52.06% |
| Stammer count | 0.8724 | 0.8852 | 0.4134 | 53.30% | 50.39% |
| Pause count | 0.5548 | 0.4273 | 0.3915 | 8.40% | 27.60% |
| Clarity proxy | 1.5901 | 1.5826 | 0.9695 | 38.74% | 25.59% |
| WER proxy | 0.2251 | 0.2118 | 0.1164 | 45.03% | 37.86% |

## Classification Comparison (Majority-Class Baseline)
| Parameter | Baseline Acc | Proposed Acc | Acc Imp (pp) | Baseline F1 | Proposed F1 | F1 Diff |
| --- | --- | --- | --- | --- | --- | --- |
| Filler count | 71.45% | 87.01% | 15.56 | N/A | 0.7532 | N/A |
| Stammer count | 49.26% | 80.93% | 31.67 | N/A | 0.8013 | N/A |
| Pause count | 65.25% | 74.81% | 9.55 | N/A | 0.6218 | N/A |

## Notes
- Classification uses proxy-target nonzero agreement (actual > 0; prediction >= 0.5), not independently verified speech-event detection.
- No validated classification thresholds for wpm/clarity/wer were forced.
- Negative improvements, if any, are preserved.
