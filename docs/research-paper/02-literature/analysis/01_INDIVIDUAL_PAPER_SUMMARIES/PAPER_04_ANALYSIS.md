> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_04: Artificial Intelligence for Speech Classification and Enhancement of Speech and Language Disorders: Techniques, Applications, and Future Directions

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `Artificial_Intelligence_for_Speech_Classification_and_Enhancement_of_Speech_and_Language_Disorders_Techniques_Applications_and_Future_Directions.pdf` |
| Local PDF | [Open original](../../pdfs/Artificial_Intelligence_for_Speech_Classification_and_Enhancement_of_Speech_and_Language_Disorders_Techniques_Applications_and_Future_Directions.pdf) |
| Local page count | 24 |
| Authors, all as recorded | M. S. Remya; Raghu Raman; Ravi Sankaran; Vinod Namboodiri; Prema Nedungadi |
| Title | Artificial Intelligence for Speech Classification and Enhancement of Speech and Language Disorders: Techniques, Applications, and Future Directions |
| Year used for citation | 2025 |
| Journal / conference | IEEE Access |
| Publisher | Institute of Electrical and Electronics Engineers (IEEE) |
| Volume / issue | 13 / NOT REPORTED |
| Published page range | 177136-177159 |
| DOI | 10.1109/ACCESS.2025.3620114 |
| Verified DOI URL | [10.1109/ACCESS.2025.3620114](https://doi.org/10.1109/ACCESS.2025.3620114) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FACCESS.2025.3620114) retrieved; identity cross-check against PDF |
| Research domain | AI for speech/language disorder classification and enhancement |
| Study type | Systematic literature review; secondary evidence |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Fragmented evidence across disorders, datasets, features and deployment prevents generalizable clinical translation (pp. 1-7).

### Motivation, objectives and research questions

Five review questions cover disorders, corpora, features/methods, applications/challenges and enhancement (pp. 3, 7).

### Proposed methodology / models

PRISMA-style search/screening of Scopus, Web of Science and PubMed; taxonomy spanning 16 disorders, traditional ML, deep/hybrid/multimodal models and enhancement (pp. 6-18).

### System architecture

Review taxonomy: data acquisition -> acoustic/prosodic/linguistic feature extraction/selection -> classification/enhancement; not a newly trained system (pp. 6-7).

### Preprocessing and feature extraction

Surveys MFCC, STFT/Mel, OpenSMILE, prosody, linguistic embeddings, feature selection/reduction and noise/enhancement approaches; these belong to reviewed studies (pp. 10-14).

### Dataset names, sizes and characteristics

2,360 identified records; 2,324 after deduplication; 295 full-text candidates; 14 unavailable; 281 read; 50 excluded; 231 included from 2007-2024 (p. 7).

### Training, validation and testing

No single new model training/test protocol; individual study protocols vary. Some detailed corpus/model tables are in supplementary material not supplied.

### Evaluation metrics

Discusses accuracy/F1/recall, WER, MAE/RMSE, UAR, intelligibility/enhancement and computational feasibility; not pooled comparable endpoints (pp. 12-17).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Included literature | 231 studies; 16 disorders | 1,7-8 | Review counts, not training data or new model accuracy |
| Parkinson/dysarthria/voice disorder share | 77.5% | 8 | Review distribution, not population prevalence |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Dataset imbalance/diversity, explainability, longitudinal adaptation, cross-cultural generalization, ethics and realistic deployment are recurring review gaps (pp. 14-19).

### Strengths - reviewer assessment

Broad structured evidence map and explicit screening counts; distinguishes enhancement as complementary to classification.

### Limitations and reporting issues - reviewer assessment

Secondary evidence; no pooled causal superiority or single benchmark. English/journal restrictions and unavailable papers limit coverage; cited primary studies and missing supplements need checking before numerical reuse.

### Future work proposed by authors

Longitudinal inclusive corpora, multimodal fusion, interpretable/ethical models, privacy, adaptive systems and prospective real-world validation (pp. 16-19).

## C. Relationship to the implemented SpeechAI project

Directly supports evaluating SpeechAI proxy constructs, domain generalization, data provenance and clinical limitations. Does not validate SpeechAI formulas or hard-coded emotion.

**Potential baseline (proposed, not implemented here):** Use to locate original methods/datasets; original primary studies are required before selecting a numerical baseline.

**Evidence needed before comparison:** Primary-source verification, supplement retrieval and disorder/task-specific protocols.

**Review relevance:** High background review; not primary performance evidence.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `Artificial_Intelligence_for_Speech_Classification_and_Enhancement_of_Speech_and_Language_Disorders_Techniques_Applications_and_Future_Directions.pdf`; SHA-256 `cb87c3fa11d67c635b0cf7ac9a0ed26caf3f850db8c76177c667bbeea7b71d84`. [Page-numbered extraction](../extracted_text/PAPER_04.txt); [structured pages](../extracted_text/PAPER_04.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 4517 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 2 | 8326 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 8367 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 8203 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 3062 | 2 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 3423 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 7 | 8047 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 8 | 2548 | 2 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 9 | 2915 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 10 | 4624 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 11 | 4224 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 12 | 7729 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 13 | 8308 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 14 | 8359 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 15 | 8326 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 16 | 3173 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 17 | 4845 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 18 | 7543 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 19 | 7455 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 20 | 8836 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 21 | 13461 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 22 | 13591 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 23 | 13782 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 24 | 10773 | 6 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
