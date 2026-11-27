> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_10: Enhancing Communication Skills in Higher Education Through Artificial Intelligence and Virtual Reality

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Enhancing_Communication_Skills_in_Higher_Education_Through_Artificial_Intelligence_and_Virtual_Reality.pdf` |
| Local PDF | [Open original](../../pdfs/Enhancing_Communication_Skills_in_Higher_Education_Through_Artificial_Intelligence_and_Virtual_Reality.pdf) |
| Local page count | 8 |
| Authors, all as recorded | Roberto Gomez Tobias; Jorge Alvarez; Martha Lorena Martinez Torres; Javier Armando Gonzalez Lozano |
| Title | Enhancing Communication Skills in Higher Education Through Artificial Intelligence and Virtual Reality |
| Year used for citation | 2025 |
| Journal / conference | 2025 Institute for the Future of Education Conference (IFE) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-8 |
| DOI | 10.1109/IFE63672.2025.11024614 |
| Verified DOI URL | [10.1109/IFE63672.2025.11024614](https://doi.org/10.1109/IFE63672.2025.11024614) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FIFE63672.2025.11024614) retrieved; identity cross-check against PDF |
| Research domain | Higher-education communication training with AI and VR |
| Study type | Small controlled pre/post study with noise-adjusted scores |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Evaluate communication-skills practice with immersive feedback rather than traditional training (pp. 1-3).

### Motivation, objectives and research questions

Whether AI/VR improves rubric outcomes and perceived engagement relative to traditional practice (pp. 1-3).

### Proposed methodology / models

Eight students randomized between control and Meta Quest3/Virtual Speech conditions; two professors score pace, gaze, listenability, fillers, content, body language; surveys and t-tests (pp. 2-6).

### System architecture

VR presentation practice ->automated feedback ->rubric pre/post assessment and user surveys; proprietary AI model architecture NOT REPORTED.

### Preprocessing and feature extraction

Authors add Gaussian noise to pre/post scores with mean 0 and SD0.5% of mean criterion score to simulate variation/avoid numerical precision errors (p. 2). This is adjusted outcome data, not untouched clinical measurement.

### Dataset names, sizes and characteristics

Eight students, four per arm apparent from survey counts; single campus; rubric0-100. Participant-level raw scores, randomization sequence and longitudinal follow-up NOT REPORTED (pp. 2-6).

### Training, validation and testing

No project model training; education intervention pre/post with external platform. Duration/session dose requires full protocol clarification.

### Evaluation metrics

Rubric scores, paired/independent t-tests and Likert-style survey counts (pp. 4-6).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Experimental speaking-pace mean pre/post | 66% ->82% | 5 | Table 2; noise-adjusted scoring protocol |
| Experimental eye-contact mean pre/post | 59% ->85% | 5 | Table 2; no SpeechAI comparison |
| Control speaking-pace mean pre/post | 65% ->68% | 5 | Table 2 |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors claim broad significant improvements; very large t-statistics and extreme p-values must be audited against tiny sample size, added noise and unknown independent observations (pp. 2,5).

### Strengths - reviewer assessment

Explicit control group and multi-criterion rubric; discloses score-noise modification.

### Limitations and reporting issues - reviewer assessment

Reviewer: n=8 limits inference; synthetic outcome perturbation and unexplained t/p combinations weaken causal/statistical credibility. Do not transfer reported significance into a SpeechAI efficacy claim.

### Future work proposed by authors

Larger/more varied samples, disciplines, long-term evaluation and wider integration (pp. 6-7).

## C. Relationship to the implemented SpeechAI project

Offers a candidate human-rating rubric for SpeechAI video, not a compatible classifier benchmark; SpeechAI has no VR intervention or controlled outcome study.

**Potential baseline (proposed, not implemented here):** Conventional practice vs current SpeechAI practice using original independent participant scores and blinded raters.

**Evidence needed before comparison:** Raw/noise-adjusted distinction, analysis code, proper participant unit and power/ethics review.

**Review relevance:** Useful study-design comparator; major statistical caution.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Enhancing_Communication_Skills_in_Higher_Education_Through_Artificial_Intelligence_and_Virtual_Reality.pdf`; SHA-256 `3b54a567ad4560ec47ddbe39dca4ee382d1b1aa6d4fb08e1cacbde536539332a`. [Page-numbered extraction](../extracted_text/PAPER_10.txt); [structured pages](../extracted_text/PAPER_10.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 5872 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 8402 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 3 | 7949 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 10121 | 0 | TABLE_VISUAL_CHECK |
| 5 | 9151 | 0 | TABLE_VISUAL_CHECK |
| 6 | 7574 | 0 | TABLE_VISUAL_CHECK |
| 7 | 9928 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 8 | 3380 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
