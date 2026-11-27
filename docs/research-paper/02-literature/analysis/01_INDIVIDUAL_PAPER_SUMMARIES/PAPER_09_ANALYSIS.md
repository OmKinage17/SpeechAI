> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_09: Dysfluency Classification in Stuttered Speech Using Deep Learning for Real-Time Applications

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Dysfluency_Classification_in_Stuttered_Speech_Using_Deep_Learning_for_Real-Time_Applications.pdf` |
| Local PDF | [Open original](../../pdfs/Dysfluency_Classification_in_Stuttered_Speech_Using_Deep_Learning_for_Real-Time_Applications.pdf) |
| Local page count | 5 |
| Authors, all as recorded | Melanie Jouaiti; Kerstin Dautenhahn |
| Title | Dysfluency Classification in Stuttered Speech Using Deep Learning for Real-Time Applications |
| Year used for citation | 2022 |
| Journal / conference | ICASSP 2022 - 2022 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 6482-6486 |
| DOI | 10.1109/ICASSP43922.2022.9746638 |
| Verified DOI URL | [10.1109/ICASSP43922.2022.9746638](https://doi.org/10.1109/ICASSP43922.2022.9746638) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FICASSP43922.2022.9746638) retrieved; identity cross-check against PDF |
| Research domain | Stuttering event detection and real-time acoustic inference |
| Study type | Primary BiLSTM feature and runtime experiment |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Combine temporal/acoustic evidence with low false-positive rate and measurable inference cost (pp. 1-3).

### Motivation, objectives and research questions

Evaluate MFCC, phoneme posteriors and their combination for binary and four-type detection; not a formal preregistration.

### Proposed methodology / models

BiLSTM branches for MFCC, phonological posterior features and encoded phoneme strings; concatenate dense outputs for binary or five-class prediction (pp. 2-3).

### System architecture

3-second audio ->8kHz resampling ->MFCC/phoneme probabilities and embeddings ->128-unit branches ->dense/dropout ->binary or fluent+four-type output (p. 2).

### Preprocessing and feature extraction

20x47 MFCC and 18x299 class-probability arrays with phoneme estimates; Spanish-trained phonological tool used for English; remove unsure labels and oversample UCLASS dysfluent items (p. 2).

### Dataset names, sizes and characteristics

25 annotated UCLASS recordings used;4,144 annotated FluencyBank clips and 28,177 SEP-28K clips before unsure filtering. Block class excluded to align annotations (p. 2).

### Training, validation and testing

Random clip10-fold CV; Adam1e-4, batch 32, dropout.5, early-stopping patience15; mixed-corpus experiments70/20/10 random. Binary custom loss1-(.85specificity+.15recall) (p. 3).

### Evaluation metrics

Accuracy, recall, F1, specificity, feature/inference milliseconds. Printed accuracy formula TP/(TP+TN) on p. 3 is nonstandard and needs clarification.

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| FluencyBank MFCC binary accuracy / F1 | 88.3% / 88.0% | 3-4 | Tables1-2 |
| SEP-28K+FluencyBank binary accuracy / F1 | 96.1% / 95.9% | 4 | Table 4; random mixture split, not external held-out corpus |
| Combined-feature CPU inference for 3s clip | 30 ms | 4 | i7-11700, average1000 trials; excludes feature cost |
| MFCC / phoneme extraction | 3 ms /153 ms | 4 | Authors estimate total near200 ms;3-second observation context remains |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Feature combinations and corpus mixtures help some endpoints but not uniformly; authors call for real-life generalization and recognize class imbalance (pp. 3-4).

### Strengths - reviewer assessment

Detailed feature dimensions, false-positive objective, ablations and hardware-specific timing.

### Limitations and reporting issues - reviewer assessment

Clip-random CV/mixture testing is not speaker-independent external validation; accuracy formula and some table/prose F1 values conflict. BiLSTM and three-second windows are not zero-lookahead streaming.

### Future work proposed by authors

Real-life testing of feasibility/generalization (p. 4).

## C. Relationship to the implemented SpeechAI project

Useful acoustic detector and latency baseline; SpeechAI currently rule-detects events and lacks equivalent measured latency.

**Potential baseline (proposed, not implemented here):** MFCC-only and combined-phoneme BiLSTM with speaker-aware split and full feature/inference timing.

**Evidence needed before comparison:** Correct metric definitions, matched labels/blocks policy, independent speakers and end-to-end timing.

**Review relevance:** Very high; rotated text recovered by plain extraction.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Dysfluency_Classification_in_Stuttered_Speech_Using_Deep_Learning_for_Real-Time_Applications.pdf`; SHA-256 `4d54347ba4093f181c44a513f60546a33573a7d5a1f736dbe6306858df8e59e3`. [Page-numbered extraction](../extracted_text/PAPER_09.txt); [structured pages](../extracted_text/PAPER_09.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 4895 | 0 | LAYOUT_DROPPED_TEXT_PLAIN_RECOVERED |
| 2 | 3981 | 1 | LAYOUT_DROPPED_TEXT_PLAIN_RECOVERED; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 4102 | 2 | LAYOUT_DROPPED_TEXT_PLAIN_RECOVERED; TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 3675 | 1 | LAYOUT_DROPPED_TEXT_PLAIN_RECOVERED; TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 4678 | 0 | LAYOUT_DROPPED_TEXT_PLAIN_RECOVERED |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
