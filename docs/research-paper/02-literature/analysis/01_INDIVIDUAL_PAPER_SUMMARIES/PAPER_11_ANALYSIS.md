> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_11: Enhancing Real-Time Facial Emotion Detection with YOLOv12 Architecture

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Enhancing_Real-Time_Facial_Emotion_Detection_with_YOLOv12_Architecture.pdf` |
| Local PDF | [Open original](../../pdfs/Enhancing_Real-Time_Facial_Emotion_Detection_with_YOLOv12_Architecture.pdf) |
| Local page count | 6 |
| Authors, all as recorded | Humaira Helen; Md. Uzzal Mia; Ahmad Tarmizi Abdul Ghani; Rinku Islam; Md. Sarwar Hosain; Md. Omar Faruk |
| Title | Enhancing Real-Time Facial Emotion Detection with YOLOv12 Architecture |
| Year used for citation | 2025 |
| Journal / conference | 2025 International Conference on Electrical Engineering and Informatics (ICEEI) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-6 |
| DOI | 10.1109/ICEEI68459.2025.11330266 |
| Verified DOI URL | [10.1109/ICEEI68459.2025.11330266](https://doi.org/10.1109/ICEEI68459.2025.11330266) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FICEEI68459.2025.11330266) retrieved; identity cross-check against PDF |
| Research domain | Facial expression object detection |
| Study type | YOLOv12n transfer-learning experiment |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Balance facial-expression recognition and inference efficiency under lighting/occlusion (pp. 1-2).

### Motivation, objectives and research questions

Accuracy/efficiency objective; a reproducible real-time latency hypothesis NOT REPORTED.

### Proposed methodology / models

Fine-tune pretrained YOLOv12n with area attention, R-ELAN and depthwise convolutions for eight expression categories (p. 2).

### System architecture

Kaggle YOLO-format face images ->resize ->pretrained detector fine-tuning ->boxes/classes/confidences (pp. 2-4).

### Preprocessing and feature extraction

96x96 source faces bilinearly enlarged to640x640; normalized box labels and predefined train/validation/test folders (p. 2).

### Dataset names, sizes and characteristics

AffectNet-derived Kaggle YOLO subset. Full AffectNet around 0.4million described, but Table II evaluates5,404 images across eight classes; these are distinct counts (pp. 2,4).

### Training, validation and testing

20 epochs, SGD initialLR.001, cosine schedule, TeslaT4;2,569,608 parameters/272 layers;2.174 h training (p. 2).

### Evaluation metrics

Box precision/recall, mAP50, mAP50-95, confusion matrices; abstract calls82.0% accuracy (pp. 1,3-5).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Overall precision / recall | 0.737 /0.743 | 4 | Table II |
| mAP50 /mAP50-95 | 0.82 /0.82 | 4 | Table II; not automatically classification accuracy |
| Headline accuracy | 82.0% | 1,5 | Author label differs from mAP table |
| Happy mAP50 /mAP50-95 | 0.85 /0.95 | 4 | Internal anomaly: stricter averaged IoU mAP exceeds mAP50; do not silently correct |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors report favorable accuracy-speed tradeoff; exact measured FPS/end-to-end latency is not established in reviewed text.

### Strengths - reviewer assessment

Reports architecture, hardware, training time, class counts and detector metrics.

### Limitations and reporting issues - reviewer assessment

Reviewer: comparison table cites other architectures without establishing matched training/test settings; metric naming, confidence percentages and mAP ordering are inconsistent. A box confidence is not a psychological-state probability.

### Future work proposed by authors

Broader robust real-world emotion-aware deployment (p. 5); clinical use unvalidated.

## C. Relationship to the implemented SpeechAI project

Potential replacement candidate for SpeechAI fixed emotion outputs, but not an implemented module; landmark facing differs from expression classification.

**Potential baseline (proposed, not implemented here):** Only compare on a lawful shared expression task with identity-separated split and accuracy/mAP/FPS distinguished.

**Evidence needed before comparison:** Exact subset version, identity split, correct metric tables and hardware timing.

**Review relevance:** Relevant future vision baseline; strong metric caution.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Enhancing_Real-Time_Facial_Emotion_Detection_with_YOLOv12_Architecture.pdf`; SHA-256 `723dd8806f77dde3dcf9556d3d7d2fd0f145cc39efa5031387e3fa8b8f127997`. [Page-numbered extraction](../extracted_text/PAPER_11.txt); [structured pages](../extracted_text/PAPER_11.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 6869 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 7804 | 0 | TABLE_VISUAL_CHECK |
| 3 | 3339 | 3 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 4485 | 4 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 9707 | 2 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 1726 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
