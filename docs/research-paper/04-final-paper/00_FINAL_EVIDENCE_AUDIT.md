# Final evidence audit across Stages 1-3

Audit date: 12 November 2026. This audit supports a bounded implementation/evidence paper, not a clinical or comparative efficacy study.

## Inputs and precedence

The starting point was Stage 3's final integration summary. Inputs include all 19 core Stage 1 chapters plus its index, all 23 individual Stage 2 analyses and synthesis/matrix/BibTeX, and all seven Stage 3 reports. Current code and recorded JSON/CSV artifacts take precedence over conflicting prose. The protected-file snapshot records the audited working tree, including existing uncommitted files; it is not a clean release or commit claim.

The existing 23-paper PDF extraction and Crossref verification were reused. No completed extraction or verification batch was restarted. The 23-entry verified bibliography is copied unchanged into the new bibliography, with two official foundational references added. Old survey extras [10]/[23] remain independently NOT VERIFIED and are excluded. BERT and other unused proposed models are not represented as implemented methods.

## Checks reproduced now

- 41 backend/model Python files parse through AST; imports and runtime compatibility remain untested.
- Seven selected existing assertion functions pass in an isolated controlled namespace. No server, live database, provider call or checkpoint is loaded.
- Five synthetic cases of actual video scoring functions pass; one demonstrates that emotion defaults can raise fusion from 50.0 to 59.1.
- The history has 25 epochs; minimum recorded validation loss is 0.25959766175660554 at epoch 10. All six reported MAEs are re-read from that epoch.
- Metadata has 37,370 rows: UCLASS 4,712; LibriStutter 4,736; SEP-28k 27,922. This is an inventory, not participant or clinical-ground-truth verification.

Machine-readable results are in evidence_audit_results.json and scoring_validation_results.json. The reproduction script saves only inside this directory and deliberately avoids application startup. Historical training was not rerun. The binary checkpoint was not deserialized.

## Corrections carried into the manuscript

| Conflict | Evidence-based disposition |
|---|---|
| Survey title/figure imply live streaming | Describe completed-recording HTTP batch flow; retain streaming as future scope |
| Six complete assessment dimensions | Report G/V as absent and E as placeholder/default; P as ASR confidence |
| Single uniform overall model | Distinguish audio rules, optional regression and video fusion |
| Old survey WPM equation defines minutes with factor 60 | Define seconds explicitly |
| Earlier Stage 1 prose describes WAV-duration fallback | Current audio code uses a 1-second fallback for nonpositive segment span |
| Historical loss/MAE could be mistaken for independent test accuracy | Label recorded proxy-target validation and explain random-row/speaker/span limitations |
| Old benchmark table mixes endpoints/configurations | No literature numeric benchmark is included in SpeechAI results |
| PAPER_03 pagination differs | Omit page range in controlled BibTeX; retain unresolved-pagination note in reading references |
| Old survey PDF absent | Use DOCX structural locators only in audit; no page-specific old-survey claim in manuscript |

## Submission boundary

The draft is complete as an implementation and evidence-audit manuscript. It is not an evidence-complete clinical/ML superiority paper. It lacks speaker-disjoint direct-label tests, calibrated human ratings, controlled user outcomes, full integration runs and end-to-end performance data. Authorship, affiliation, corresponding author, funding, conflicts, ethics determination and release permissions require factual author input; no declarations are fabricated. No exact journal or proceedings venue was specified.

The official Springer Nature journal template is supplied for single-column LaTeX authoring. No local LaTeX engine is installed, so class compilation is NOT VERIFIED. The PDF is a separate reading preview, not claimed to be produced by the Springer class. Word package structure and XML can be checked, but visual Word pagination is NOT VERIFIED. Journal-specific acceptance/format compliance is not asserted.

See CLAIM_EVIDENCE_LEDGER.csv for exact claim/source relationships and FINAL_VALIDATION.json for preservation and citation checks.
