> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_16: Real Time Analysis and Recognition of Facial Expressions

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Real_Time_Analysis_and_Recognition_of_Facial_Expressions.pdf` |
| Local PDF | [Open original](../../pdfs/Real_Time_Analysis_and_Recognition_of_Facial_Expressions.pdf) |
| Local page count | 7 |
| Authors, all as recorded | Rajkumar Komati; Shivani Shamkuwar; Vaidehi Satfale |
| Title | Real Time Analysis and Recognition of Facial Expressions |
| Year used for citation | 2025 |
| Journal / conference | 2025 International Conference on Sustainable Technologies for Humanity and Smart World (HSWTech) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-7 |
| DOI | 10.1109/HSWTech64936.2025.11277426 |
| Verified DOI URL | [10.1109/HSWTech64936.2025.11277426](https://doi.org/10.1109/HSWTech64936.2025.11277426) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FHSWTech64936.2025.11277426) retrieved; identity cross-check against PDF |
| Research domain | Facial-expression recognition and public-speaking feedback |
| Study type | CNN/ResNet50 training prototype |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Provide feedback on visible expressions during presentations/interviews (pp. 1-3).

### Motivation, objectives and research questions

Assess facial-expression models and contextual feedback; formal efficacy hypothesis NOT REPORTED.

### Proposed methodology / models

CNN and pretrained/residual ResNet50, face detection and webcam-oriented expression feedback (pp. 3-6).

### System architecture

Face acquisition/preprocessing ->Haar/face extraction ->CNN/ResNet50 classifier ->expression percentages/contextual feedback (pp. 3-4).

### Preprocessing and feature extraction

128x128 face regions, dropout, ReLU, pooling and image preprocessing; FER2013/CK+ described (p. 4).

### Dataset names, sizes and characteristics

FER2013 described as 35,887grayscale faces; CK+593sequences; custom validation set described without size, identity split or release (pp. 4-5).

### Training, validation and testing

TensorFlow/Keras; CNN16 epochs reported for one preliminary curve; additional epochs proposed; exact full optimized training protocol NOT REPORTED (pp. 4-6).

### Evaluation metrics

Learning-curve accuracy/loss and confusion matrix (p. 5).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Preliminary CNN accuracy | approximately49% after 16 epochs | 5 | Stage-specific result; not final held-out deployment accuracy |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors describe improving training by increasing epochs; real-time webcam integration and further CNN/ResNet comparison also appear as future work (p. 6), qualifying the title.

### Strengths - reviewer assessment

Reports a weak preliminary result rather than only a strong headline; describes dataset/model alternatives.

### Limitations and reporting issues - reviewer assessment

Reviewer: incomplete final metric/test protocol and ambiguity between implemented/training-stage/future webcam functionality; custom validation sample size absent. Visible expression is not inner state.

### Future work proposed by authors

Larger data, better training, voice/body fusion, real-time webcam, context/culture awareness and AR/VR (p. 6).

## C. Relationship to the implemented SpeechAI project

SpeechAI already has landmark video extraction but emotion is fixed; neither project is established as validated psychological interpretation.

**Potential baseline (proposed, not implemented here):** Future face-expression comparison after shared labeled images and identity-independent split; not gaze/posture baseline.

**Evidence needed before comparison:** Final trained weights, rater labels, exact dataset sizes, test accuracy and frame latency.

**Review relevance:** Moderate; preliminary quantitative evidence.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Real_Time_Analysis_and_Recognition_of_Facial_Expressions.pdf`; SHA-256 `97f99ed67857ef7fee6102a0dcf03e04e3f2981d3a572c0f5cb8e43c43774a18`. [Page-numbered extraction](../extracted_text/PAPER_16.txt); [structured pages](../extracted_text/PAPER_16.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 7903 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 4312 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 6518 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 7642 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 5 | 4170 | 5 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 8919 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 7 | 4947 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
