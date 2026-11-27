# Limitations

- **Original split/checkpoint selection:** Results are on the original reconstructed 80:20 validation split (seed 42). Checkpoint selection (best epoch 10) may introduce selection bias relative to unseen data.
- **No independent test set:** Validation-set results are not independent test-set evidence.
- **Dependence/overlap risk:** Speaker IDs are unavailable for SEP-28k; recording_id was used for cluster-aware inference. Residual speaker/recording/near-duplicate leakage risk cannot be fully excluded.
- **Proxy/constructed targets:** Classification uses proxy-target nonzero agreement (actual > 0; prediction >= 0.5), not independently verified speech-event detection. WER is a proxy, not conventional ASR WER. Clarity is a proxy score.
- **Constant baselines:** Mean/median/majority baselines are simple references; they do not represent strong published clinical/ASR baselines.
- **Statistical assumptions:** Cluster sign-flip permutation assumes exchangeability of pair labels within clusters under H0; cluster bootstrap assumes clusters are approximately independent. Wilcoxon/paired t-test are supplementary and may be affected by dependence.
- **Multiple comparisons:** Holm correction controls family-wise error within predefined families; exploratory dataset-wise analyses increase multiplicity risk.
- **No clinical validation:** No clinical raters, patient outcomes, or clinical deployment validation were performed.
- **Rule-based/strong baseline:** Whisper/rule-based comparison not rerun due cost and comparability constraints; stronger external baselines were not experimentally compared.
