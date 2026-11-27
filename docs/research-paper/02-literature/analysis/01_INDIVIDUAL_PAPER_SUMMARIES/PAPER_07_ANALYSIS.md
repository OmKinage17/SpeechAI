> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_07: Deep Analysis of MFCC, LPC, MEL Spectrogram, and Weighted Features to Classify Stuttered and Non-Stuttered Speech

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Deep_Analysis_of_MFCC_LPC_MEL_Spectrogram_and_Weighted_Features_to_Classify_Stuttered_and_Non-Stuttered_Speech.pdf` |
| Local PDF | [Open original](../../pdfs/Deep_Analysis_of_MFCC_LPC_MEL_Spectrogram_and_Weighted_Features_to_Classify_Stuttered_and_Non-Stuttered_Speech.pdf) |
| Local page count | 5 |
| Authors, all as recorded | Nilanjan Banerjee; Nilambar Sethi; Samarjeet Borah |
| Title | Deep Analysis of MFCC, LPC, MEL Spectrogram, and Weighted Features to Classify Stuttered and Non-Stuttered Speech |
| Year used for citation | 2025 |
| Journal / conference | 2025 5th International Conference on Emerging Research in Electronics, Computer Science and Technology (ICERECT) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-5 |
| DOI | 10.1109/ICERECT65215.2025.11376013 |
| Verified DOI URL | [10.1109/ICERECT65215.2025.11376013](https://doi.org/10.1109/ICERECT65215.2025.11376013) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FICERECT65215.2025.11376013) retrieved; identity cross-check against PDF |
| Research domain | Acoustic features for binary stutter detection |
| Study type | CNN/BiLSTM feature comparison |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Identify fluent versus stuttered speech with informative acoustic/derivative features (pp. 1-2).

### Motivation, objectives and research questions

Which of MFCC/LPC/Mel and weighted derivative variants performs better under CNN/BiLSTM? Stated comparative objective, not preregistered hypothesis.

### Proposed methodology / models

Compare CNN and BiLSTM with MFCC/LPC/Mel and weighted first/second derivative combinations WMFCC/WLPC/WMEL (pp. 2-4).

### System architecture

UCLASS recordings -> three-second chunks/augmentation -> acoustic vectors -> CNN or BiLSTM -> fluent/stutter classification (pp. 2-4).

### Preprocessing and feature extraction

40-MFCC,12-LPC,128-Mel dimensions; noise addition, time shift/stretch, pitch shift; derivative combinations (pp. 2,4).

### Dataset names, sizes and characteristics

37 UCLASS Release One recordings from 4 female/33 male participants; augmented to 2,597 three-second items;520 test items reported (pp. 2-4).

### Training, validation and testing

Random20% test;400 epochs; batch 32; CNN RMSprop LR .00005/dropout .1; four conv layers256/256/128/128 with kernel9; BiLSTM128/64 (pp. 2-3).

### Evaluation metrics

Tables call the endpoint Validation Accuracy while listing test-data counts; precision/recall/F1 also supplied. This naming ambiguity must be retained.

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| CNN MFCC / WMFCC accuracy | 90% / 92% | 3 | Table I, endpoint labeled validation accuracy |
| BiLSTM MFCC / WMFCC accuracy | 81% / 83% | 4 | Table II, same naming ambiguity |
| CNN LPC / Mel / weighted Mel accuracy | 77% / 86% / 88% | 3 | Within-paper feature comparisons only |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

CNN WMFCC outperforms tested alternatives in the authors setting; this does not imply CNN always exceeds recurrent or pretrained models.

### Strengths - reviewer assessment

Controlled feature-family comparison and hardware/runtime environment stated (Python3.9, i3/8GB, p. 3).

### Limitations and reporting issues - reviewer assessment

Random augmented-chunk partitioning may leak speaker or augmentation relatives; task is binary despite an architecture description mentioning eight labels. Weighted feature formulas and validation/test semantics need replication.

### Future work proposed by authors

Type-level classification and correction, beyond current binary detection (pp. 4-5).

## C. Relationship to the implemented SpeechAI project

Motivates acoustic baselines for SpeechAI; SpeechAI has no explicit MFCC/LPC feature classifier.

**Potential baseline (proposed, not implemented here):** Mean/derivative MFCC plus CNN/BiLSTM evaluated with identical speaker-independent chunks.

**Evidence needed before comparison:** Freeze source-recording groups before augmentation, clarify output classes and recreate weighted features.

**Review relevance:** High for feature ablations.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Deep_Analysis_of_MFCC_LPC_MEL_Spectrogram_and_Weighted_Features_to_Classify_Stuttered_and_Non-Stuttered_Speech.pdf`; SHA-256 `3797b1a126a750cb9171c0275641ebf08718ef3c646f3a62fa4c356708b3b6a1`. [Page-numbered extraction](../extracted_text/PAPER_07.txt); [structured pages](../extracted_text/PAPER_07.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 8087 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 8713 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 3 | 6050 | 4 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 8512 | 2 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 6700 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
