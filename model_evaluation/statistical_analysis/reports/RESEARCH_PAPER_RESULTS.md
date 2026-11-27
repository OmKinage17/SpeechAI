# Research Paper Results

## Statistical Significance and Comparative Performance Analysis

### Experimental methodology
The proposed Wav2Vec2-based multi-output regression model was evaluated on the original reconstructed validation set (n=7474) after 80:20 split (seed 42) from 37,370 samples. No retraining or Wav2Vec2 inference was repeated. Baselines were fitted using only the training partition (n=29896). The primary regression comparison used paired absolute-error differences against the median baseline, with cluster sign-flip permutation testing by recording_id (501 groups). Bootstrap 95% confidence intervals used 10000 cluster-bootstrap replicates. Holm-Bonferroni correction was applied within predefined primary families.

### Baseline predictor definitions
- **Mean baseline:** $\hat{y}_{i,p}^{mean} = \frac{1}{N_{train}}\sum_{j\in train} y_{j,p}$
- **Median baseline:** $\hat{y}_{i,p}^{median} = \operatorname{median}(\{y_{j,p} : j\in train\})$
- **Majority-class baseline:** $\hat{c}_{i,p} = \arg\max_{c\in\{0,1\}} \sum_{j\in train} \mathbb{1}[y_{j,p}>0 = c]$

### Error and improvement equations
- $AE_{i,p} = |y_{i,p} - \hat{y}_{i,p}|$
- $\Delta AE_{i,p} = AE_{i,p}^{baseline} - AE_{i,p}^{proposed}$
- $MAE\ Reduction\ (\%) = 100 \times \frac{MAE_{baseline} - MAE_{proposed}}{MAE_{baseline}}$

### Table A: Regression Statistical Significance
| Parameter | Baseline MAE | Proposed MAE | Reduction (%) | Raw p-value | Adjusted p-value | Significant |
| --- | --- | --- | --- | --- | --- | --- |
| Speech rate | 26.8196 | 13.4314 | 49.92% | 9.999e-05 | 5.999e-04 | Yes |
| Filler count | 0.5454 | 0.3019 | 44.64% | 9.999e-05 | 5.999e-04 | Yes |
| Stammer count | 0.8852 | 0.4134 | 53.30% | 9.999e-05 | 5.999e-04 | Yes |
| Pause count | 0.4273 | 0.3915 | 8.40% | 5.999e-04 | 5.999e-04 | Yes |
| Clarity proxy | 1.5826 | 0.9695 | 38.74% | 9.999e-05 | 5.999e-04 | Yes |
| WER proxy | 0.2118 | 0.1164 | 45.03% | 9.999e-05 | 5.999e-04 | Yes |

### Table B: Regression Confidence Intervals and Effect Sizes
| Parameter | Proposed MAE | 95% CI | Paired MAE Reduction | Reduction 95% CI | Effect Size |
| --- | --- | --- | --- | --- | --- |
| Speech rate | 13.4314 | [12.8036, 14.0366] | 13.3882 | [12.4460, 14.4063] | dz=0.622, r_rb=0.626 |
| Filler count | 0.3019 | [0.2802, 0.3231] | 0.2434 | [0.2065, 0.2811] | dz=0.280, r_rb=-0.060 |
| Stammer count | 0.4134 | [0.3927, 0.4341] | 0.4718 | [0.4299, 0.5147] | dz=0.492, r_rb=0.482 |
| Pause count | 0.3915 | [0.3667, 0.4151] | 0.0359 | [0.0161, 0.0564] | dz=0.071, r_rb=-0.012 |
| Clarity proxy | 0.9695 | [0.9002, 1.0405] | 0.6131 | [0.5541, 0.6753] | dz=0.551, r_rb=0.583 |
| WER proxy | 0.1164 | [0.1093, 0.1233] | 0.0954 | [0.0881, 0.1027] | dz=0.504, r_rb=0.598 |

### Table C: Classification Statistical Significance
| Parameter | Baseline Accuracy | Proposed Accuracy | Improvement (pp) | Adjusted p-value | Significant |
| --- | --- | --- | --- | --- | --- |
| Filler count | 71.45% | 87.01% | 15.56 pp | 3.000e-04 | Yes |
| Stammer count | 49.26% | 80.93% | 31.67 pp | 3.000e-04 | Yes |
| Pause count | 65.25% | 74.81% | 9.55 pp | 3.000e-04 | Yes |

### Table D: Classification Confidence Intervals
| Parameter | Accuracy (95% CI) | Precision (95% CI) | Recall (95% CI) | F1-score (95% CI) |
| --- | --- | --- | --- | --- |
| Filler count | [0.8599, 0.8806] | [0.8030, 0.8419] | [0.6637, 0.7234] | [0.7308, 0.7737] |
| Stammer count | [0.7941, 0.8249] | [0.8323, 0.8673] | [0.7326, 0.7825] | [0.7815, 0.8202] |
| Pause count | [0.7313, 0.7649] | [0.6236, 0.6756] | [0.5588, 0.6345] | [0.5924, 0.6513] |

### Figure captions
- **Figure 1.** Regression baseline comparison for mean baseline, median baseline, and proposed model across six speech parameters (MAE and RMSE panels).
- **Figure 2.** Percentage MAE reduction of the proposed model relative to the median baseline; zero reference indicates no improvement.
- **Figure 3.** Forest plot of percentage MAE reduction with 95% cluster-bootstrap confidence intervals and Holm-adjusted permutation p-values.
- **Figure 4.** Classification comparison between majority-class baseline and proposed model for proxy-target nonzero agreement tasks.
- **Figure 5.** Proposed-model classification metrics with 95% cluster-bootstrap confidence intervals.
- **Figure 6.** Proposed-model regression metrics (MAE, RMSE, R?) with 95% cluster-bootstrap confidence intervals.
- **Figure 7.** Dataset-wise baseline/proposed comparison across UCLASS, LibriStutter, and SEP-28k.
- **Figure 8.** Paired absolute-error difference distributions (median baseline minus proposed); positive values favor the proposed model.

### Evidence-based discussion
The proposed model showed Holm-significant MAE improvements over the median baseline for: Speech rate, Filler count, Stammer count, Pause count, Clarity proxy, WER proxy. Non-significant or inconclusive parameters: none. Classification accuracy improvements over the majority-class baseline were Holm-significant for: Filler count, Stammer count, Pause count.

These results indicate validation-set proxy-target predictive performance relative to simple training-set baselines. Statistical significance is reported separately from practical importance. Results are based on the original reconstructed validation set and partially constructed proxy targets; they should not be interpreted as independent test-set generalization, clinical validity, or superiority over published models not experimentally compared under identical conditions.
