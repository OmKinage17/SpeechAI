> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Research gaps and future scope

All improvements below are proposals, not modifications made to the application.

| Priority | Gap | Concrete next task | Evidence required for closure |
|---|---|---|---|
| P0 | Proxy targets described clinically | Write per-target provenance/semantics specification; independently annotate key targets | Auditable annotation rubric, direct labels and agreement |
| P0 | No independent test partition | Group speakers/episodes/parent recordings, detect overlap and freeze manifests | Hashed split files, leakage audit, held-out predictions |
| P0 | Placeholder emotion affects overall | Remove/mark E unavailable until a justified measured construct exists | Tests showing missingness and no fabricated contribution |
| P0 | Authorization flaws | Central verified identity dependency and owner checks on reports/poll/delete | Negative cross-user tests and cache deletion consistency |
| P0 | Incomplete reproducibility | Pin Python dependencies/assets; record checkpoint, scaler, config, data and code hashes | Clean environment reproduction report |
| P1 | Crop/label mismatch | Recompute crop-local labels or validate chunk aggregation | Duration-stratified errors and count consistency |
| P1 | Mixed score sources | Persist feature/score/feedback provenance and scoring-version IDs | Comparable-source reports and ablation results |
| P1 | Temporal/default artifacts | Correct window overlap and missingness propagation | Boundary, empty-frame and silent-audio fixtures |
| P1 | Uncalibrated thresholds/weights | Development-set calibration using independent ratings | Frozen config, sensitivity analysis, external validation |
| P1 | Weak runtime evidence | Add bounded jobs, cancellation/recovery and timing/resource instrumentation | Load/failure-injection results and p95 latency |
| P1 | Incomplete privacy lifecycle | Consent, retention, erasure, cloud disclosure and orphan cleanup | Reviewed protocol and tested deletion/retention behavior |
| P2 | Browser/UI evaluation absent | Device/codec/accessibility testing and blinded usability study | Reproducible browser matrix and participant evidence |
| P2 | Accent/task generalization unknown | Stratify lawful, consented evaluation by accent/device/task/noise | Group-level errors, uncertainty and representation limits |
| P2 | Clinical construct validity unknown | Collaborate with qualified assessors and obtain ethics approval where needed | Independent ratings and appropriately designed study |
| P3 | Streaming/phonetic/NLP extensions | Evaluate need for chunked streaming, forced alignment or language scoring | Reviewed implementation plus independent incremental evaluation |

## Literature comparison still required

Search primary papers on ASR disfluency preservation, speech fluency assessment, pretrained acoustic regression, stuttering corpora, webcam presentation feedback and multimodal fusion. Document venue/year/task/population/data split/model/metrics and fair comparability. Include the original sources for Whisper, Wav2Vec2, the exact MediaPipe tasks and each lawful dataset version. Verify upstream licenses and annotation meanings. This audit does not provide a bibliography or assert superiority; local READMEs are project evidence, not authoritative literature.

## Author-supplied information outstanding

Intended Springer venue/article type and formatting, author contributions, funding/conflicts, research hypotheses, recruitment/population criteria, ethics/consent decisions, dataset acquisition/license chain, training hardware/run identity, clinical rubric, baseline selection and original literature search are NOT VERIFIED. Venue-specific submission policy must be checked when a venue is selected; this is a repository-readiness analysis, not a guarantee of acceptance.
