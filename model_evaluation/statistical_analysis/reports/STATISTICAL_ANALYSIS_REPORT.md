# Statistical Analysis Report

## Objectives
Address reviewer comments requesting more thorough quantitative analysis and statistical significance testing for the SpeechAI validation-set evaluation.

## Dataset
- Training: 29896 samples; Validation: 7474 samples; Evaluated: 7474; Excluded: 0.
- Datasets: UCLASS, LibriStutter, SEP-28k.
- Grouping: recording_id available for all 7474 samples (501 unique groups); speaker_id available for 1935 samples (58 unique groups). SEP-28k lacks speaker IDs.

## Regression Significance (Primary: cluster sign-flip permutation, median baseline, Holm-adjusted)
| Parameter | Median Baseline MAE | Proposed MAE | Reduction % | Raw p | Holm p | Significant |
| --- | --- | --- | --- | --- | --- | --- |
| Speech rate | 26.8196 | 13.4314 | 49.92% | 9.999e-05 | 5.999e-04 | Yes |
| Filler count | 0.5454 | 0.3019 | 44.64% | 9.999e-05 | 5.999e-04 | Yes |
| Stammer count | 0.8852 | 0.4134 | 53.30% | 9.999e-05 | 5.999e-04 | Yes |
| Pause count | 0.4273 | 0.3915 | 8.40% | 5.999e-04 | 5.999e-04 | Yes |
| Clarity proxy | 1.5826 | 0.9695 | 38.74% | 9.999e-05 | 5.999e-04 | Yes |
| WER proxy | 0.2118 | 0.1164 | 45.03% | 9.999e-05 | 5.999e-04 | Yes |

## Regression Confidence Intervals and Effect Sizes
| Parameter | Proposed MAE | 95% CI | Paired MAE Reduction | Reduction 95% CI | Effect Size |
| --- | --- | --- | --- | --- | --- |
| Speech rate | 13.4314 | [12.8036, 14.0366] | 13.3882 | [12.4460, 14.4063] | dz=0.622, r_rb=0.626 |
| Filler count | 0.3019 | [0.2802, 0.3231] | 0.2434 | [0.2065, 0.2811] | dz=0.280, r_rb=-0.060 |
| Stammer count | 0.4134 | [0.3927, 0.4341] | 0.4718 | [0.4299, 0.5147] | dz=0.492, r_rb=0.482 |
| Pause count | 0.3915 | [0.3667, 0.4151] | 0.0359 | [0.0161, 0.0564] | dz=0.071, r_rb=-0.012 |
| Clarity proxy | 0.9695 | [0.9002, 1.0405] | 0.6131 | [0.5541, 0.6753] | dz=0.551, r_rb=0.583 |
| WER proxy | 0.1164 | [0.1093, 0.1233] | 0.0954 | [0.0881, 0.1027] | dz=0.504, r_rb=0.598 |

## Classification Significance (Primary: cluster sign-flip accuracy permutation, Holm-adjusted)
| Parameter | Baseline Accuracy | Proposed Accuracy | Improvement (pp) | Holm p | Significant |
| --- | --- | --- | --- | --- | --- |
| Filler count | 71.45% | 87.01% | 15.56 pp | 3.000e-04 | Yes |
| Stammer count | 49.26% | 80.93% | 31.67 pp | 3.000e-04 | Yes |
| Pause count | 65.25% | 74.81% | 9.55 pp | 3.000e-04 | Yes |

## Classification Confidence Intervals
| Parameter | Accuracy (95% CI) | Precision (95% CI) | Recall (95% CI) | F1-score (95% CI) |
| --- | --- | --- | --- | --- |
| Filler count | [0.8599, 0.8806] | [0.8030, 0.8419] | [0.6637, 0.7234] | [0.7308, 0.7737] |
| Stammer count | [0.7941, 0.8249] | [0.8323, 0.8673] | [0.7326, 0.7825] | [0.7815, 0.8202] |
| Pause count | [0.7313, 0.7649] | [0.6236, 0.6756] | [0.5588, 0.6345] | [0.5924, 0.6513] |

## Dataset-Wise Summary
See `results/dataset_wise_comparison.csv` and Figure 7. Dataset-wise hypothesis tests are exploratory.

## Correlation / Residual Summary
See `results/correlation_metrics.csv`.

## Interpretation
- Parameters with Holm-significant MAE improvement (p < 0.05, positive direction): Speech rate, Filler count, Stammer count, Pause count, Clarity proxy, WER proxy.
- Parameters not Holm-significant: None.
- Statistical significance does not imply practical/clinical importance; effect sizes and CIs should be interpreted with unit/domain context.
- Results are on the original reconstructed validation set with proxy targets; not an independent test set and not clinical validation.
