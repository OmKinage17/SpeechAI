# Reference and citation crosscheck

## Scope and outcome

The previous survey has **29 references**. DOI matching finds all **23/23** papers represented in the saved literature matrix and [verified BibTeX](../02-literature/analysis/10_VERIFIED_REFERENCES.bib). The six additional entries are [10], [11], [23], [27], [28] and [29]. There are no duplicate DOIs and no missing identities from the 23-paper corpus. These counts establish coverage, not literature completeness or scientific validity.

The user's `references.bib` corresponds here to the actual saved file `10_VERIFIED_REFERENCES.bib`; that existing file was read and remains unchanged. Existing Crossref checks were reused, not repeated. See [saved verification](../02-literature/analysis/reference_verification.json), [prior discrepancy audit](../02-literature/analysis/11_REFERENCE_AND_CITATION_AUDIT.md), [machine-readable crosswalk](reference_mapping.json) and [citation occurrences](citation_occurrences.json).

Numeric bracket citations in body paragraphs cover every ID 1-29; none points outside the bibliography. This is a syntax/identity check, not proof that every cited claim is supported. Table citations and ranges require semantic interpretation; broad ranges cannot substitute for claim-specific support.

## Complete 29-entry crosswalk

P123-P151 contain the references in numerical order. Bibliographic names below identify works rather than reproduce the original reference list.

| Old ref.; locator | Corpus / verified BibTeX key | DOI | Audit finding |
|---|---|---|---|
| [1]; P123 | PAPER_15 / `speechai_paper_15` | [10.1109/ICDCECE53908.2022.9793010](https://doi.org/10.1109/ICDCECE53908.2022.9793010) | DOI identity matches the supplied paper and saved verification. No additional identity discrepancy established in this comparison. |
| [2]; P124 | PAPER_01 / `speechai_paper_01` | [10.1109/I2ITCON65200.2025.11210575](https://doi.org/10.1109/I2ITCON65200.2025.11210575) | DOI identity matches the supplied paper and saved verification. No additional identity discrepancy established in this comparison. |
| [3]; P125 | PAPER_23 / `speechai_paper_23` | [10.1109/ECEI60433.2024.10510812](https://doi.org/10.1109/ECEI60433.2024.10510812) | Preserve printed author name; do not guess given/family-name segmentation. |
| [4]; P126 | PAPER_05 / `speechai_paper_05` | [10.1109/ICASSP49660.2025.10888349](https://doi.org/10.1109/ICASSP49660.2025.10888349) | DOI identity matches the supplied paper and saved verification. No additional identity discrepancy established in this comparison. |
| [5]; P127 | PAPER_09 / `speechai_paper_09` | [10.1109/ICASSP43922.2022.9746638](https://doi.org/10.1109/ICASSP43922.2022.9746638) | Correct benchmark feature configuration; not a bibliographic identity mismatch. |
| [6]; P128 | PAPER_21 / `speechai_paper_21` | [10.1109/ACCESS.2024.3429343](https://doi.org/10.1109/ACCESS.2024.3429343) | 93.84% is epoch-validation accuracy, not an independent test endpoint. |
| [7]; P129 | PAPER_06 / `speechai_paper_06` | [10.1109/COSMIC67569.2025.11380940](https://doi.org/10.1109/COSMIC67569.2025.11380940) | Use literal verified author strings; avoid speculative name expansion. |
| [8]; P130 | PAPER_07 / `speechai_paper_07` | [10.1109/ICERECT65215.2025.11376013](https://doi.org/10.1109/ICERECT65215.2025.11376013) | Validation/test endpoint ambiguity remains. |
| [9]; P131 | PAPER_12 / `speechai_paper_12` | [10.1109/AISP61711.2024.10870651](https://doi.org/10.1109/AISP61711.2024.10870651) | DOI identity matches the supplied paper and saved verification. No additional identity discrepancy established in this comparison. |
| [10]; P132 | Additional; not in saved 23-entry BibTeX | [10.1109/ICECSP61809.2024.10698081](https://doi.org/10.1109/ICECSP61809.2024.10698081) | Outside 23-paper corpus. Independent primary metadata/full text NOT VERIFIED. |
| [11]; P133 | Additional; not in saved 23-entry BibTeX | [10.1109/SLT61566.2024.10832222](https://doi.org/10.1109/SLT61566.2024.10832222) | Outside corpus. Correct last author surname to Anumanchipalli; primary arXiv author list supports correction. |
| [12]; P134 | PAPER_20 / `speechai_paper_20` | [10.1109/ICAC60630.2023.10417150](https://doi.org/10.1109/ICAC60630.2023.10417150) | DOI identity matches the supplied paper and saved verification. No additional identity discrepancy established in this comparison. |
| [13]; P135 | PAPER_08 / `speechai_paper_08` | [10.1109/SMARTCOMP65954.2025.00045](https://doi.org/10.1109/SMARTCOMP65954.2025.00045) | DOI identity matches the supplied paper and saved verification. No additional identity discrepancy established in this comparison. |
| [14]; P136 | PAPER_11 / `speechai_paper_11` | [10.1109/ICEEI68459.2025.11330266](https://doi.org/10.1109/ICEEI68459.2025.11330266) | Accuracy versus mAP ambiguity remains; identity verified. |
| [15]; P137 | PAPER_16 / `speechai_paper_16` | [10.1109/HSWTech64936.2025.11277426](https://doi.org/10.1109/HSWTech64936.2025.11277426) | DOI identity matches the supplied paper and saved verification. No additional identity discrepancy established in this comparison. |
| [16]; P138 | PAPER_14 / `speechai_paper_14` | [10.1109/ESCI56872.2023.10099941](https://doi.org/10.1109/ESCI56872.2023.10099941) | Correct S. A. Dhakne to Avinash S. Dhakne (A. S. Dhakne). |
| [17]; P139 | PAPER_10 / `speechai_paper_10` | [10.1109/IFE63672.2025.11024614](https://doi.org/10.1109/IFE63672.2025.11024614) | Correct author order: Roberto Gomez Tobias; Jorge Alvarez; Martha Lorena Martinez Torres; Javier Armando Gonzalez Lozano. |
| [18]; P140 | PAPER_18 / `speechai_paper_18` | [10.1109/OTCON65728.2025.11070972](https://doi.org/10.1109/OTCON65728.2025.11070972) | Correct author order: Rajal M. Marvaniya; Avi S. Acharya; Dipali M. Detroja; Vipul K. Dabhi; Harshadkumar B. Prajapati. |
| [19]; P141 | PAPER_03 / `speechai_paper_03` | [10.1109/CISCT62494.2024.11134221](https://doi.org/10.1109/CISCT62494.2024.11134221) | Local five pages versus Crossref 1-6 remains unresolved; verified BibTeX deliberately omits pagination. |
| [20]; P142 | PAPER_19 / `speechai_paper_19` | [10.1109/TVCG.2023.3326932](https://doi.org/10.1109/TVCG.2023.3326932) | Use final 2024 journal version, 30(1):606-616, despite DOI containing 2023. Remove erroneous extra S. before Yong-Jin Liu. |
| [21]; P143 | PAPER_13 / `speechai_paper_13` | [10.1109/ICIDCA66325.2025.11280424](https://doi.org/10.1109/ICIDCA66325.2025.11280424) | Preserve verified literal author strings; initials need not imply Western name order. |
| [22]; P144 | PAPER_17 / `speechai_paper_17` | [10.1109/ICAECA63854.2025.11012593](https://doi.org/10.1109/ICAECA63854.2025.11012593) | Preserve printed author strings; reported diagnostic numbers remain weakly reproducible. |
| [23]; P145 | Additional; not in saved 23-entry BibTeX | [10.1109/AIST68591.2025.11441575](https://doi.org/10.1109/AIST68591.2025.11441575) | Outside corpus. Independent primary metadata/full text NOT VERIFIED; do not invent expanded name for Azad. |
| [24]; P146 | PAPER_02 / `speechai_paper_02` | [10.1109/ICISE-IE64355.2024.11025451](https://doi.org/10.1109/ICISE-IE64355.2024.11025451) | Correct author order: Jianying Deng; Chuang Liu; Zixin Zhou. |
| [25]; P147 | PAPER_04 / `speechai_paper_04` | [10.1109/ACCESS.2025.3620114](https://doi.org/10.1109/ACCESS.2025.3620114) | Reference identity matches; survey body P027 misattributes first author. Use Remya et al. |
| [26]; P148 | PAPER_22 / `speechai_paper_22` | [10.1109/ACCESS.2024.3382574](https://doi.org/10.1109/ACCESS.2024.3382574) | DOI identity matches the supplied paper and saved verification. No additional identity discrepancy established in this comparison. |
| [27]; P149 | Additional; not in saved 23-entry BibTeX | [10.48550/arXiv.2212.04356](https://doi.org/10.48550/arXiv.2212.04356) | Outside corpus. Correct I. Brockman to Greg Brockman; distinguish 2022 arXiv preprint from 2023 ICML publication. |
| [28]; P150 | Additional; not in saved 23-entry BibTeX | [10.48550/arXiv.2006.11477](https://doi.org/10.48550/arXiv.2006.11477) | Outside corpus. Official NeurIPS landing page uses Yuhao Zhou; other versions use Henry Zhou. Preserve version-specific attribution; do not declare Y. inherently wrong. |
| [29]; P151 | Additional; not in saved 23-entry BibTeX | [10.18653/v1/N19-1423](https://doi.org/10.18653/v1/N19-1423) | Outside corpus. ACL identity verified; BERT remains proposed in SpeechAI, not implemented. |

## Six additional references: verification boundaries

| Ref. | Identification and evidence | Verified scope | Remaining work |
|---|---|---|---|
| [10] | Sen, Batra and Das; comparative Wav2Vec2 layer-embedding classifiers; DOI as crosswalk | The survey supplies this identity; no corresponding PDF or completed Crossref record exists in the saved 23-paper corpus | **NOT VERIFIED independently**. Obtain publisher record/full text before retaining detailed method, result or pagination claims. Unavailable retrieval is not proof of fabrication. |
| [11] | Stutter-Solver; [primary arXiv record](https://arxiv.org/abs/2409.09621), with related [PubMed record](https://pubmed.ncbi.nlm.nih.gov/40626052/) | Primary author list confirms Gopala Anumanchipalli and describes type/time dysfluency detection inspired by object detection | This was a supplemental identity/abstract check, not a full 24th paper analysis. Do not import numerical superiority claims without full protocol inspection. PubMed full content retrieval was inconsistent; PMC full text was blocked during a check. |
| [23] | Azad, Mani and Nimmagadda; audio-to-text personalized articulation therapy; DOI as crosswalk | Title/DOI are supplied by the manuscript; not part of the verified 23-paper records | **NOT VERIFIED independently** against an accessible primary record/full text. Do not infer models, datasets, therapy efficacy or benchmark values from title/secondary snippets. |
| [27] | Whisper; [official PMLR record](https://proceedings.mlr.press/v202/radford23a.html) | Authors, 2023 ICML venue, volume 202 and pages 28492-28518; Brockman's given name is Greg | Use official conference metadata for the conference version; arXiv DOI identifies a preprint. Do not use foundational model results as SpeechAI results. |
| [28] | wav2vec 2.0; [official NeurIPS record](https://proceedings.neurips.cc/paper_files/paper/2020/hash/92d1e1eb1cd6f9fba3227870bb6d7f07-Abstract.html) and [arXiv record](https://arxiv.org/abs/2006.11477) | Title, 2020 venue and author identity/version variation | Official landing page uses Yuhao Zhou while other paper/version records use Henry Zhou. Cite the chosen version faithfully; do not silently manufacture one universal correction. Preprint DOI is not necessarily a conference DOI. |
| [29] | BERT; [official ACL record](https://aclanthology.org/N19-1423/) | Four authors, NAACL 2019, pages 4171-4186 and DOI 10.18653/v1/N19-1423 | Valid foundational citation when discussing the proposal; it does not establish a BERT grammar/vocabulary component in current SpeechAI. |

Supplemental source checks were accessed on 2026-11-12. Direct links support these metadata findings. The two inaccessible primary identities remain explicitly unresolved rather than being promoted to verified status. No existing BibTeX was changed and no supposedly verified 29-entry replacement was generated.

## Claim-level citation corrections

| Location | Issue | Correct treatment |
|---|---|---|
| P017 / T04, Boli | Pooled WER shown without speaker-wise counterpart | Include aggregation, English subset, model configuration caveat, and 21.27%/55.81% speaker-wise values when relevant. |
| P019 / T04, Jouaiti | 88.3% attached to combined features | Attribute 88.3% to MFCC-only FluencyBank binary result; combined features are 82.1% in Table 1. Timing includes a three-second observation window and separate feature costs. |
| P019 / T04, StutterNet | 93.84% described as generic accuracy | Label epoch-50 validation accuracy and preserve inconsistent source metrics. |
| P021 / T04, YOLO | Accuracy and mAP treated interchangeably | Preserve unresolved author labeling; do not call 0.82 mAP a verified 82% classification accuracy. |
| P021 / T04, Jadhav | Voice split labeling conflicts | 90.68% is validation in prose and test in Table I. Face 67.37% is genuinely present in Table II, p. 4. |
| P021 / T04, SpeechMirror | Approximate 6/7 lacks precise construct | Source p. 8 labels 6.01/7 usability while discussing usefulness. Cite this wording and eight evaluation participants; it is not measured clinical benefit. |
| P025, therapy tools | App features imply established therapy/engagement effects | Separate intended workflow, author-reported observations and independently demonstrated outcome. |
| P027 | First-author error for 231-study review | Use Remya et al.; the reference-list identity is already correct. |
| P029-P032, T02 | Broad citations claim absence of integrated tools | Cite concrete comparators and narrow the gap. Several cited works already combine analysis with feedback. |
| P121 | Conclusion implies gaps resolved | No citation or implementation inspection establishes that effect. Recast as intention pending evaluation. |

## Outdated, missing and inconsistent: distinct meanings

Older foundational papers are not invalid merely because newer literature exists. Whisper, wav2vec 2.0 and BERT are appropriate historical model references, but deployed checkpoint/version information must come from application configuration. The 2023-in-DOI versus 2024 final issue for SpeechMirror is a version difference, not evidence of a wrong year in the saved BibTeX.

No member of the supplied 23-paper corpus is missing. What is missing is complete critical treatment, primary verification for two extra works, formal search coverage and actual runtime dependencies cited as such. Depending on final methods, implementation references for MediaPipe, software packages, datasets and external providers may be needed; their exact editions/citation requirements are **NOT VERIFIED** here. Do not add unused proposed libraries just to make the bibliography look comprehensive.

Use the saved 23 BibTeX entries as the controlled base. Add supplemental references only after choosing source versions and verifying required fields. Preserve unresolved pagination, author-name and endpoint notes in research records even if the final bibliography format omits explanatory notes. Renumber references automatically in the eventual paper; old numeric IDs here are audit locators only.
