> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_02: AI-Based English Vowel Formant Recognition and Pronunciation Correction Platform

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `AI-Based_English_Vowel_Formant_Recognition_and_Pronunciation_Correction_Platform.pdf` |
| Local PDF | [Open original](../../pdfs/AI-Based_English_Vowel_Formant_Recognition_and_Pronunciation_Correction_Platform.pdf) |
| Local page count | 6 |
| Authors, all as recorded | Jianying Deng; Chuang Liu; Zixin Zhou |
| Title | AI-Based English Vowel Formant Recognition and Pronunciation Correction Platform |
| Year used for citation | 2024 |
| Journal / conference | 2024 5th International Conference on Information Science and Education (ICISE-IE) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 61-66 |
| DOI | 10.1109/ICISE-IE64355.2024.11025451 |
| Verified DOI URL | [10.1109/ICISE-IE64355.2024.11025451](https://doi.org/10.1109/ICISE-IE64355.2024.11025451) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FICISE-IE64355.2024.11025451) retrieved; identity cross-check against PDF |
| Research domain | Computer-assisted pronunciation training and vowel acoustics |
| Study type | Formant-based prototype with reported learner study |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Aggregate ASR scores do not explain vowel-specific articulatory deviations (pp. 1-3).

### Motivation, objectives and research questions

Objectives: fine-grained formants, visualization and personalization; formal hypotheses NOT REPORTED (p. 1).

### Proposed methodology / models

CNN plus BiLSTM classifies vowel formant sequences; F1/F2/F3 comparison generates articulatory guidance and IPA/3D vowel-space visualizations (pp. 3-5).

### System architecture

Segment vowel audio -> Parselmouth formant tracking/DTW -> hybrid classifier -> target comparison -> visual corrective feedback (pp. 3-5).

### Preprocessing and feature extraction

Annotated acoustic segmentation, formant extraction and dynamic time warping; librosa, parselmouth and matplotlib named (pp. 4-5).

### Dataset names, sizes and characteristics

LibriSpeech train-clean-100 named for training; Santa Barbara Corpus/SLR155 named for testing; 62 learners in a three-week study (pp. 3-5). Actual selected audio count and learner control assignment NOT REPORTED.

### Training, validation and testing

Keras CNN, batch normalization, max pooling, BiLSTM and softmax; stratified training/validation and cross-validation described without exact ratios, seeds or layer dimensions (p. 4).

### Evaluation metrics

Vowel precision/recall/F1, classification performance and learner improvement; latency discussed qualitatively (pp. 4-5).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Most vowel-category precision/recall/F1 | exceed 80% | 5 | Threshold statement, not exact per-class table |
| Learner study | 62 participants; 3 weeks | 5 | Study size/duration, not proof of causal benefit |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors report recognition and progress for difficult vowels; precise improvements are graph-based and must not be reverse-engineered without chart validation (p. 5).

### Strengths - reviewer assessment

Targets acoustic vowel evidence rather than word-level ASR mismatch; explicitly connects feedback to measured formants.

### Limitations and reporting issues - reviewer assessment

Reviewer: architecture, splits, acoustic segmentation ground truth, accent normalization and numerical learner endpoints are incompletely specified. Formant-to-articulator mappings are approximations, not measured tongue movement.

### Future work proposed by authors

Diverse accents, advanced noise reduction and expanded pronunciation applications (pp. 5-6).

## C. Relationship to the implemented SpeechAI project

Directly distinguishes phonetic scoring from SpeechAI jiwer/SequenceMatcher text agreement. SpeechAI has no Parselmouth formant/DTW vowel module.

**Potential baseline (proposed, not implemented here):** A future phonetic comparator only after SpeechAI implements a compatible vowel task and independent labels; not a current head-to-head baseline.

**Evidence needed before comparison:** Exact vowel test identities, class metrics, phonetic alignment, participant design and calibrated target distributions.

**Review relevance:** High for pronunciation construct validity.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `AI-Based_English_Vowel_Formant_Recognition_and_Pronunciation_Correction_Platform.pdf`; SHA-256 `57a0baba005d8f132b9703c9949ed5c368f7e9a13855244a1133a512c5ece57b`. [Page-numbered extraction](../extracted_text/PAPER_02.txt); [structured pages](../extracted_text/PAPER_02.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 5706 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 2 | 8153 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 6561 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 6001 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 6867 | 3 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 1823 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
