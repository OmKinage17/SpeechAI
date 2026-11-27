> Review date: 12 November 2026. PDF citations refer to 1-based local pages. Reported literature outcomes are not independently reproduced and are not SpeechAI results.

# PDF inventory and extraction status

## Discovery and scope

Exactly **23 PDFs, 170 local pages** were discovered recursively under `research-paper/02-literature/pdfs/`. No count was assumed from the request. Original PDF names and bytes were preserved. SHA-256 checks show **zero byte-identical duplicates**; all normalized title identities are distinct. Thematically related papers are not treated as duplicates.

All 23 have usable extracted body text and an individual analysis. No confirmed wholly unreadable PDF remains. This does not mean every figure, equation or table has been visually transcribed. Paper 03 has a local-page-count versus registered-pagination discrepancy requiring reconciliation.

## Reproducible extraction method

PyMuPDF was attempted but its native DLL was blocked by Windows application control. The fallback was **pypdf 7.0.1**, installed into `_tools/` inside this analysis directory. Both `extract_text(extraction_mode="layout")` and default plain extraction were used. Plain extraction recovers rotated/vector text that layout mode drops; it is not OCR. Pages with substantially more non-whitespace text in the plain pass retain that pass. Both views remain available for checking.

Eight pages required this recovery: PAPER_09 pages 1-5 and PAPER_19 pages 2, 6, 7. Initial footer-only output therefore did not establish scans. No final page fell below the 500-nonwhitespace-character sparse-text check after recovery. The scan assessment remains heuristic; a large text count is not proof every chart/equation is represented.

A table-reference heuristic flags 60 pages mentioning tables, including some references to tables on other pages. These are **candidate review pages**, not 60 confirmed tables. Image/figure content, merged columns, special glyphs, equations and numeric charts need separate checking. PAPER_17 p. 5 also contains a numerical table despite lacking the automatic table marker. PAPER_13 pp. 5-6 and PAPER_16 p. 5 contain result graphics; treat them as explicit visual-review candidates.

`extraction_manifest.json` records each filename/hash/page count/page character count/image count/status/flags. `extracted_text/PAPER_XX.json` and `.txt` retain page numbers; `_page_NN_plain.txt` retain the plain alternative. No OCR content or missing chart value was fabricated.

## Stable paper mapping

| ID | Original PDF filename | Pages | Batch | Extraction / caveat | Candidate table pages |
|---|---|---:|---:|---|---|
| [PAPER_01](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_01_ANALYSIS.md) | `AI-Based_Communication_Interface_for_Special_Needs_Children.pdf` | 7 | 1 | Usable text; figures/tables not all visually verified | None flagged; figures may still need review |
| [PAPER_02](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_02_ANALYSIS.md) | `AI-Based_English_Vowel_Formant_Recognition_and_Pronunciation_Correction_Platform.pdf` | 6 | 1 | Usable text; figures/tables not all visually verified | 1, 2 |
| [PAPER_03](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_03_ANALYSIS.md) | `AI-Driven_Cross-Cultural_Communication_Enhancer_for_English_Learners_Bridging_Language_and_Cultural_Understanding.pdf` | 5 | 1 | Usable text; figures/tables not all visually verified; local5pages/Crossref1-6 conflict | 4 |
| [PAPER_04](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_04_ANALYSIS.md) | `Artificial_Intelligence_for_Speech_Classification_and_Enhancement_of_Speech_and_Language_Disorders_Techniques_Applications_and_Future_Directions.pdf` | 24 | 1 | Usable text; figures/tables not all visually verified | 4, 5, 7, 8, 9, 12, 13, 14, 15, 16, 17 |
| [PAPER_05](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_05_ANALYSIS.md) | `Boli_A_dataset_for_understanding_stuttering_experience_and_analyzing_stuttered_speech.pdf` | 4 | 1 | Usable text; figures/tables not all visually verified | 1, 2, 3, 4 |
| [PAPER_06](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_06_ANALYSIS.md) | `ClearFlow_Deep_Learning-Based_Fluency_Enhancer_for_Stuttered_Speech.pdf` | 6 | 2 | Usable text; figures/tables not all visually verified | 3, 4 |
| [PAPER_07](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_07_ANALYSIS.md) | `Deep_Analysis_of_MFCC_LPC_MEL_Spectrogram_and_Weighted_Features_to_Classify_Stuttered_and_Non-Stuttered_Speech.pdf` | 5 | 2 | Usable text; figures/tables not all visually verified | 3, 4 |
| [PAPER_08](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_08_ANALYSIS.md) | `DEMO_EaseTalk_An_LLM-Driven_Speech_Practice_Tool_for_Real-Life_Scenarios.pdf` | 3 | 2 | Usable text; figures/tables not all visually verified | None flagged; figures may still need review |
| [PAPER_09](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_09_ANALYSIS.md) | `Dysfluency_Classification_in_Stuttered_Speech_Using_Deep_Learning_for_Real-Time_Applications.pdf` | 5 | 2 | Usable text; figures/tables not all visually verified; all pages recovered using plain pass | 3, 4 |
| [PAPER_10](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_10_ANALYSIS.md) | `Enhancing_Communication_Skills_in_Higher_Education_Through_Artificial_Intelligence_and_Virtual_Reality.pdf` | 8 | 2 | Usable text; figures/tables not all visually verified | 3, 4, 5, 6 |
| [PAPER_11](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_11_ANALYSIS.md) | `Enhancing_Real-Time_Facial_Emotion_Detection_with_YOLOv12_Architecture.pdf` | 6 | 3 | Usable text; figures/tables not all visually verified | 2, 4, 5 |
| [PAPER_12](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_12_ANALYSIS.md) | `Enhancing_Stuttering_Detection_and_Classification_Using_Wav2Vec2.0.pdf` | 5 | 3 | Usable text; figures/tables not all visually verified | 2, 3, 4, 5 |
| [PAPER_13](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_13_ANALYSIS.md) | `Gamified_Conversational_AI_Tool_for_Improving_Social_and_Emotional_Skills_in_Children_with_Autism_Spectrum_Disorder.pdf` | 6 | 3 | Usable text; figures/tables not all visually verified | None flagged; figures may still need review |
| [PAPER_14](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_14_ANALYSIS.md) | `Improve_Communication_Skills_using_AI.pdf` | 5 | 3 | Usable text; figures/tables not all visually verified | 4 |
| [PAPER_15](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_15_ANALYSIS.md) | `Phoneme_based_Kannada_Speech_Corpus_for_Automatic_Speech_Recognition_System.pdf` | 5 | 3 | Usable text; figures/tables not all visually verified | 2, 3 |
| [PAPER_16](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_16_ANALYSIS.md) | `Real_Time_Analysis_and_Recognition_of_Facial_Expressions.pdf` | 7 | 4 | Usable text; figures/tables not all visually verified | None flagged; figures may still need review |
| [PAPER_17](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_17_ANALYSIS.md) | `Simplifying_Techniques_For_Speech_Therapy_With_Cutting-Edge_Application.pdf` | 7 | 4 | Usable text; figures/tables not all visually verified | None flagged; figures may still need review |
| [PAPER_18](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_18_ANALYSIS.md) | `Smart_Prep_AI_Based_Interactive_Interview_Preparation_System.pdf` | 6 | 4 | Usable text; figures/tables not all visually verified | 2, 5 |
| [PAPER_19](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_19_ANALYSIS.md) | `SpeechMirror_A_Multimodal_Visual_Analytics_System_for_Personalized_Reflection_of_Online_Public_Speaking_Effectiveness.pdf` | 11 | 4 | Usable text; figures/tables not all visually verified; pp.2,6,7 recovered | 4, 5 |
| [PAPER_20](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_20_ANALYSIS.md) | `StutterAI_Virtual_Assistant_for_Stutter_Detection_and_Analysis_Through_Machine_Learning_and_Natural_Language_Processing_Approaches.pdf` | 6 | 4 | Usable text; figures/tables not all visually verified | 2, 3, 5, 6 |
| [PAPER_21](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_21_ANALYSIS.md) | `StutterNet_Stuttering_Disfluencies_Detection_in_Synthetic_Speech_Signals_via_Mel_Frequency_Cepstral_Coefficients_Features_Using_Deep_Learning.pdf` | 13 | 5 | Usable text; figures/tables not all visually verified | 5, 7, 8, 9, 10, 11, 12 |
| [PAPER_22](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_22_ANALYSIS.md) | `The_Detection_of_Dysarthria_Severity_Levels_Using_AI_Models_A_Review.pdf` | 16 | 5 | Usable text; figures/tables not all visually verified | 5, 6, 7, 8, 10 |
| [PAPER_23](01_INDIVIDUAL_PAPER_SUMMARIES/PAPER_23_ANALYSIS.md) | `Virtual_Communication_Partner_for_English_Learning_Based_on_Speech_Recognition.pdf` | 4 | 5 | Usable text; figures/tables not all visually verified | 2, 3 |

## Batch progress and missing material

| Batch | Papers | Status |
|---|---|---|
| 1 | 01-05 | Individual analysis and metadata verification complete with caveats |
| 2 | 06-10 | Individual analysis and metadata verification complete with caveats |
| 3 | 11-15 | Individual analysis and metadata verification complete with caveats |
| 4 | 16-20 | Individual analysis and metadata verification complete with caveats |
| 5 | 21-23 | Individual analysis and metadata verification complete with caveats |

No paper remains without analysis. Outstanding work concerns visual table/graph reconciliation, source inconsistencies, supplements, experiment reproduction and citation-name/pagination clarification, not an unreported extraction failure. Full reading/extraction artifacts are support material and are not the final paper. The helper environment and extracted full texts should not be mistaken for publication-ready manuscript content.
