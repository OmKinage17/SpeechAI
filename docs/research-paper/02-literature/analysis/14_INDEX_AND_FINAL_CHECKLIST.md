# Literature analysis index and final checklist

Start with [12_MASTER_LITERATURE_SUMMARY.md](12_MASTER_LITERATURE_SUMMARY.md), then [13_LITERATURE_REVIEW_READINESS.md](13_LITERATURE_REVIEW_READINESS.md). This directory analyzes 23 supplied papers across 170 local pages. It is not the final Springer manuscript.

| File / directory | Purpose |
|---|---|
| [00_PDF_INVENTORY_AND_EXTRACTION_STATUS.md](00_PDF_INVENTORY_AND_EXTRACTION_STATUS.md) | Stable paper IDs, filenames, page counts, batches and extraction caveats |
| [01_INDIVIDUAL_PAPER_SUMMARIES/](01_INDIVIDUAL_PAPER_SUMMARIES/) | One detailed, page-cited analysis for every PDF |
| [02_MASTER_LITERATURE_MATRIX.csv](02_MASTER_LITERATURE_MATRIX.csv) | 23-row comparison with metadata, methods, data, results and limitations |
| [03_DETAILED_LITERATURE_SURVEY.md](03_DETAILED_LITERATURE_SURVEY.md) | Narrative synthesis and complete paper-by-paper capsules |
| [04_THEMATIC_RESEARCH_COMPARISON.md](04_THEMATIC_RESEARCH_COMPARISON.md) | Themes, apparent conflicts and limits of cross-paper comparison |
| [05_AI_MODELS_AND_ALGORITHMS_COMPARISON.md](05_AI_MODELS_AND_ALGORITHMS_COMPARISON.md) | Model families, preprocessing, training and possible project connections |
| [06_DATASETS_AND_EVALUATION_METRICS.md](06_DATASETS_AND_EVALUATION_METRICS.md) | Every paper data/protocol summary and selected numerical findings ledger |
| [07_RESEARCH_GAPS_AND_LIMITATIONS.md](07_RESEARCH_GAPS_AND_LIMITATIONS.md) | Page-supported gaps, reviewer in ferences and review limitations |
| [08_SPEECHAI_VS_EXISTING_RESEARCH.md](08_SPEECHAI_VS_EXISTING_RESEARCH.md) | Implementation-based comparison with exact source symbols |
| [09_POTENTIAL_BASELINES_AND_EXPERIMENTS.md](09_POTENTIAL_BASELINES_AND_EXPERIMENTS.md) | Proposed matched baselines, ablations, metrics and reproducibility protocol |
| [10_VERIFIED_REFERENCES.bib](10_VERIFIED_REFERENCES.bib) | 23 identity-verified entries with conservative metadata decisions |
| [11_REFERENCE_AND_CITATION_AUDIT.md](11_REFERENCE_AND_CITATION_AUDIT.md) | Crossref provenance, pagination/name issues and pending visual checks |
| [12_MASTER_LITERATURE_SUMMARY.md](12_MASTER_LITERATURE_SUMMARY.md) | Main findings and prioritized sources for eventual drafting |
| [13_LITERATURE_REVIEW_READINESS.md](13_LITERATURE_REVIEW_READINESS.md) | Completed work, outstanding tasks and permissible claim boundaries |

## Evidence and support artifacts

- `extraction_manifest.json` and `extracted_text/`: saved page-level extraction, PDF identities and alternate text views. Full extracted texts are research support material, not manuscript prose.
- `curated_paper_records.json`: saved paper-specific interpretation and numerical/page evidence used for summaries and the matrix.
- `reference_verification.json`: previously retrieved Crossref records, query URLs and dates. No new registry checks were required for continuation.
- `project_context_snapshot.json`: hashes of all 20 project-analysis files, used to confirm preservation.
- `visual_evidence/`: extracted embedded images; the citation audit states exactly which were inspected and which verification remains incomplete.
- `QA_VALIDATION.json`: final coverage, citation/link, data and preservation checks.
- `RESUME_STATUS.md`: inventory at continuation and final handoff status.
- Helper scripts and `_tools/`: local processing environment. Regenerating extraction/registry files is unnecessary for reading these outputs.

## Final work boundary

Every supplied paper has an analysis, and all requested synthesis files are present. Remaining work concerns source visual verification, unresolved citations/reporting details, original references/supplements and new SpeechAI experiments. Original PDFs, application source and `01-project-analysis` are preserved. No performance-superiority, clinical-effectiveness or novelty claim is established by this review.
