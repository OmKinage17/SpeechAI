> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_17: Simplifying Techniques For Speech Therapy With Cutting-Edge Application

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Simplifying_Techniques_For_Speech_Therapy_With_Cutting-Edge_Application.pdf` |
| Local PDF | [Open original](../../pdfs/Simplifying_Techniques_For_Speech_Therapy_With_Cutting-Edge_Application.pdf) |
| Local page count | 7 |
| Authors, all as recorded | M. Sree Sai Bandhavi; Y. Gireesha; A. Navya Sree; Y. Bhavya Sree; Bala Gangadhara Gutam |
| Title | Simplifying Techniques For Speech Therapy With Cutting-Edge Application |
| Year used for citation | 2025 |
| Journal / conference | 2025 3rd International Conference on Advancements in Electrical, Electronics, Communication, Computing and Automation (ICAECA) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-7 |
| DOI | 10.1109/ICAECA63854.2025.11012593 |
| Verified DOI URL | [10.1109/ICAECA63854.2025.11012593](https://doi.org/10.1109/ICAECA63854.2025.11012593) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FICAECA63854.2025.11012593) retrieved; identity cross-check against PDF |
| Research domain | Broad speech-disorder classification and therapy application |
| Study type | CNN-BiLSTM system with reported accuracy/time table |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Accessible automated speech assessment, therapy exercises and progress monitoring (pp. 1-3).

### Motivation, objectives and research questions

Diagnostic/therapy objectives; independently specified hypotheses NOT REPORTED.

### Proposed methodology / models

MFCC CNN-BiLSTM disorder classification and personalized/gamified therapy interfaces (pp. 3-5).

### System architecture

Speech input ->feature extraction ->CNN-BiLSTM class ->treatment/exercise feedback and progress UI (pp. 3-4).

### Preprocessing and feature extraction

MFCC features and acoustic processing described; complete segmentation/normalization/labeling details NOT REPORTED (pp. 3-4).

### Dataset names, sizes and characteristics

No reproducibly identified named dataset, cohort/sample counts or clinical ground-truth protocol in the inspected methods/results (pp. 3-5).

### Training, validation and testing

CNN-BiLSTM training mentioned; exact layers, hyperparameters, splits, hardware and statistical uncertainty NOT REPORTED.

### Evaluation metrics

Disorder-specific accuracy and processing seconds (p. 5).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Stuttering | 94.2% accuracy;1.5s | 5 | Author-reported; undefined test cohort |
| Articulation /speech delay | 91.5%;1.8s /92.3%;1.7s | 5 | Author-reported; not comparable to ASR WER |
| Apraxia /aphonia | 90.8%;1.9s /89.6%;2.0s | 5 | Author-reported |
| Dysarthria | 93.0%;1.6s | 5 | Prose result; table shown omits this row |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors claim broad diagnostic usefulness; no clear evaluation denominator or clinical protocol supports treating those claims as established efficacy.

### Strengths - reviewer assessment

Connects classification with actionable app workflow and explicitly reports seconds as well as accuracy.

### Limitations and reporting issues - reviewer assessment

Reviewer: source claims zero latency while reporting1.5-2.0s; clinical categories/tasks/data undefined; app screenshots are not independent diagnostic validation.

### Future work proposed by authors

Better models, expanded functionality and deeper analysis discussed (p. 6); no controlled clinical protocol supplied.

## C. Relationship to the implemented SpeechAI project

Similar practice/history architecture but SpeechAI has no validated apraxia/aphonia/dysarthria classifier. Must not borrow this paper diagnostic scope.

**Potential baseline (proposed, not implemented here):** Not usable as numerical benchmark until data/labels/protocol recovered; conceptual system comparator.

**Evidence needed before comparison:** Clinical reference standards, cohort identity, ethics, independent split, definition of accuracy and timing hardware.

**Review relevance:** Relevant scope comparator; weak reproducibility.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Simplifying_Techniques_For_Speech_Therapy_With_Cutting-Edge_Application.pdf`; SHA-256 `e44a412831be9026aa76be4b359968f4dfcee350b97b9fd2c9ea2ed2894b96b9`. [Page-numbered extraction](../extracted_text/PAPER_17.txt); [structured pages](../extracted_text/PAPER_17.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 5281 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 2 | 7143 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 5578 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 6907 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 3888 | 3 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 7413 | 4 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 7 | 8791 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
