# Statistical Methodology

## Objective
Assess whether the proposed SpeechAI Wav2Vec2-based multi-output regression model performs better than simple training-set baselines on the original reconstructed validation set, with uncertainty quantification and multiple-comparison control.

## Data and Split
- Source metadata: `E:/Speech_ML/dataset/metadata.csv`
- Predictions: `E:/Speech_ML/model_evaluation/results/predictions.csv`
- Validation manifest: `E:/Speech_ML/model_evaluation/results/validation_split_manifest.csv`
- Total metadata samples: rows=7474 (metadata rows=37370)
- Training samples: 29896
- Validation samples: 7474
- Evaluated samples: 7474
- Excluded samples: 0
- Split reconstruction: original algorithm/order, seed 42, 80/20; corroborative checks passed (not cryptographic proof).
- Sample alignment: predictions and validation manifest sample IDs identical; actual values match manifest and metadata index mapping on verified samples.

## Grouping / Dependence
- Recording IDs valid: 7474 / 7474; unique recording groups: 501
- Speaker IDs valid: 1935 / 7474; unique speaker groups: 58
- Speaker coverage by dataset: {"LibriStutter": {"n": 973, "speaker_valid": 973, "speaker_unique": 42, "recording_valid": 973, "recording_unique": 99}, "SEP-28k": {"n": 5539, "speaker_valid": 0, "speaker_unique": 0, "recording_valid": 5539, "recording_unique": 384}, "UCLASS": {"n": 962, "speaker_valid": 962, "speaker_unique": 16, "recording_valid": 962, "recording_unique": 18}}
- Primary grouping for cluster-aware inference: `recording_id` (available for all validation samples). Speaker IDs are unavailable for SEP-28k; recording-level clustering is a conservative dependence control but may not capture all speaker-level dependence.

## Baselines
- Mean baseline: per-parameter mean of training targets (n=29896), applied as constant prediction to all validation samples.
- Median baseline: per-parameter median of training targets, primary baseline for MAE-based regression significance tests.
- Majority-class baseline: per-parameter training majority of binary target (actual > 0), same threshold rule as existing evaluation (predicted >= 0.5).
- No validation targets used for baseline fitting. No threshold optimization.

## Hypotheses (Regression, primary family)
- H0: no difference in expected absolute prediction error between median baseline and proposed model.
- H1: difference exists (two-sided, alpha=0.05).
- Improvement concluded only when observed error difference favors proposed model and Holm-adjusted p < 0.05.

## Tests
- Primary regression: cluster sign-flip permutation test on mean paired absolute-error difference, 10000 permutations, seed 42, clustered by recording_id.
- Supplementary regression: Wilcoxon signed-rank (clip-level, independence assumption may be violated by clustering), paired t-test (sensitivity only).
- Primary classification accuracy: cluster sign-flip permutation on per-sample correctness difference, 10000 permutations.
- Supplementary classification: exact McNemar test (clip-level independence assumption; reported as diagnostic), cluster paired label-swap permutation for F1 difference (2000 permutations due F1 recomputation cost).
- Bootstrap CIs: 10000 cluster bootstrap replicates by recording_id, paired resampling, percentile 95% CI.

## Multiple Comparisons
- Holm-Bonferroni correction within predefined families: 6 primary regression comparisons; 3 primary classification accuracy comparisons.
- Dataset-wise and supplementary tests reported as exploratory/diagnostic.

## Limitations
See LIMITATIONS.md.
