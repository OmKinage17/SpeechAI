> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_05: Boli: A dataset for understanding stuttering experience and analyzing stuttered speech

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Boli_A_dataset_for_understanding_stuttering_experience_and_analyzing_stuttered_speech.pdf` |
| Local PDF | [Open original](../../pdfs/Boli_A_dataset_for_understanding_stuttering_experience_and_analyzing_stuttered_speech.pdf) |
| Local page count | 4 |
| Authors, all as recorded | Ashita Batra; Mannas Narang; Neeraj Kumar Sharma; Pradip K. Das |
| Title | Boli: A dataset for understanding stuttering experience and analyzing stuttered speech |
| Year used for citation | 2025 |
| Journal / conference | ICASSP 2025 - 2025 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-4 |
| DOI | 10.1109/ICASSP49660.2025.10888349 |
| Verified DOI URL | [10.1109/ICASSP49660.2025.10888349](https://doi.org/10.1109/ICASSP49660.2025.10888349) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FICASSP49660.2025.10888349) retrieved; identity cross-check against PDF |
| Research domain | Indian multilingual stuttered speech data and cross-corpus evaluation |
| Study type | Dataset contribution with technical validation |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Need word/timestamp annotations, multilingual Indian data and participant experiences beyond imbalanced existing corpora (pp. 1-3).

### Motivation, objectives and research questions

Dataset construction and technical validation objectives; no formal superiority hypothesis; authors explicitly do not aim for state-of-the-art classification (p. 3).

### Proposed methodology / models

Crowdsourced demographic/questionnaire data, Rainbow Passage reading and image-description speech; manual word/timestamp labels for five stutter types; train on SEP-28k, test English Boli using MFCC classifiers and assess ASR (pp. 1-4).

### System architecture

Collection website -> consent/data tasks as described -> manual curation/annotation -> MFCC RF/SVM/LSTM/BiLSTM comparison plus Wav2Vec2/Whisper ASR (pp. 1-3).

### Preprocessing and feature extraction

16 kHz audio; 13-dimensional mean MFCC, 25 ms window/10 ms hop; approximately five-second classification items and hybrid over/undersampling before training (p. 3).

### Dataset names, sizes and characteristics

67 participants collected; 28 retained with observed stutter (25 male/3 female); English plus Hindi(22), Telugu(2), Bengali(2), Marathi(1), Assamese(1). Table II gives 2.5 hours, text p. 3 says about 2.8 hours; resolve versions before reuse. Five event totals 140 SR,70 block,41 prolongation,21 WR,8 interjection (pp. 2-3).

### Training, validation and testing

SEP-28k training and English-only Boli testing; balanced vs imbalanced source training. Exact hyperparameter/speaker grouping and balancing implementation need replication (pp. 3-4).

### Evaluation metrics

Per-type and average F1; concatenated and speaker-wise WER; read/spontaneous event rates (pp. 2,4).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| RF average F1 balanced / imbalanced | 0.87 / 0.71 | 4 | Table V; train SEP-28k, test English Boli |
| SVM / LSTM / BiLSTM balanced average F1 | 0.65 / 0.58 / 0.61 | 4 | Table V; same stated setting |
| Whisper concatenated / speaker-wise WER | 4.55% / 21.27% | 4 | Table VI; aggregation changes result |
| Wav2Vec2 concatenated / speaker-wise WER | 29.22% / 55.81% | 4 | Table VI; exact model configuration requires checking |
| Read / spontaneous stutters per minute | 6.76 / 2.02 | 2 | Table IV; descriptive task difference, not intervention effect |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Cross-corpus evaluation and aggregation reveal meaningful task/speaker effects; dataset supplies lived-experience context in addition to labels.

### Strengths - reviewer assessment

Explicit cross-dataset test, word timestamps, multilingual context and participant questionnaire; reports balancing/aggregation distinctions.

### Limitations and reporting issues - reviewer assessment

Small curated subset and uneven languages/gender; 2.5-vs-2.8-hour discrepancy; model versions and rater-reliability details require checking. English technical evaluation is not evidence for all listed languages.

### Future work proposed by authors

Expand dataset and multilingual ASR utility (p. 4).

## C. Relationship to the implemented SpeechAI project

Strong candidate external evaluation for SpeechAI English/Indian-accent speech, provided access/license/label alignment are verified. SpeechAI corpus mapping currently uses proxy counts and has no Boli evaluation.

**Potential baseline (proposed, not implemented here):** RF with 13-MFCC features and Whisper/Wav2Vec2 transcription under identical references; reproduce speaker-wise as well as pooled WER.

**Evidence needed before comparison:** Current dataset version/rights, speaker-separated test, annotation agreement, model sizes and matched aggregation.

**Review relevance:** Very high: dataset/evaluation design.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Boli_A_dataset_for_understanding_stuttering_experience_and_analyzing_stuttered_speech.pdf`; SHA-256 `8eafef83c82faa4b707a7e0189da7e8d9af3e823128c568cf366af6c59d6e296`. [Page-numbered extraction](../extracted_text/PAPER_05.txt); [structured pages](../extracted_text/PAPER_05.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 7430 | 0 | TABLE_VISUAL_CHECK |
| 2 | 6480 | 6 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 8222 | 0 | TABLE_VISUAL_CHECK |
| 4 | 10409 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
