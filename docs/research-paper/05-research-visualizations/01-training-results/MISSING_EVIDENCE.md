# Missing training evidence

Supported plots are the 25-epoch recorded training/validation loss and six validation-MAE curves. Their data are saved in data/epoch_metrics.csv. No training run was repeated.

| Requested graph | Why it cannot currently be generated | Required evidence |
|---|---|---|
| Training versus validation accuracy | The implemented acoustic model is a six-output regressor; history has train_loss, val_loss and maes, not accuracy | A defined, scientifically justified classification task and recorded train/validation correctness counts; otherwise retain regression errors |
| Training versus validation MAE | Only validation per-target MAEs are logged | Original per-epoch training MAEs on compatible target units, or reproducibly rerun training, which is outside this task |
| Learning curves versus number of training samples | Only an epoch trajectory exists | Independent runs at documented training-set sizes with fixed held-out protocol and uncertainty |
| Repeat-run variance/confidence bands | A single saved history exists | Independent run logs/seeds or sample-level predictions with valid grouping/bootstrap units |

Do not convert loss to accuracy, draw expected curves, generate interpolated epochs as extra experiments, or call epoch curves sample-size learning curves. Epoch 10 is selected by aggregate validation loss, not necessarily by each individual target's best error. The stored checkpoint confirms that epoch and the corresponding recorded MAEs/RMSEs, but this is artifact verification rather than independent training reproduction.
