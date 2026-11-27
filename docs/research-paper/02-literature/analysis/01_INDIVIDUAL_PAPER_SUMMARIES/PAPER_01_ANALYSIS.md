> Review date: 12 November 2026. This is literature analysis, not the final Springer manuscript. Page citations use **1-based local PDF pages**, not journal pagination. Author-reported results are not independently reproduced. Reviewer interpretations and proposed SpeechAI experiments are labeled separately. NOT REPORTED means the required detail was not established in the reviewed supplied text; NOT VERIFIED denotes unresolved external/runtime validity.

# PAPER_01: AI-Based Communication Interface for Special Needs Children

## A. Bibliographic information

| Field | Verified value / qualification |
|---|---|
| Original PDF filename | `AI-Based_Communication_Interface_for_Special_Needs_Children.pdf` |
| Local PDF | [Open original](../../pdfs/AI-Based_Communication_Interface_for_Special_Needs_Children.pdf) |
| Local page count | 7 |
| Authors, all as recorded | Sanju Bhaskar; Cerene Mariam Abraham |
| Title | AI-Based Communication Interface for Special Needs Children |
| Year used for citation | 2025 |
| Journal / conference | 2025 International Conference on Information, Implementation, and Innovation in Technology (I2ITCON) |
| Publisher | IEEE |
| Volume / issue | NOT REPORTED / NOT REPORTED |
| Published page range | 1-7 |
| DOI | 10.1109/I2ITCON65200.2025.11210575 |
| Verified DOI URL | [10.1109/I2ITCON65200.2025.11210575](https://doi.org/10.1109/I2ITCON65200.2025.11210575) |
| External verification | [Crossref metadata](https://api.crossref.org/works/10.1109%2FI2ITCON65200.2025.11210575) retrieved; identity cross-check against PDF |
| Research domain | Assistive Malayalam communication; speech recognition and multimodal interaction |
| Study type | Integrated prototype with reported model and usability results |
| Metadata caveats | PDF first page/embedded metadata checked against retrieved Crossref record. Unexpanded initials are retained; expanded legal names are NOT REPORTED. |

## B. Research content and critical analysis

### Research problem

Language-specific communication and articulation support for Malayalam-speaking children with special needs (pp. 1-2).

### Motivation, objectives and research questions

Objectives are stated on p. 2; formal numbered research questions/hypotheses are NOT REPORTED.

### Proposed methodology / models

Fine-tune openai/whisper-small on Malayalam Shrutilipi; combine a seven-class CNN facial-expression classifier, emotion-conditioned mBART-50 chatbot, rule-based Manglish transliteration, articulation text matching and TTS (pp. 3-5).

### System architecture

Microphone/webcam -> transcription and emotion recognition -> conditioned dialogue/articulation exercises -> large-icon visual feedback and gTTS/Pygame playback (pp. 2-5).

### Preprocessing and feature extraction

Whisper log-Mel features, tokenized transcripts and librosa sampling standardization; normalized FER pixels with rotation/shift/flip augmentation; dictionary then greedy syllable transliteration (pp. 3-4).

### Dataset names, sizes and characteristics

ai4bharat/Shrutilipi for Malayalam ASR; FER facial-expression data; custom emotion-conditioned CSV with seven responses per question. ASR fine-tuning uses 1,000 Malayalam sentences (pp. 3, 5-6). Emotion/chat dataset counts and participant denominator are NOT REPORTED in the results prose.

### Training, validation and testing

AdamW for Whisper; categorical cross-entropy/Adam for CNN; mBART Seq2SeqTrainer and three chatbot epochs. Exact held-out ASR split and speaker separation NOT REPORTED (pp. 3-6).

### Evaluation metrics

WER, class F1, BLEU, engagement and observer-rated communication effectiveness (pp. 5-6).

### Author-reported numerical findings

| Endpoint | Reported value | Local PDF page(s) | Interpretation boundary |
|---|---|---|---|
| Whisper-small WER | 53% | 6 | Small-data result; no comparable baseline or uncertainty |
| Happy / surprise F1 | 0.7302 / 0.6904 | 5 | Class-wise expression performance |
| Fear / sad F1 | 0.3508 / 0.3781 | 5 | Uneven class performance |
| mBART BLEU after 3 epochs | 23.25 | 6 | Not a clinical conversation-quality metric |
| Engagement / very-effective rating | over 85% / over 75% | 6 | Participant counts and validated rubric not established |

All values above are author reports or study descriptors, not SpeechAI results. Chart-only values were not guessed. Table/figure verification status is listed below.

### Main findings / contribution claimed by authors

Authors report integrated Malayalam interaction and better performance for happy/surprise than fear/sad. Strong clinical/developmental benefit claims exceed the evaluation detail provided (pp. 5-7).

### Strengths - reviewer assessment

Explicit low-resource language workflow; combines acoustic, visual and accessible interaction; reports unfavorable ASR and class-level results.

### Limitations and reporting issues - reviewer assessment

Reviewer interpretation: high WER undermines precise articulation feedback; undefined usability denominator, split details and outcome rubric limit reproducibility and clinical inference. Facial expressions should not be treated as direct emotional-state ground truth.

### Future work proposed by authors

Larger/more capable speech models, better noise/lighting robustness, personalization, gamified modules, extensive clinician/user trials and mobile/low-cost deployment (pp. 6-7).

## C. Relationship to the implemented SpeechAI project

Shares Whisper, text-based articulation feedback, exercises and multimodal UI. SpeechAI uses pretrained Whisper base without verified Malayalam adaptation, MediaPipe geometry and fixed emotion outputs; it does not implement mBART or a trained FER CNN.

**Potential baseline (proposed, not implemented here):** Useful workflow comparator; a fine-tuned Malayalam ASR baseline requires the same language, corpus and independent speech references.

**Evidence needed before comparison:** Independent speaker split, clinical sample size/consent/rating rubric, direct phonetic labels, and measured model provenance before comparative claims.

**Review relevance:** High for assistive architecture; limited as numerical baseline.

The implemented project context is taken from [AI/model analysis](../../../01-project-analysis/07_AI_MODELS_AND_ALGORITHMS.md), [speech pipeline](../../../01-project-analysis/08_SPEECH_PROCESSING_PIPELINE.md), [existing results](../../../01-project-analysis/12_TESTING_AND_EXISTING_RESULTS.md), and [limitations](../../../01-project-analysis/14_TECHNICAL_CONTRIBUTIONS_AND_LIMITATIONS.md). SpeechAI has proxy targets, a fixed emotion distribution, unverified held-out benchmarks and limited isolated assertion evidence; related-paper outcomes cannot be attributed to it.

## D. Extraction and evidence tracking

Source identity: `AI-Based_Communication_Interface_for_Special_Needs_Children.pdf`; SHA-256 `f6ed39fb652108958ae593593ce23ffa060c72e3b79619c211f36f44ece453d4`. [Page-numbered extraction](../extracted_text/PAPER_01.txt); [structured pages](../extracted_text/PAPER_01.json). pypdf layout and plain passes were compared.

| PDF page | Retained text characters | Embedded images | Verification flags |
|---|---:|---:|---|
| 1 | 7504 | 0 | Text extracted; layout still requires checking before precise table reuse |
| 2 | 7040 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 3 | 6441 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 4 | 8357 | 1 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 5 | 6812 | 2 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 6 | 4381 | 4 | FIGURE/IMAGE VISUAL CHECK; images are not OCR text |
| 7 | 7449 | 0 | Text extracted; layout still requires checking before precise table reuse |

No page is declared a confirmed scan merely from a low text count. Layout recovery is not OCR. Text-extractable numbers can still have column/order errors. The available extracted images inspected in this review are documented in the citation audit; all other figure/table visual checks remain explicit rather than assumed complete.

### Citation and evidence rule

Use this paper for its stated task and evidence level. The discussion of another study in its related work is **secondary**, not a result of this paper. A bibliography entry verifies identity, not scientific reliability. Unspecified checkpoints, labels, participant details and exact graph values must remain NOT REPORTED/NOT VERIFIED until the source is clarified. No claim that SpeechAI outperforms this paper is justified.
