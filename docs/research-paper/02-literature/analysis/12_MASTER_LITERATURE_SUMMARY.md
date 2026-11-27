> Literature synthesis only. This document is not the Springer manuscript. Citations use 1-based local PDF pages, and literature outcomes are not independently reproduced.

# Master literature summary

## Corpus and completion

The supplied collection contains **23 distinct PDFs and 170 local pages**. All papers have individual analyses and rows in the master literature matrix. All 23 DOI candidates were matched to saved Crossref records. Text recovery addressed layout omissions in PAPER_09 and PAPER_19; extraction and registry checks were not restarted during continuation.

The review spans acoustic classification, pretrained representations, speech corpora, pronunciation, facial expressions, conversational practice, visual analytics, usability and clinical reviews. It is a critical review of a supplied collection, not an exhaustive systematic search of the entire field. Tables, plots and metadata discrepancies still needing confirmation are explicitly retained.

## Most useful sources by research purpose

| Research purpose | Priority sources | Why they matter / limits |
|---|---|---|
| Wav2Vec2 and evaluation partitions | PAPER_12, pp. 2-5 | Closest acoustic-backbone precedent; speaker partitions and cross-dataset testing; classification differs from SpeechAI regression |
| Indian-context data and aggregation | PAPER_05, pp. 2-4 | Direct labels, read/spontaneous speech, external-corpus testing and pooled/speaker WER; release/hour discrepancy remains |
| Acoustic baselines and runtime | PAPER_09, pp. 2-4; PAPER_07, pp. 2-4; PAPER_06, pp. 3-5 | MFCC, temporal modeling, feature ablation and timing; protocols and endpoints differ |
| Multimodal reflection | PAPER_19, pp. 3-9 | Rich features, example retrieval, design study and uncertainty/complexity; not a clinical predictor |
| Feedback safety and practice goals | PAPER_08, pp. 1-3 | Supplementary roleplay, participation and caution about AI therapy advice; no formal patient trial |
| API coaching and interfaces | PAPER_18, pp. 3-6; PAPER_13, pp. 3-6 | Interview/scenario/reward workflows; incomplete independent outcomes |
| Pronunciation construct | PAPER_02, pp. 3-5 | Formant-based articulatory evidence differs from ASR text mismatch |
| Clinical limitations/background | PAPER_04, pp. 14-19; PAPER_22, pp. 2, 11-12 | Diversity, severity/intelligibility, generalization and explainability; secondary evidence |
| Future language/vision scope | PAPER_01, pp. 3-7; PAPER_15, pp. 3-4; PAPER_11, pp. 2-5; PAPER_16, pp. 4-6 | Language-specific data or actual expression models; not features currently implemented in SpeechAI |

All remaining supplied papers remain represented in individual analyses and the matrix: PAPER_03 contextual graphs, PAPER_10 AI/VR education, PAPER_14 audiovisual emotion feedback, PAPER_17 broad speech diagnosis, PAPER_20 StutterAI and PAPER_21 MFCC/SMOTE StutterNet. Their relevance is not erased by reporting limitations; their numerical claims carry explicit cautions.

## Findings that should govern eventual writing

1. **Separate engineering integration from scientific validation.** Multiple reviewed systems already combine speech, vision and feedback. SpeechAI's integration is describable, but novelty and superiority require a fair comparison and broader original-source literature work.
2. **Use direct targets and grouped tests.** The closest acoustic literature makes data imbalance, ambiguous labels and speaker leakage central. SpeechAI's row split, crop/label mismatch and constructed six-parameter targets are current research weaknesses, not gaps already solved.
3. **Keep measurement constructs distinct.** Reference WER, acoustic vowel error, clip/type accuracy, detector mAP, human intelligibility and learning benefit are different outcomes. A recognized-word mismatch or log probability is not automatically pronunciation or clarity ground truth.
4. **Treat emotion as missing in current SpeechAI.** Its fixed output is not comparable with a trained facial-expression model. It must not be presented as a measured modality or validated inner state.
5. **Evaluate usefulness and safety separately from fluency.** EaseTalk's nonclinical scope and participation goals qualify a purely deficit-oriented scoring story. SpeechAI's advice and rewards need independent appropriateness and user evaluation.
6. **Measure the complete runtime boundary.** Fast inference on a fixed window, an async task, a configured auditory delay and end-to-end user latency are different properties. Current timing fields alone do not establish real-time scalability.
7. **Preserve source uncertainty.** Correct bibliographic identity does not resolve inconsistent tables, unknown denominators, early-access metadata or missing visual verification.

## Existing numerical evidence: what can be stated carefully

Selected examples illustrate why context must accompany each number:

- PAPER_05 Table VI, p. 4, reports Whisper WER of 4.55% pooled and 21.27% speaker-wise on its English evaluation. Those values cannot be assigned to SpeechAI's Whisper configuration.
- PAPER_07 Tables I-II, pp. 3-4, reports 92% CNN and 83% BiLSTM with weighted MFCC, but the endpoint label and random augmented-chunk partition require caution.
- PAPER_09 p. 4 reports feature costs and 30-ms combined-feature CPU model inference for a three-second clip. This does not mean zero-lookahead live speech processing.
- PAPER_12 Table V, p. 5, shows metric/split-dependent effects; a headline gain is not a universal benefit of gating or of Wav2Vec2.
- PAPER_20 Table IV, p. 6, reports modest detector accuracies despite broad assistant scope. An integrated app does not guarantee strong prediction.

The full selected numerical ledger is in [06_DATASETS_AND_EVALUATION_METRICS.md](06_DATASETS_AND_EVALUATION_METRICS.md). It includes author-report qualifications and page locators rather than a cross-task ranking.

## Citation issues to retain

PAPER_03 has five supplied pages against a registered six-page range; the bibliography omits disputed pagination. PAPER_19 uses the final 2024 journal issue, 30(1), 606-616, rather than the saved early-access registry values. Boli's 2.5/2.8-hour descriptions, PAPER_11's mAP/accuracy problem, PAPER_14's split-label conflict, PAPER_10's noise-adjusted outcomes and PAPER_21's unit/endpoint inconsistencies remain unresolved. Printed initials and unusual author ordering are preserved without invented expansions.

## From review to research evidence

```mermaid
flowchart LR
 A[Supplied papers and verified identities] --> B[Task-specific evidence and limitations]
 B --> C[Actual SpeechAI components]
 C --> D[Direct labels and independent grouped splits]
 D --> E[Matched baselines and component ablations]
 E --> F[Measured results with uncertainty]
 F --> G[Qualified manuscript claims]
```

Next work is to resolve submission-critical source issues, obtain original model/dataset/clinical references, freeze valid project targets/splits and execute the applicable experiments. This package supplies traceable literature analysis and a proposed protocol; it does not supply unperformed SpeechAI experiments or a final Springer paper.
