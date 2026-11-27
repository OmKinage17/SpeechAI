> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_23: Virtual Communication Partner for English Learning Based on Speech Recognition

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Virtual_Communication_Partner_for_English_Learning_Based_on_Speech_Recognition.pdf` |
| Local PDF | [Open original](../../pdfs/Virtual_Communication_Partner_for_English_Learning_Based_on_Speech_Recognition.pdf) |
| Local page count | 4 |
| Authors, all as recorded | Wang Xiaoyu |
| Title | Virtual Communication Partner for English Learning Based on Speech Recognition |
| Year used for citation | 2024 |
| Journal / conference | 2024 IEEE 7th Eurasian Conference on Educational Innovation (ECEI) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 365-368 |
| DOI | 10.1109/ECEI60433.2024.10510812 |
| Verified DOI URL | [10.1109/ECEI60433.2024.10510812](https://doi.org/10.1109/ECEI60433.2024.10510812) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FECEI60433.2024.10510812) retrieved; identity cross-check against PDF |
| Research domain | English learning and virtual conversation |
| Study type | ASR learning framework and class-level usage study |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Integrate pronunciation, grammar, vocabulary, dialogue and progress support for non-specialist English learners(pp. 1-3).

### Motivation, objectives and research questions

Whether virtual conversation helps learning; formal hypotheses/randomized assignment NOT REPORTED.

### Proposed methodology / models

ASR/acoustic and n-gram/deep language-model components, intent/entity analysis, context/dialogue management, TTS and school-platform integration(pp. 1-3).

### System architecture

Speech input ->recognition/NLP ->context/intent ->dialogue/synthesis ->feedback and integrated academic profile/progress(pp. 1-3).

### Preprocessing and feature extraction

Acoustic feature representation and language probabilities described generically; exact ASR/NLP models, features and versions NOT REPORTED.

### Dataset names, sizes and characteristics

Two classes of 47 students each at F university in China; September-December2023usage study; experimental use averages35 min/day(p. 3). Training corpus and separate recognition-test size NOT REPORTED.

### Training, validation and testing

No reproducible neural architecture/training schedule; education usage/evaluation rather than transparent model benchmark.

### Evaluation metrics

ASR/entity/intent accuracy, synthesis satisfaction, exam performance and usage; denominators/metric protocols incomplete(pp. 2-3).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Recognition /entity /intent accuracy | 90% or higher /85% /80% | 2 | Author assertions without fully specified benchmark |
| Synthesis satisfaction | 85% | 2 | Subjective evaluation cohort/rubric unclear |
| Learners and usage | 47 per class;35 min/day experimental average | 3 | Study descriptors, not controlled effect size |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors report improved exam performance; exact exam gain and statistical effect are graph-based/unresolved and should not be inferred from figures without verification(pp. 3-4).

### Strengths - reviewer assessment

Broad language-learning workflow and explicit usage duration/cohort setting.

### Limitations and reporting issues - reviewer assessment

Reviewer:proprietary/unspecified model details, nontransparent task denominators, class-level confounding and no reliable numerical intervention effect. References contain unusual unrelated/bibliographic text needing audit; do not copy their reference list wholesale.

### Future work proposed by authors

Improve form/content and incorporate better/new speech-recognition technologies(p. 4).

## C. Relationship to the implemented SpeechAI project

Shares practice, TTS/progress architecture; SpeechAI has no school-system integration or verified grammar/vocabulary inference.

**Potential baseline (proposed, not implemented here):** Human-rated task-matched pronunciation/dialogue practice vs static exercises; not directly comparable to SpeechAI fluency composite.

**Evidence needed before comparison:** Raw pre/post data, allocation, rater protocol, exact models, reproducible corpus and chart verification.

**Review relevance:** Moderate conceptual relevance; weak numerical comparator.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Virtual_Communication_Partner_for_English_Learning_Based_on_Speech_Recognition.pdf`; SHA-256 `b98a4f0912bd230d538eda1c33743288230db7d158b03a25087f8d3dd5370aa2`. [Page-numbered extraction](../extracted_text/PAPER_23.txt); [structured pages](../extracted_text/PAPER_23.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 6551 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 2 | 8507 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 5682 | 3 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 3870 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
