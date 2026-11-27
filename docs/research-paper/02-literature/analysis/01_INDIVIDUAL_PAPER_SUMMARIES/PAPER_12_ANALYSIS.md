> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_12: Enhancing Stuttering Detection and Classification Using Wav2Vec2.0

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Enhancing_Stuttering_Detection_and_Classification_Using_Wav2Vec2.0.pdf` |
| Local PDF | [Open original](../../pdfs/Enhancing_Stuttering_Detection_and_Classification_Using_Wav2Vec2.0.pdf) |
| Local page count | 5 |
| Authors, all as recorded | Madhurima Sen; Pradip K. Das |
| Title | Enhancing Stuttering Detection and Classification Using Wav2Vec2.0 |
| Year used for citation | 2024 |
| Journal / conference | 2024 4th International Conference on Artificial Intelligence and Signal Processing (AISP) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-5 |
| DOI | 10.1109/AISP61711.2024.10870651 |
| Verified DOI URL | [10.1109/AISP61711.2024.10870651](https://doi.org/10.1109/AISP61711.2024.10870651) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FAISP61711.2024.10870651) retrieved; identity cross-check against PDF |
| Research domain | Self-supervised speech representations for stuttering |
| Study type | Wav2Vec2 classification, splits and two-stage ablations |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Limited/imbalanced stuttering labels and speaker-dominated podcast partitions (pp. 1-2).

### Motivation, objectives and research questions

Which Wav2Vec2 variant/layer and classifier work best; does fluent-vs-stutter gating improve disfluency classification? (pp. 1-3).

### Proposed methodology / models

Mean temporal Wav2Vec2 embeddings with SVM/CNN/transformer; fine-tune base/large variants; compare one-stage with binary then multiclass detection (pp. 2-5).

### System architecture

Audio ->Wav2Vec2 intermediate embeddings or end-to-end fine-tuning ->binary gate ->five disfluency classes; fluent/no-stutter included in overall evaluation (pp. 2-5).

### Preprocessing and feature extraction

Three-second SEP clips; use recommended SEP-28k-E/T/D partitions; ambiguous labels removed after initial testing; FluencyBank external testing (pp. 2,5).

### Dataset names, sizes and characteristics

Around 28,000 SEP-28k clips annotated by three raters;4,144 FluencyBank clips described; class distributions differ by E/T/D splits (p. 2).

### Training, validation and testing

Transformer head 4 blocks/4 heads/headsize 256/MLP128/dropout.1; AdamLR.001 and early stopping; Wav2Vec2 feature extractor and transformers not frozen in fine-tuning (p. 3). Exact variant-specific hyperparameters partly referenced rather than reproduced.

### Evaluation metrics

F1, UAR, total accuracy and class recall, with per-split/per-method tables (pp. 3-5).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Reported average UAR increase | 1.81 percentage points as interpreted from percentage wording | 1 | Abstract, not universal per-split benefit |
| Reported best TA gain over baseline | 3.17 percentage points | 1 | Baseline/split compatibility must be preserved |
| E one-stage /method1 UAR | 60.88 /63.59 | 5 | Table V; same row family |
| E one-stage /method1 TA | 71.33 /71.52 | 5 | Table V; F1 and other splits do not all improve |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Two-stage method improves selected recall/UAR but can reduce other metrics; external FluencyBank results and speaker-split warnings are central (pp. 2,5).

### Strengths - reviewer assessment

Explicit leakage awareness, recommended corpus partitions, representation variants and cross-dataset evaluation.

### Limitations and reporting issues - reviewer assessment

Reviewer: ambiguous-sample removal affects coverage; classifier task differs from regression; gains depend on split/metric. Not all referenced baselines share the same partition protocol.

### Future work proposed by authors

Handle ambiguous labels, larger data and speaker-pattern analysis/personalization (p. 5).

## C. Relationship to the implemented SpeechAI project

Most direct pretrained-backbone precedent; SpeechAI also adapts Wav2Vec2 but predicts six mixed proxy targets via attention pooling and uses random row validation.

**Potential baseline (proposed, not implemented here):** Frozen Wav2Vec2 pooled embeddings+linear/SVM head and grouped fine-tuning; evaluate common event labels before comparing to this classifier.

**Evidence needed before comparison:** Exact weights/revisions, partition manifests, target mapping and matching event metrics; no inference from backbone similarity alone.

**Review relevance:** Very high for models and leakage protocol.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Enhancing_Stuttering_Detection_and_Classification_Using_Wav2Vec2.0.pdf`; SHA-256 `2ae6666dc08e98e9e77e6a4e3add7a42c187e37e2267b6a6007108b8045261d3`. [Page-numbered extraction](../extracted_text/PAPER_12.txt); [structured pages](../extracted_text/PAPER_12.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 7019 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 6557 | 2 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 8390 | 0 | TABLE_VISUAL_CHECK |
| 4 | 7637 | 3 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 11622 | 0 | TABLE_VISUAL_CHECK |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
