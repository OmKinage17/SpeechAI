> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_21: StutterNet: Stuttering Disfluencies Detection in Synthetic Speech Signals via Mel Frequency Cepstral Coefficients Features Using Deep Learning

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `StutterNet_Stuttering_Disfluencies_Detection_in_Synthetic_Speech_Signals_via_Mel_Frequency_Cepstral_Coefficients_Features_Using_Deep_Learning.pdf` |
| Local PDF | [Open original](../../pdfs/StutterNet_Stuttering_Disfluencies_Detection_in_Synthetic_Speech_Signals_via_Mel_Frequency_Cepstral_Coefficients_Features_Using_Deep_Learning.pdf) |
| Local page count | 13 |
| Authors, all as recorded | Muhammad Abubakar; Muhammad Mujahid; Khadija Kanwal; Sajid Iqbal; Muhammad Nabeel Asghar; Abdullah Alaulamie |
| Title | StutterNet: Stuttering Disfluencies Detection in Synthetic Speech Signals via Mel Frequency Cepstral Coefficients Features Using Deep Learning |
| Year used for citation | 2024 |
| Journal / conference | IEEE Access |
| Publisher | Institute of Electrical and Electronics Engineers (IEEE) |
| Volume / issue | 12 / NOT REPORTED |
| Published page range | 99308-99320 |
| DOI | 10.1109/ACCESS.2024.3429343 |
| Verified DOI URL | [10.1109/ACCESS.2024.3429343](https://doi.org/10.1109/ACCESS.2024.3429343) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FACCESS.2024.3429343) retrieved; identity cross-check against PDF |
| Research domain | MFCC binary stutter classification and imbalance handling |
| Study type | StutterNet model comparison with major reporting ambiguities |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Separate stuttered from normal speech under class imbalance (pp. 1,4-6).

### Motivation, objectives and research questions

Compare ML/recurrent models and a proposed lightweight hybrid; formal independent generalization hypothesis NOT REPORTED.

### Proposed methodology / models

40 mean MFCC features, SMOTE balancing, RF/ETC/SVM/MLP/AdaBoost and BiLSTM/RNN/LSTM comparisons; proposed StutterNet diagram and hybrid description (pp. 4-10).

### System architecture

Resample/silence-duration processing ->MFCC ->SMOTE/features ->classifiers/hybrid network ->binary result; algorithm narrative has unrelated fault/bankruptcy terminology(pp. 5-8).

### Preprocessing and feature extraction

40-MFCC sequence means;5-second example audio; SMOTE. Matrix described as 1,625x40(p. 6), while multiple corpus/record/test totals elsewhere differ; do not collapse them into a verified final sample count.

### Dataset names, sizes and characteristics

UCLASS described as 456 records/138 speakers, with LibriStutter additional validation later. Title says synthetic signals but UCLASS is principal corpus; exact synthetic construction, selected split identity and SMOTE ordering are not adequately reconciled(pp. 5-10).

### Training, validation and testing

Adam LR.001, batch 16, early stopping,50 epochs and 10 fold CV described; group isolation and within-fold-only SMOTE NOT REPORTED(pp. 8-10).

### Evaluation metrics

Accuracy, precision, recall, F1, correct/wrong predictions, training/validation curves; several definitions and units are inconsistent(pp. 8-10).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| BiLSTM accuracy | 92.67% | 8 | Author comparison prose; not necessarily hybrid final result |
| Proposed tenfold accuracy | 92.85% | 10 | Different reported evaluation |
| UCLASS /LibriStutter average score | 93.36% /87.18% | 10 | Exact averaging/score definition unclear |
| Epoch 50 training /validation accuracy | 96.02% /93.84% | 10 | Learning curves, not independent test |
| Proposed correct /wrong predictions | 874 /57 | 9 | Denominator931; derived874/931 is93.88%, not a silently substituted author accuracy |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors favor hybrid/oversampling but report multiple distinct endpoints; neither title nor model name identifies an independently reproducible benchmark.

### Strengths - reviewer assessment

Compares classical/recurrent approaches and discusses imbalance; provides some optimizer/CV details.

### Limitations and reporting issues - reviewer assessment

Reviewer:reported F1 of 9.54%, recall0.82% versus82%, nonstandard TP equation, and frequency described as 229stutters/second require clarification(pp. 8-10). 93.36/87.18 scores and split/SMOTE provenance unclear. Do not repair metrics by guessing. This StutterNet is not automatically the same model as TDNN StutterNet cited by other papers.

### Future work proposed by authors

Feature selection/fusion to improve classification and reduce processing time; broader robust use(pp. 11-12).

## C. Relationship to the implemented SpeechAI project

Useful caution against borrowing classifier percentages for SpeechAI; SpeechAI predicts heuristic targets and does not implement SMOTE/MFCC StutterNet.

**Potential baseline (proposed, not implemented here):** Classical MFCC/SVM/RF and properly grouped SMOTE ablation are feasible; do not use ambiguous reported hybrid number as a target to beat.

**Evidence needed before comparison:** Recover table/model/code definitions, selected items, group folds, SMOTE order and correct metrics; independent replication.

**Review relevance:** Method families relevant; high reporting-risk paper.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `StutterNet_Stuttering_Disfluencies_Detection_in_Synthetic_Speech_Signals_via_Mel_Frequency_Cepstral_Coefficients_Features_Using_Deep_Learning.pdf`; SHA-256 `b745f9bfd063412816535e1de6e6bff8ff02ae1c01367a6392b9ed3b729a0b3f`. [Page-numbered extraction](../extracted_text/PAPER_21.txt); [structured pages](../extracted_text/PAPER_21.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 4810 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 2 | 8313 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 8612 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 8129 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 2860 | 4 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 7270 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 7 | 5264 | 2 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 8 | 7356 | 1 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 9 | 4742 | 2 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 10 | 8221 | 2 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 11 | 3836 | 4 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 12 | 9879 | 3 | TABLE_VISUAL_CHECK; FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 13 | 11322 | 4 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
