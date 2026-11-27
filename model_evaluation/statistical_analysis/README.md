# SpeechAI Statistical Analysis

## Purpose
CPU-only statistical significance testing and baseline comparison for the existing SpeechAI validation predictions. No retraining, no Wav2Vec2 inference, no dataset download.

## Run
From `E:\Speech_ML`:

```powershell
C:\Users\omkin\AppData\Local\Programs\Python\Python312\python.exe -m model_evaluation.statistical_analysis.run_statistical_analysis
```

Or:

```powershell
C:\Users\omkin\AppData\Local\Programs\Python\Python312\python.exe E:\Speech_ML\model_evaluation\statistical_analysis\run_statistical_analysis.py --config E:\Speech_ML\model_evaluation\statistical_analysis\config.json
```

## Inputs (read-only)
- `dataset/metadata.csv`
- `checkpoints/scaler.json`
- `model_evaluation/results/predictions.csv`
- `model_evaluation/results/validation_split_manifest.csv`
- existing evaluation metrics/provenance files

## Outputs
- `results/*.csv`, `results/*.json`
- `figures/*.png`, `figures/*.pdf`
- `reports/*.md`

## Notes
- Primary regression test: cluster sign-flip permutation vs median baseline (Holm-adjusted).
- Primary classification test: cluster sign-flip permutation on accuracy difference (Holm-adjusted).
- Bootstrap CIs: 10,000 cluster bootstrap replicates.
- Results are validation-set proxy-target evidence, not independent test-set or clinical validation.
