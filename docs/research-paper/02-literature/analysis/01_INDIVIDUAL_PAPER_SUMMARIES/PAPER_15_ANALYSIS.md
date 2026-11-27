> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_15: Phoneme based Kannada Speech Corpus for Automatic Speech Recognition System

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Phoneme_based_Kannada_Speech_Corpus_for_Automatic_Speech_Recognition_System.pdf` |
| Local PDF | [Open original](../../pdfs/Phoneme_based_Kannada_Speech_Corpus_for_Automatic_Speech_Recognition_System.pdf) |
| Local page count | 5 |
| Authors, all as recorded | Praveen N; Shashidhar Kini |
| Title | Phoneme based Kannada Speech Corpus for Automatic Speech Recognition System |
| Year used for citation | 2022 |
| Journal / conference | 2022 IEEE International Conference on Distributed Computing and Electrical Circuits and Electronics (ICDCECE) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-5 |
| DOI | 10.1109/ICDCECE53908.2022.9793010 |
| Verified DOI URL | [10.1109/ICDCECE53908.2022.9793010](https://doi.org/10.1109/ICDCECE53908.2022.9793010) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FICDCECE53908.2022.9793010) retrieved; identity cross-check against PDF |
| Research domain | Low-resource Kannada speech-corpus construction |
| Study type | Dataset/encoding method; no predictive benchmark |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Lack of standardized Kannada speech resources with text/phonetic/numeric representations (pp. 1-3).

### Motivation, objectives and research questions

Construct crowdsourced corpus suitable for future Kannada ASR; formal performance hypothesis NOT REPORTED.

### Proposed methodology / models

Website scrapes unique Kannada words using script regex; algorithms map characters, diacritics and consonants into phonetic/numeric codes; users record selected words (pp. 2-4).

### System architecture

Admin word source ->regex scraping/deduplication ->code mapping/database ->random word prompt ->participant recording with linked demographics (pp. 3-4).

### Preprocessing and feature extraction

Unicode-aware Kannada word filtering and explicit diacritic/consonant mapping; neural audio normalization pipeline NOT REPORTED.

### Dataset names, sizes and characteristics

An actively growing crowdsourced Kannada corpus; final speaker/recording/hour counts NOT REPORTED (pp. 3-4). Literature counts on p. 1 refer to other datasets.

### Training, validation and testing

No new trained ASR model or held-out predictive experiment reported; corpus intended for future training/testing (p. 4).

### Evaluation metrics

Examples of phonetic/code generation and recorded input; benchmark WER/accuracy NOT REPORTED.

### Author-reported numerical findings

No new numerical predictive benchmark was established. Dataset/model accuracy, cohort outcome and comparable effect sizes: **NOT REPORTED**.

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Contribution is a collection/representation pipeline, not demonstrated ASR improvement (pp. 3-4).

### Strengths - reviewer assessment

Explicit collection algorithms and linked symbolic/acoustic representation for an under-resourced language.

### Limitations and reporting issues - reviewer assessment

Reviewer: unknown corpus size, licenses, annotation QA and speaker coverage; storing names/demographics needs governance. Script encoding is not validated acoustic phoneme alignment.

### Future work proposed by authors

Corpus growth and Kannada ASR use (p. 4).

## C. Relationship to the implemented SpeechAI project

Useful future data-collection lessons; SpeechAI is English-configured and has no Kannada model/corpus ingestion.

**Potential baseline (proposed, not implemented here):** Not a current numerical baseline; a corpus-generation comparator if multilingual scope is implemented.

**Evidence needed before comparison:** Released version/counts/license, recording quality, label validation and an actual speaker-held-out ASR study.

**Review relevance:** Peripheral to current implementation; relevant future multilingual data.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Phoneme_based_Kannada_Speech_Corpus_for_Automatic_Speech_Recognition_System.pdf`; SHA-256 `9cbe79475f59c41917feef4d87369c8e8c37cf3a32fb03a8560b19644161eceb`. [Page-numbered extraction](../extracted_text/PAPER_15.txt); [structured pages](../extracted_text/PAPER_15.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 8690 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 4571 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 7435 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 5948 | 4 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 4814 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
