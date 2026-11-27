> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_20: StutterAI: Virtual Assistant for Stutter Detection and Analysis Through Machine Learning and Natural Language Processing Approaches

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `StutterAI_Virtual_Assistant_for_Stutter_Detection_and_Analysis_Through_Machine_Learning_and_Natural_Language_Processing_Approaches.pdf` |
| Local PDF | [Open original](../../pdfs/StutterAI_Virtual_Assistant_for_Stutter_Detection_and_Analysis_Through_Machine_Learning_and_Natural_Language_Processing_Approaches.pdf) |
| Local page count | 6 |
| Authors, all as recorded | B.A.T.P. Benthota Arachchi; J.M.I.P. Sanjeewa; H.M.A.H. Wijesooriya; M.C. Chandrasena; Jenny Kishara; Thamali Kelegama; V.M. Rajapakse |
| Title | StutterAI: Virtual Assistant for Stutter Detection and Analysis Through Machine Learning and Natural Language Processing Approaches |
| Year used for citation | 2023 |
| Journal / conference | 2023 5th International Conference on Advancements in Computing (ICAC) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 525-530 |
| DOI | 10.1109/ICAC60630.2023.10417150 |
| Verified DOI URL | [10.1109/ICAC60630.2023.10417150](https://doi.org/10.1109/ICAC60630.2023.10417150) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FICAC60630.2023.10417150) retrieved; identity cross-check against PDF |
| Research domain | Stutter assistant, acoustic classification and therapy recommendations |
| Study type | Integrated CNN/NLP system with modest reported detector results |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Detect stuttering type/location/severity and provide personalized practice (pp. 1,4-6).

### Motivation, objectives and research questions

System objectives rather than formal controlled therapy hypothesis.

### Proposed methodology / models

Google Voice Recognition adaptation, MFCC/Tonnetz/Mel/Chroma, CNN models, transcript comparisons and Wav2Vec2-related word/syllable analysis; severity/exercise workflow (pp. 4-5).

### System architecture

Voice chatbot ->transcription/time offsets/acoustic features ->stutter presence and type models ->frequency/severity ->exercise recommendation and profile (pp. 4-5).

### Preprocessing and feature extraction

Feature extraction and audio segmentation with transcript offsets; word frequency boost adaptation; exact feature configuration requires clarification (p. 4).

### Dataset names, sizes and characteristics

LibriStutter20 h source description, UCLASS128 speakers with 104 train/12 val/12 test reported, SEParound28k plus FluencyBankaround4k described; which corpus supports each reported result is not fully reconciled(pp. 4-6).

### Training, validation and testing

Five CNNs stated(one presence+four types), but results list repetition/prolongation/blocks/status; full architecture/hyperparameters and corpus-role consistency need verification.

### Evaluation metrics

Accuracy, precision, recall, F1; event/word severity percentage and SSI-4 table (pp. 5-6).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Repetition accuracy /F1 | 0.48 /0.48 | 6 | Table IV |
| Prolongation accuracy /F1 | 0.54 /0.49 | 6 | Table IV |
| Blocks accuracy /F1 | 0.55 /0.48 | 6 | Table IV |
| Status accuracy /F1 | 0.63 /0.63 | 6 | Table IV |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Reported type classifiers are modest despite broad assistant claims; therapy recommendations are not a demonstrated controlled intervention.

### Strengths - reviewer assessment

Reports weak results and speaker counts; integrates feedback/profile rather than claiming classification alone solves practice.

### Limitations and reporting issues - reviewer assessment

Reviewer:corpus mixing/selected training details unclear; simple stutters/words ratio cannot be assumed equivalent to full clinical SSI-4; four-type-versus-three-results discrepancy. Upstream corpus figures must not be adopted without verifying source/version.

### Future work proposed by authors

Continued personalized progress and therapy improvement are discussed; validated prospective study protocol NOT REPORTED (pp. 5-6).

## C. Relationship to the implemented SpeechAI project

Closest stutter-assistant comparison for SpeechAI exercise/report functions. SpeechAI proxy regression/rules do not implement these CNN/SSI clinical workflows.

**Potential baseline (proposed, not implemented here):** After protocol clarification, shared stutter-event presence/type task; independent human rubric for feedback.

**Evidence needed before comparison:** Exact data splits and feature models, event-level labels, clinical severity validation and matched task before comparing scores.

**Review relevance:** High system relevance; limited numerical comparability.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `StutterAI_Virtual_Assistant_for_Stutter_Detection_and_Analysis_Through_Machine_Learning_and_Natural_Language_Processing_Approaches.pdf`; SHA-256 `a6457c6fd16da32227085d7facc24c8ce091c0d0d351ee78474edd71e9c997a8`. [Page-numbered extraction](../extracted_text/PAPER_20.txt); [structured pages](../extracted_text/PAPER_20.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 6446 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 8547 | 0 | TABLE_VISUAL_CHECK |
| 3 | 8129 | 0 | TABLE_VISUAL_CHECK |
| 4 | 7965 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 6408 | 3 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 11175 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
