# Reviewer Response

## Reviewer Comment
"Statistical significance testing should be included to validate the reported improvements."

## Response
We thank the reviewer for this important comment. We added a dedicated statistical analysis using the existing validation predictions (no retraining, no repeated Wav2Vec2 inference) to compare the proposed model against simple training-set baselines and quantify uncertainty.

### Experiments added
- Training-only mean, median, and majority-class baselines computed from 29,896 training samples.
- Baseline vs proposed comparison on the same 7,474 validation samples for all six regression outputs and three valid proxy-target classification tasks.
- Paired statistical significance tests, bootstrap confidence intervals, effect sizes, Holm-Bonferroni correction, dataset-wise analysis, and residual/correlation analysis.

### Baselines evaluated
- Mean regression baseline (all six parameters).
- Median regression baseline (primary for MAE significance).
- Majority-class classification baseline (filler, stammer, pause proxy-target tasks).
- Rule-based Whisper comparison: not executed as a new inference run; available/comparable saved outputs were inspected and documented where applicable.

### Statistical tests performed
- Primary regression: cluster sign-flip permutation test on paired absolute-error differences vs median baseline (10,000 permutations, recording_id clusters).
- Supplementary: Wilcoxon signed-rank and paired t-test (clip-level diagnostics/sensitivity).
- Classification: cluster sign-flip permutation for accuracy difference (10,000 permutations); exact McNemar as supplementary clip-level diagnostic; paired label-swap permutation for F1 difference (2,000 permutations).

### Confidence intervals
- 95% cluster bootstrap confidence intervals with 10,000 replicates, paired resampling by recording_id, for MAE/RMSE/R?, baseline/proposed MAE, absolute/percentage MAE reduction, and classification metrics/improvements.

### Multiple comparisons
- Holm-Bonferroni correction applied within predefined families: 6 primary regression tests and 3 primary classification accuracy tests.

### Actual statistical results
- Regression Holm-significant MAE improvements vs median baseline: Speech rate (adj p=5.999e-04, reduction=49.92%), Filler count (adj p=5.999e-04, reduction=44.64%), Stammer count (adj p=5.999e-04, reduction=53.30%), Pause count (adj p=5.999e-04, reduction=8.40%), Clarity proxy (adj p=5.999e-04, reduction=38.74%), WER proxy (adj p=5.999e-04, reduction=45.03%).
- Regression not Holm-significant: None.
- Classification Holm-significant accuracy improvements vs majority baseline: Filler count (adj p=3.000e-04), Stammer count (adj p=3.000e-04), Pause count (adj p=3.000e-04).

### Limitations
Results remain limited by the original reconstructed validation split, proxy/constructed targets, partial speaker-ID availability (SEP-28k missing speaker IDs), possible recording/speaker dependence, lack of independent test set, and lack of clinical validation. Statistical significance is not interpreted as clinical or practical superiority.
