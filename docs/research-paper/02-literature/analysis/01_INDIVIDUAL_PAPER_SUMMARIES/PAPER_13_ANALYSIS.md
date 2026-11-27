> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_13: Gamified Conversational AI Tool for Improving Social and Emotional Skills in Children with Autism Spectrum Disorder

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Gamified_Conversational_AI_Tool_for_Improving_Social_and_Emotional_Skills_in_Children_with_Autism_Spectrum_Disorder.pdf` |
| Local PDF | [Open original](../../pdfs/Gamified_Conversational_AI_Tool_for_Improving_Social_and_Emotional_Skills_in_Children_with_Autism_Spectrum_Disorder.pdf) |
| Local page count | 6 |
| Authors, all as recorded | Kanagamalliga S; Vinayagam P; Sowmithra R; Reshma S |
| Title | Gamified Conversational AI Tool for Improving Social and Emotional Skills in Children with Autism Spectrum Disorder |
| Year used for citation | 2025 |
| Journal / conference | 2025 7th International Conference on Innovative Data Communication Technologies and Application (ICIDCA) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1443-1448 |
| DOI | 10.1109/ICIDCA66325.2025.11280424 |
| Verified DOI URL | [10.1109/ICIDCA66325.2025.11280424](https://doi.org/10.1109/ICIDCA66325.2025.11280424) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FICIDCA66325.2025.11280424) retrieved; identity cross-check against PDF |
| Research domain | Gamified conversational support for children with ASD |
| Study type | Prototype/interface demonstrations with small classification illustration |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Accessible personalized scenario practice and engagement for social/emotional communication (pp. 1-3).

### Motivation, objectives and research questions

Design and engagement objectives; formal clinical hypotheses NOT REPORTED.

### Proposed methodology / models

Authenticated child/caregiver profiles, scenario selection, rule/AI-guided dialogue, positive reinforcement, stars/badges/levels and progress tracking (pp. 3-5).

### System architecture

Login ->profile ->social scenario ->dialogue/response evaluation ->reward/dashboard; model named only as lightweight ML/NLP (pp. 1,3-5).

### Preprocessing and feature extraction

Dataset preparation, tokenization and explicit feature extraction are NOT REPORTED with reproducible detail.

### Dataset names, sizes and characteristics

No named training corpus, train/test item counts, participant cohort size or clinical recruitment protocol established in reviewed text. Figure10 illustrates emotion/greeting/request intent classes (p. 5).

### Training, validation and testing

Model family/version, hyperparameters, split and independent test protocol NOT REPORTED.

### Evaluation metrics

Confusion matrix plus qualitative accuracy/precision/recall/F1 graph; stars/levels/success are product indicators (pp. 5-6).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Classification accuracy | approached90% | 6 | Qualitative prose, not exact validated cohort endpoint |
| Greeting examples | 3 correct;1 classified as request | 5 | Tiny illustrative matrix; population accuracy not established |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors interpret scenario completion/rewards as engagement; screenshots demonstrate UI behavior rather than long-term benefit (pp. 4-6).

### Strengths - reviewer assessment

Child-facing accessibility, caregiver roles, scenario progression and rewards are explicit.

### Limitations and reporting issues - reviewer assessment

Reviewer: unspecified data/model/trial makes claims of reliable understanding and sustained engagement unsubstantiated. No inferable clinical efficacy. Extracted dashboard image visibly shows zero completed scenarios/zero success in one example; do not treat it as outcome data.

### Future work proposed by authors

Continued personalized inclusive support is discussed; a detailed independently testable future-study protocol is NOT REPORTED (p. 6).

## C. Relationship to the implemented SpeechAI project

Shares rewards/streaks/exercises with SpeechAI; SpeechAI does not implement ASD-specific scenarios, caregiver roles or validated child outcomes.

**Potential baseline (proposed, not implemented here):** Interface/engagement comparator using ethically designed age-appropriate study; not a numerical model baseline.

**Evidence needed before comparison:** Actual classifier/dataset, cohort/consent, rater labels, independent test and time-based participation outcomes.

**Review relevance:** Moderate for UI/gamification; weak quantitative evidence.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Gamified_Conversational_AI_Tool_for_Improving_Social_and_Emotional_Skills_in_Children_with_Autism_Spectrum_Disorder.pdf`; SHA-256 `b6a343a6ef234c61b91f27d4705d71c2f8cdd13a5aa63e6bd0d3eab33ca833a2`. [Page-numbered extraction](../extracted_text/PAPER_13.txt); [structured pages](../extracted_text/PAPER_13.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 7098 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 9447 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 3 | 8014 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 3111 | 5 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 4276 | 5 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 8826 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
