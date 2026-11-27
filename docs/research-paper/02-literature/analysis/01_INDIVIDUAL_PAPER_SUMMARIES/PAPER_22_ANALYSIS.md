> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_22: The Detection of Dysarthria Severity Levels Using AI Models: A Review

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `The_Detection_of_Dysarthria_Severity_Levels_Using_AI_Models_A_Review.pdf` |
| Local PDF | [Open original](../../pdfs/The_Detection_of_Dysarthria_Severity_Levels_Using_AI_Models_A_Review.pdf) |
| Local page count | 16 |
| Authors, all as recorded | Afnan Al-Ali; Somaya Al-Maadeed; Moutaz Saleh; Rani Chinnappa Naidu; Zachariah C. Alex; Prakash Ramachandran; Rajeev Khoodeeram; Rajesh Kumar M |
| Title | The Detection of Dysarthria Severity Levels Using AI Models: A Review |
| Year used for citation | 2024 |
| Journal / conference | IEEE Access |
| Publisher | Institute of Electrical and Electronics Engineers (IEEE) |
| Volume / issue | 12 / NOT REPORTED |
| Published page range | 48223-48238 |
| DOI | 10.1109/ACCESS.2024.3382574 |
| Verified DOI URL | [10.1109/ACCESS.2024.3382574](https://doi.org/10.1109/ACCESS.2024.3382574) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FACCESS.2024.3382574) retrieved; identity cross-check against PDF |
| Research domain | Clinical dysarthria severity assessment |
| Study type | Systematic review; secondary study-level evidence |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Assess valid severity/intelligibility features and AI techniques beyond subjective clinical variability(pp. 1-2).

### Motivation, objectives and research questions

Which feature sets work across severity levels, and which AI methods balance accurate classification and training efficiency?(p. 2).

### Proposed methodology / models

Database/grey-literature search, screening and taxonomy of clinical vs ML severity assessment; compares audio, image, video and text features(pp. 2-11).

### System architecture

Review structure:data/severity labels ->features ->classifiers ->accuracy/limitations; no new trained diagnostic model.

### Preprocessing and feature extraction

Reviews MFCC, prosody, formants, spectrogram/image and linguistic representations; SVM/RF/ANN/CNN/LSTM/ResNet and others are reviewed techniques(pp. 4-10).

### Dataset names, sizes and characteristics

978identified publications,733after duplicates,44included severity/intelligibility articles; UA-Speech/TORGO and other condition corpora discussed; each has distinct patients/labels(pp. 2,6-10).

### Training, validation and testing

No unified training/testing experiment; protocols belong to reviewed studies. Study-specific numbers require original primary sources.

### Evaluation metrics

Severity/intelligibility labels, classification accuracy and computational concerns; not a meta-analytic shared benchmark(pp. 6-11).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Included evidence | 44 articles | 2 | Review count, not patient cohort |
| Reviewed audio /image accuracy ranges | 40.41-95.80% /72-99.20% | 11 | Secondary heterogeneous study ranges; not proof image features superior |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Mild-severity detection, interpretability, small datasets, inter-subject/gender/language bias and runtime limit generalization(pp. 11-12).

### Strengths - reviewer assessment

Explicit clinical construct definition, search counts and feature/modality limitations; separates severity from binary detection.

### Limitations and reporting issues - reviewer assessment

Reviewer:heterogeneous corpora/features/labels prevent ranking; review percentages are secondary evidence; not a source for SpeechAI clinical ground truth.

### Future work proposed by authors

Gender-agnostic/language-neutral models, more diverse robust datasets and efficient multimodal assessment(pp. 11-12).

## C. Relationship to the implemented SpeechAI project

Clarifies why SpeechAI clarity/WER/repetition proxies do not constitute dysarthria severity or validated clinical assessment.

**Potential baseline (proposed, not implemented here):** Use review to identify original UA-Speech/TORGO methods only if SpeechAI gains a properly annotated severity task.

**Evidence needed before comparison:** Clinical labels, primary-source study details, disorder-specific validation and speaker/domain controls.

**Review relevance:** High for construct/background; peripheral numeric baseline.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `The_Detection_of_Dysarthria_Severity_Levels_Using_AI_Models_A_Review.pdf`; SHA-256 `5087d6bf40ef9fab4cca2059d880199aed9c4be34acc3fe35202d76a8d259f65`. [Page-numbered extraction](../extracted_text/PAPER_22.txt); [structured pages](../extracted_text/PAPER_22.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 5266 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 2 | 8261 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 7949 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 5399 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 7997 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 8583 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 7 | 1178 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 8 | 8370 | 2 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 9 | 8160 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 10 | 4868 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 11 | 8219 | 3 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 12 | 9382 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 13 | 13363 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 14 | 13838 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 15 | 12290 | 4 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 16 | 5464 | 3 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
