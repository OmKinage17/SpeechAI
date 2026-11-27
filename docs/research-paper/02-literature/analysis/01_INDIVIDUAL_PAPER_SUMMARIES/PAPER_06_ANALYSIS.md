> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_06: ClearFlow: Deep Learning-Based Fluency Enhancer for Stuttered Speech

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `ClearFlow_Deep_Learning-Based_Fluency_Enhancer_for_Stuttered_Speech.pdf` |
| Local PDF | [Open original](../../pdfs/ClearFlow_Deep_Learning-Based_Fluency_Enhancer_for_Stuttered_Speech.pdf) |
| Local page count | 6 |
| Authors, all as recorded | Suketha; Vrinda U N; Thejaswini K; Brundha Hegde; Khushi Rai |
| Title | ClearFlow: Deep Learning-Based Fluency Enhancer for Stuttered Speech |
| Year used for citation | 2025 |
| Journal / conference | 2025 Second International Conference on Computing, Semiconductor, Mechatronics, Intelligent Systems and Communications (COSMIC) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 263-268 |
| DOI | 10.1109/COSMIC67569.2025.11380940 |
| Verified DOI URL | [10.1109/COSMIC67569.2025.11380940](https://doi.org/10.1109/COSMIC67569.2025.11380940) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FCOSMIC67569.2025.11380940) retrieved; identity cross-check against PDF |
| Research domain | Stutter classification and auditory feedback |
| Study type | CNN-BiLSTM experiment and preliminary feedback prototype |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Accessible timely detection of repetitions, prolongations and blocks with corrective feedback (pp. 1-3).

### Motivation, objectives and research questions

Compare hybrid CNN-BiLSTM with simpler detectors and explore DAF/AAF integration; formal hypotheses NOT REPORTED.

### Proposed methodology / models

MFCC CNN-BiLSTM classifier; visual feedback, delayed auditory feedback (DAF) and altered auditory feedback (AAF) (pp. 3-5).

### System architecture

Audio/noise processing -> MFCC, pitch/energy -> CNN local patterns -> 128-unit-per-direction BiLSTM -> softmax types -> visual/audio feedback (pp. 3-4).

### Preprocessing and feature extraction

Noise reduction, pitch/time/noise augmentation, MFCC extraction; dropout 0.3 and batch normalization (pp. 3-4).

### Dataset names, sizes and characteristics

Table I lists 860 UCLASS/FluencyBank samples: UCLASS repetitions120/prolongations90; FluencyBank repetitions300/prolongations200/blocks150. These are selected counts, not complete corpus sizes (p. 3).

### Training, validation and testing

70/20/10 train/validation/test; 50 epochs, Adam LR .001, categorical cross-entropy and early stopping. Speaker grouping and split-before-augmentation are NOT REPORTED (p. 4).

### Evaluation metrics

Accuracy, precision, recall, F1, confusion matrices and feedback latency (pp. 4-5).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| CNN-BiLSTM accuracy / precision / recall / F1 | 89.2% / 88.5% / 87.9% / 88.2% | 4 | Table II, selected dataset |
| CNN-only accuracy | 84.3% | 6 | Conclusion; not independent replication |
| Feedback response latency | 85 ms average | 5 | Pre-recorded UCLASS preliminary feedback test |
| DAF / pitch alteration | 200 ms / +/-10% | 4-5 | Configured feedback, not recognition latency |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors favor hybrid temporal modeling over CNN alone and report prototype auditory feedback; recorded-sample validation does not prove therapeutic benefit (pp. 4-6).

### Strengths - reviewer assessment

Explicit sample table, split/hyperparameters and latency/feedback distinctions.

### Limitations and reporting issues - reviewer assessment

Small data and unclear speaker isolation; reproduction artifacts not supplied; DAF delay must not be confused with response latency or end-to-end clinical effectiveness.

### Future work proposed by authors

Mobile/IoT/home/clinical deployment, larger robust data and broader practical use discussed (p. 6).

## C. Relationship to the implemented SpeechAI project

SpeechAI is batch coaching without DAF/AAF and uses regression/proxies rather than this event classifier.

**Potential baseline (proposed, not implemented here):** MFCC CNN and CNN-BiLSTM on an independently relabeled shared event task; feedback evaluation is separate.

**Evidence needed before comparison:** Speaker-aware splits, per-event labels and independent hardware/latency replication; controlled user study for fluency claims.

**Review relevance:** High for classifier/latency comparison.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `ClearFlow_Deep_Learning-Based_Fluency_Enhancer_for_Stuttered_Speech.pdf`; SHA-256 `3fa1a4962046ca4d202ec068efdece82e8e408d79bf148149af2736b63fadfe0`. [Page-numbered extraction](../extracted_text/PAPER_06.txt); [structured pages](../extracted_text/PAPER_06.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 6727 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 7791 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 3 | 7465 | 2 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 6425 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 7834 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 11962 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
