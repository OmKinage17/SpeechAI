> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_08: DEMO: EaseTalk: An LLM-Driven Speech Practice Tool for Real-Life Scenarios

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `DEMO_EaseTalk_An_LLM-Driven_Speech_Practice_Tool_for_Real-Life_Scenarios.pdf` |
| Local PDF | [Open original](../../pdfs/DEMO_EaseTalk_An_LLM-Driven_Speech_Practice_Tool_for_Real-Life_Scenarios.pdf) |
| Local page count | 3 |
| Authors, all as recorded | Marco Faggiani; Malik Muhammad Qirtas; Pauline Frizelle; Fiona Ryan; Nicole Muller; Andrea Visentin |
| Title | DEMO: EaseTalk: An LLM-Driven Speech Practice Tool for Real-Life Scenarios |
| Year used for citation | 2025 |
| Journal / conference | 2025 IEEE International Conference on Smart Computing (SMARTCOMP) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 246-248 |
| DOI | 10.1109/SMARTCOMP65954.2025.00045 |
| Verified DOI URL | [10.1109/SMARTCOMP65954.2025.00045](https://doi.org/10.1109/SMARTCOMP65954.2025.00045) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FSMARTCOMP65954.2025.00045) retrieved; identity cross-check against PDF |
| Research domain | Scenario-based LLM speech practice and safety |
| Study type | Three-page demo; preliminary expert impressions |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Transfer practice to everyday conversations and reduce avoidance without making fluency the sole goal (pp. 1-3).

### Motivation, objectives and research questions

Design objectives rather than a tested efficacy hypothesis; formal quantitative questions NOT REPORTED.

### Proposed methodology / models

Flutter/Firebase scenario-based role play; ASR text and prompt-engineered GPT3.5 support conversation and purported disfluency identification; voluntary stuttering allowed (pp. 1-2).

### System architecture

Authenticate -> select/create scenario/difficulty/goals -> speech transcript -> LLM dialogue -> self-paced practice, Firebase data (p. 2).

### Preprocessing and feature extraction

ASR transcription and structured prompt reasoning described; named ASR version/acoustic event extraction NOT REPORTED.

### Dataset names, sizes and characteristics

No formal participant dataset or benchmark. Domain-expert feedback described; exact expert sample size NOT REPORTED (pp. 2-3).

### Training, validation and testing

No in-house training; OpenAI GPT3.5 inference. Fine-tuning, held-out test set and benchmark protocol NOT REPORTED.

### Evaluation metrics

Qualitative flexibility, meaningfulness and expert suggestions; no accuracy/efficacy endpoint (pp. 2-3).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Formal testing with people who stutter | not yet conducted | 2 | Author-explicit limitation; no numeric clinical result |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors deliberately exclude AI-generated therapeutic feedback from the current version because inaccurate feedback and fluency-focused pressure may increase anxiety; tool complements, not replaces, professional therapy (pp. 2-3).

### Strengths - reviewer assessment

Explicit nonclinical scope, participatory expert input and transparent safety boundary; separates practice participation from fluency.

### Limitations and reporting issues - reviewer assessment

No formal user trial, detection metrics or acoustic validation; transcript prompts cannot guarantee detection of silent blocks/prolongations. Expert enthusiasm is not efficacy evidence.

### Future work proposed by authors

Ethically approved study, multilingual access, adaptive environmental/scenario challenges and therapist-grounded retrieval approaches (p. 3).

## C. Relationship to the implemented SpeechAI project

Closest conceptual comparison for SpeechAI generated exercises/advice. SpeechAI currently returns AI pathologist-style advice and numerical fluency scores; it lacks the same explicit feedback-safety design evidence.

**Potential baseline (proposed, not implemented here):** Scenario/preset practice and clinician-approved advice comparators; assess participation/usefulness/safety rather than comparing nonexistent accuracy.

**Evidence needed before comparison:** Validated event references, exact provider/version/prompt record and ethical controlled user evaluation.

**Review relevance:** Very high for scope and feedback safety.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `DEMO_EaseTalk_An_LLM-Driven_Speech_Practice_Tool_for_Real-Life_Scenarios.pdf`; SHA-256 `c786f19301bc342fd37c867926070d489315b640ced6a8220e93fe3d38f64a43`. [Page-numbered extraction](../extracted_text/PAPER_08.txt); [structured pages](../extracted_text/PAPER_08.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 7802 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 7045 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 10481 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
