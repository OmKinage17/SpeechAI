> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_19: SpeechMirror: A Multimodal Visual Analytics System for Personalized Reflection of Online Public Speaking Effectiveness

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `SpeechMirror_A_Multimodal_Visual_Analytics_System_for_Personalized_Reflection_of_Online_Public_Speaking_Effectiveness.pdf` |
| Local PDF | [Open original](../../pdfs/SpeechMirror_A_Multimodal_Visual_Analytics_System_for_Personalized_Reflection_of_Online_Public_Speaking_Effectiveness.pdf) |
| Local page count | 11 |
| Authors, all as recorded | Zeyuan Huang; Qiang He; Kevin Maher; Xiaoming Deng; Yu-Kun Lai; Cuixia Ma; Sheng-feng Qin; Yong-Jin Liu; Hongan Wang |
| Title | SpeechMirror: A Multimodal Visual Analytics System for Personalized Reflection of Online Public Speaking Effectiveness |
| Year used for citation | 2024 |
| Journal / conference | IEEE Transactions on Visualization and Computer Graphics |
| Publisher | Institute of Electrical and Electronics Engineers (IEEE) |
| Volume / issue | 30 / 1 |
| Published page range | 606-616 |
| DOI | 10.1109/TVCG.2023.3326932 |
| Verified DOI URL | [10.1109/TVCG.2023.3326932](https://doi.org/10.1109/TVCG.2023.3326932) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FTVCG.2023.3326932) retrieved; identity cross-check against PDF |
| Research domain | Multimodal visual analytics for online public speaking |
| Study type | Design study, corpus analysis and usability evaluation |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. Final local journal version overrides early-access Crossref year/pagination. Primary author institutional record confirms 2024,30(1),606-616. |

## B. Research content and critical analysis

### Research problem

Help online speakers understand and compare presentation techniques using evidence from other speeches (pp. 1-4).

### Motivation, objectives and research questions

Design considerations derived from domain interviews; factor effectiveness, comparison and intuitive reflection are objectives (pp. 3-4).

### Proposed methodology / models

SpeechMirror integrates video/acoustic/text features, factor-effectiveness analysis, similarity recommendation, SpeechTwin visual summaries, SpeechPlayer overlays and linked panels (pp. 4-7).

### System architecture

d3.js/Flask/MongoDB; collection ->feature extraction ->factor analysis ->similarity recommendation ->linked visual interface (p. 4).

### Preprocessing and feature extraction

OpenFace gaze/head geometry, CNN expressions, FasterRCNN ResNet50FPN and HRNet/MMPose pose features, Parselmouth pitch/intensity, timestamp pace; min-max factor vectors and semantic script vectors (pp. 4-5).

### Dataset names, sizes and characteristics

102 WCPS speech videos, about 7 minutes each;6 formative interviewees(4 experts/2 amateurs) and separate 8 evaluation participants(4 experts/4 amateurs) (pp. 3-4,8).

### Training, validation and testing

Uses pretrained feature extractors and corpus factor analysis, not a new clinical detector; recommendation uses Euclidean/cosine distances and heap retrieval (pp. 4-5).

### Evaluation metrics

Factor associations with contest effectiveness, qualitative insights, questionnaires/Mean+SD and 90-100minute evaluation sessions (pp. 4,7-9).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Watching-camera ratio association | p=0.265 | 4 | Table 1; nonsignificant association in this corpus, not universal no-effect |
| Speech-rate average association | p=0.198 | 4 | Table 1; not evidence against pace training generally |
| Formative/evaluation participants | 6 /8 | 3,8 | Separate studies; not 14 efficacy participants |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Users appreciated reference comparisons but reported complexity/information overload; model errors and uncertainty visualization are discussed(pp. 8-9).

### Strengths - reviewer assessment

Clear design rationale, multimodal evidence, matched examples and explicit user limitations; empirically questions simplistic factor weighting.

### Limitations and reporting issues - reviewer assessment

Reviewer:contest-rank correlations are not causal communication benefit; small usability group and high-quality contest domain limit generalization; feature extraction inaccuracies acknowledged. Crossref early-access metadata differs from final local 30(1),606-616,2024.

### Future work proposed by authors

Better extraction/uncertainty display, simplified UI, more factors and multimodal recommendations (p. 9).

## C. Relationship to the implemented SpeechAI project

Strongest multimodal architecture comparator; SpeechAI has rule windows/weighted scores but no reference-video retrieval, SpeechTwin, empirically fitted factor effects or validated expression inference.

**Potential baseline (proposed, not implemented here):** Speech-only vs SpeechAI multimodal display; reference-comparison assistance and human-rating agreement, not disorder-classification accuracy.

**Evidence needed before comparison:** Shared video tasks, rater-defined outcomes, domain/camera/noise robustness and noncausal wording for correlations.

**Review relevance:** Very high for video analytics and construct validity.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `SpeechMirror_A_Multimodal_Visual_Analytics_System_for_Personalized_Reflection_of_Online_Public_Speaking_Effectiveness.pdf`; SHA-256 `dc17e7cccf6e43057826b456a763a0d5edce14cea181bf7634005fae2bf47b00`. [Page-numbered extraction](../extracted_text/PAPER_19.txt); [structured pages](../extracted_text/PAPER_19.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 9110 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 5317 | 1 | LAYOUT_DROPPED_TEXT_PLAIN_RECOVERED; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 11107 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 4 | 11999 | 10 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 10826 | 0 | TABLE_VISUAL_CHECK |
| 6 | 7840 | 2 | LAYOUT_DROPPED_TEXT_PLAIN_RECOVERED; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 7 | 6929 | 1 | LAYOUT_DROPPED_TEXT_PLAIN_RECOVERED; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 8 | 10771 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 9 | 11121 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 10 | 12638 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 11 | 10573 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
