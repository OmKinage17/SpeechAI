> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_14: Improve Communication Skills using AI

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Improve_Communication_Skills_using_AI.pdf` |
| Local PDF | [Open original](../../pdfs/Improve_Communication_Skills_using_AI.pdf) |
| Local page count | 5 |
| Authors, all as recorded | Swati V. Jadhav; Sandip R. Shinde; Devanshu K. Dalal; Tanishq M. Deshpande; Avinash S. Dhakne; Yash M. Gaherwar |
| Title | Improve Communication Skills using AI |
| Year used for citation | 2023 |
| Journal / conference | 2023 International Conference on Emerging Smart Computing and Informatics (ESCI) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-5 |
| DOI | 10.1109/ESCI56872.2023.10099941 |
| Verified DOI URL | [10.1109/ESCI56872.2023.10099941](https://doi.org/10.1109/ESCI56872.2023.10099941) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FESCI56872.2023.10099941) retrieved; identity cross-check against PDF |
| Research domain | Multimodal communication and emotion-feedback web application |
| Study type | CNN/LSTM prototype and reported learning curves |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Provide public-speaking/interview practice with voice, face and language feedback (pp. 1-3).

### Motivation, objectives and research questions

Design objective; formal comparative hypotheses NOT REPORTED.

### Proposed methodology / models

Pipe/filter web architecture with CNN facial expressions, LSTM voice emotion and intended NLP grammar/vocabulary guidance (pp. 2-3).

### System architecture

Face/audio capture ->gray face CNN and MFCC LSTM ->predictions ->web feedback; HTML/CSS/JavaScript UI and backend integration (pp. 2-4).

### Preprocessing and feature extraction

FER2013 faces48x48x1; MFCC NumPy features for speech; TESS four emotions with 400 clips per emotion described (pp. 2-3).

### Dataset names, sizes and characteristics

FER2013 for face and TESS for voice; selected training/validation counts and speaker-independent partition NOT REPORTED (p. 2).

### Training, validation and testing

Google Colab GPU; voice LSTM hidden64/32, ReLU, softmax, Adam/categorical cross-entropy; face CNN with pool/batchnorm/dropout/dense (pp. 2-3).

### Evaluation metrics

Training/validation accuracy and losses, comparison Table I (p. 4).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Voice training /validation accuracy (prose) | 99.98% /90.68% | 4 | Table I instead labels90.68% test and 99.98% validation; unresolved |
| Voice training /validation loss | about 7e-5 /0.47 | 4 | Learning-curve prose; no clinical outcome |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Prototype describes integrated feedback and strong in-domain voice classification; table/prose disagreement prevents a clean test-performance claim.

### Strengths - reviewer assessment

Specific speech/face datasets and recurrent architecture; relates acoustic and visible feedback.

### Limitations and reporting issues - reviewer assessment

Reviewer: speaker leakage risk in small acted-emotion corpus; model/reporting inconsistency; no validated communication-improvement study or well-specified grammar module.

### Future work proposed by authors

Exact concrete author future-work list NOT REPORTED in the inspected results/conclusion; deployment and expanded feedback remain scope aspirations.

## C. Relationship to the implemented SpeechAI project

Similar audiovisual coaching intent; SpeechAI fixed emotion distribution is not equivalent to trained CNN/LSTM emotion recognition.

**Potential baseline (proposed, not implemented here):** Only a future emotion classifier comparator with matched data and corrected split labels; not overall SpeechAI fluency baseline.

**Evidence needed before comparison:** Held-out speaker identity, test definition, face endpoints and independent usefulness outcomes.

**Review relevance:** High architectural relevance; metric-label caution.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Improve_Communication_Skills_using_AI.pdf`; SHA-256 `2d6f54a8e87bf910a5f87305ad4755f8c1c208b8de8a0a6c63b5b9a2d5fbd2bf`. [Page-numbered extraction](../extracted_text/PAPER_14.txt); [structured pages](../extracted_text/PAPER_14.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 7589 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 6007 | 3 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 6359 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 3980 | 6 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 7788 | 3 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
