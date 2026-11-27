> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_03: AI-Driven Cross-Cultural Communication Enhancer for English Learners: Bridging Language and Cultural Understanding

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `AI-Driven_Cross-Cultural_Communication_Enhancer_for_English_Learners_Bridging_Language_and_Cultural_Understanding.pdf` |
| Local PDF | [Open original](../../pdfs/AI-Driven_Cross-Cultural_Communication_Enhancer_for_English_Learners_Bridging_Language_and_Cultural_Understanding.pdf) |
| Local page count | 5 |
| Authors, all as recorded | M. Sarada Devi; Bhuvaneswari Pagidipati; K. Chandra Sekhar; P. Kavitha; K.R. Praneeth; Fredrick Ruban Alphonse |
| Title | AI-Driven Cross-Cultural Communication Enhancer for English Learners: Bridging Language and Cultural Understanding |
| Year used for citation | 2024 |
| Journal / conference | 2024 4th International Conference on Innovative Sustainable Computational Technologies (CISCT) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-6 |
| DOI | 10.1109/CISCT62494.2024.11134221 |
| Verified DOI URL | [10.1109/CISCT62494.2024.11134221](https://doi.org/10.1109/CISCT62494.2024.11134221) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FCISCT62494.2024.11134221) retrieved; identity cross-check against PDF |
| Research domain | Cross-cultural English learning and graph neural networks |
| Study type | GNN framework with reported classification results |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. Crossref pagination 1-6 conflicts with the five-page local file; the file may be incomplete or pagination metadata may differ. Body content was extracted; completeness beyond local pages is NOT VERIFIED. |

## B. Research content and critical analysis

### Research problem

Model relationships between linguistic expressions and cultural context to guide English learners (pp. 1-3).

### Motivation, objectives and research questions

Cross-cultural feedback objectives; formal testable cultural-competence hypotheses NOT REPORTED.

### Proposed methodology / models

Graph nodes represent words/phrases/cultural references and edges their relationships; GNN contextualizes recommendations and scenario practice (p. 3).

### System architecture

Speech Accent Archive input -> cleaned text/speech features and normalized graph nodes -> GNN -> context-sensitive feedback and scenario activities (pp. 2-4).

### Preprocessing and feature extraction

Punctuation/stopword cleanup, Word2Vec or BERT embeddings, spectrogram/phoneme representation, missing-data imputation and min-max normalization described (p. 3); exact variant selection unspecified.

### Dataset names, sizes and characteristics

Kaggle Speech Accent Archive cited. Selected sample count, cultural annotation protocol, graph statistics and label definitions NOT REPORTED (p. 3).

### Training, validation and testing

Python execution and training/testing curves reported; GNN layer specification, split groups, seed and optimizer NOT REPORTED with reproducible detail (pp. 3-4).

### Evaluation metrics

Accuracy, precision, recall, F1 and training/testing loss (p. 4).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Proposed GNN accuracy / precision / recall / F1 | 95.1% / 94.4% / 91.8% / 92.5% | 4 | Table I; target/split not adequately specified |
| Training/testing loss | 0.2% as written | 4 | Loss units/definition unclear |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors claim GNN improves context understanding; classification accuracy alone does not establish improved intercultural competence.

### Strengths - reviewer assessment

Makes cultural/task context explicit; relates language and nonverbal communication.

### Limitations and reporting issues - reviewer assessment

Reviewer: task/labels, graph construction and comparable baselines unclear. Table I DT/RF/GBC/SVM values cite reference [5], a movie-review classification paper, so a same-task comparison is not established. Local PDF has five pages while Crossref lists 1-6.

### Future work proposed by authors

Broader cultural data, tone/gesture/body language, adaptive learning and teacher-mediated practical evaluation (p. 5).

## C. Relationship to the implemented SpeechAI project

Supports questioning universal pace/gaze thresholds; SpeechAI implements no GNN or cultural annotation/inference.

**Potential baseline (proposed, not implemented here):** Conceptual contextual-feedback comparator only; numerical comparison is not justified.

**Evidence needed before comparison:** Direct cultural annotations and independent user outcomes, shared task/labels/splits and baseline reruns.

**Review relevance:** Contextual; high caution for benchmark use.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `AI-Driven_Cross-Cultural_Communication_Enhancer_for_English_Learners_Bridging_Language_and_Cultural_Understanding.pdf`; SHA-256 `b953a60867adaef6faa3f1fdea9f8e9f385756c73c0e79b9310d608c1078bd4b`. [Page-numbered extraction](../extracted_text/PAPER_03.txt); [structured pages](../extracted_text/PAPER_03.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 8718 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 9406 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 3 | 9587 | 8 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 5722 | 4 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 8832 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
