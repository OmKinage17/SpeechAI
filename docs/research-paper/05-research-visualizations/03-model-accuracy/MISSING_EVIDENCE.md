# Missing classification-accuracy evidence

A six-panel figure of recorded epoch-10 validation MAE and RMSE is supported. Values were recovered from the checkpoint using restricted weights-only loading; MAEs and selected epoch agree with training_history.json. These are regression errors against heterogeneous proxy metadata, not independent clinical/ASR ground truth.

| Requested graph | Why unsupported | Required evidence |
|---|---|---|
| Implemented-model accuracy ranking | No shared held-out predictions and compatible classification target; principal acoustic model is a regressor | Matched tasks, datasets, splits and predictions for every actual comparator |
| Precision/recall/F1 | No observed predicted/reference event or class pairs under a defined protocol | Independent annotated events/classes, frozen decision rules and per-class confusion counts |
| Confusion matrix | No valid classification prediction table exists | Paired true/predicted labels, label order, missing-data rules and verified evaluation partition |
| Per-class accuracy | Regression parameter fields are not classification classes | A valid class ontology and held-out class-specific predictions |
| Test-set regression error and uncertainty | No saved test predictions or partition IDs | Direct labels, fixed speaker/session-disjoint test IDs, predictions and grouped uncertainty calculation |

Do not binarize regression targets after seeing results to manufacture classifier metrics, label proxy wer as measured recognition WER, treat metadata label prevalence as predictive accuracy, or turn isolated assertion passes into 100% model accuracy. Reviewed-paper percentages and synthetic scoring fixtures are excluded from empirical performance plots.
