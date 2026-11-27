> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_18: Smart Prep: AI Based Interactive Interview Preparation System

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Smart_Prep_AI_Based_Interactive_Interview_Preparation_System.pdf` |
| Local PDF | [Open original](../../pdfs/Smart_Prep_AI_Based_Interactive_Interview_Preparation_System.pdf) |
| Local page count | 6 |
| Authors, all as recorded | Rajal M. Marvaniya; Avi S. Acharya; Dipali M. Detroja; Vipul K. Dabhi; Harshadkumar B. Prajapati |
| Title | Smart Prep: AI Based Interactive Interview Preparation System |
| Year used for citation | 2025 |
| Journal / conference | 2025 4th OPJU International Technology Conference (OTCON) on Smart Computing for Innovation and Advancement in Industry 5.0 |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-6 |
| DOI | 10.1109/OTCON65728.2025.11070972 |
| Verified DOI URL | [10.1109/OTCON65728.2025.11070972](https://doi.org/10.1109/OTCON65728.2025.11070972) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FOTCON65728.2025.11070972) retrieved; identity cross-check against PDF |
| Research domain | LLM interview practice and feedback |
| Study type | Web application and survey/performance report |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Flexible interview practice with domain-specific simulated interviewers and feedback (pp. 1-3).

### Motivation, objectives and research questions

Usability, relevance, feedback quality and perceived progress objectives; formal hypotheses NOT REPORTED.

### Proposed methodology / models

Svelte frontend, Flask backend, OpenAI ChatGPT API with role-specific agents, voice-to-text option and session/thread handling (pp. 3-4).

### System architecture

Choose agent/team ->question ->typed/spoken answer ->Flask/OpenAI processing ->individual/overall feedback ->tracked session (pp. 3-5).

### Preprocessing and feature extraction

Speech converted to text before backend feedback; ASR engine/model version and audio event analysis NOT REPORTED (p. 4).

### Dataset names, sizes and characteristics

Participant backgrounds mentioned but exact user count, recruitment and raw survey/test data NOT REPORTED (p. 5).

### Training, validation and testing

External API inference, no project training; exact model revision, prompts, independent feedback labels and split NOT REPORTED.

### Evaluation metrics

Survey positive/neutral/negative percentages, illustrative scores and average response seconds (p. 5).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Positive ease/UI/question relevance/feedback clarity | 80% /85% /90% /85% | 5 | Table II, denominator NOT REPORTED |
| Illustrative progress scores | around 60% ->75% ->85% or higher | 5 | Example observations, not controlled causal effect |
| Short/long question /agent switching latency | 3.0s /5.0s /1.5s | 5 | Table III, hardware/network/sample count NOT REPORTED |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors report favorable user feedback and progression; cannot infer an independently measured learning gain from system-generated scores.

### Strengths - reviewer assessment

Explicit implemented frontend/backend/API roles and response-time categories; discusses external-dependency/language limits.

### Limitations and reporting issues - reviewer assessment

Reviewer: undefined cohort and rubric, external model nonstationarity and English-only scope; survey satisfaction is not clinical/fluency accuracy.

### Future work proposed by authors

Custom model, broader languages, more tailored scenarios, bias reduction and richer analytics (p. 6).

## C. Relationship to the implemented SpeechAI project

Direct comparison for SpeechAI generated interview prompts and advice; SpeechAI is not a multi-agent interview dialogue system and uses different stack.

**Potential baseline (proposed, not implemented here):** Static/preset vs external-LLM generated questions with blinded feedback usefulness and latency measurements.

**Evidence needed before comparison:** Exact API snapshot, prompts, denominator, rubric, consent and independent outcomes.

**Review relevance:** High for API coaching architecture; not acoustic benchmark.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Smart_Prep_AI_Based_Interactive_Interview_Preparation_System.pdf`; SHA-256 `8af9d388987cb9324dedbc49a2f83ea3e628d49b64247d2da65370e8f1efa575`. [Page-numbered extraction](../extracted_text/PAPER_18.txt); [structured pages](../extracted_text/PAPER_18.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 8563 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 8120 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 7165 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 6647 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 7613 | 4 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 10840 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
