> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Performance evaluation plan

**Everything in this chapter is proposed unless explicitly identified as an existing artifact. No expected score or improvement is a measured result.** Experiments target implemented pathways rather than hypothetical new models.

## Questions, baselines and metrics

| ID | Research question / experiment | Baselines and ablations | Outputs |
|---|---|---|---|
| E1 | Does filler prompting preserve disfluencies without degrading transcription? | Current Whisper base vs same model without filler prompt, same recordings | Reference WER, filler event precision/recall/F1, count MAE |
| E2 | Does acoustic gap detection improve filler detection? | Lexical-only vs acoustic-only vs combined current detector | Event F1 with predeclared timestamp tolerance; false positives by noise condition |
| E3 | How accurate are pauses/repetitions? | Current timestamp/regex rules vs independently annotated events; compare 1.5-second threshold with development-only alternatives | Event/count MAE, temporal overlap/F1, onset error; separate blocks/prolongations the rules cannot detect |
| E4 | Does local scoring generalize beyond proxy labels? | Train-mean regression; frozen Wav2Vec2+simple mean pooling/linear head; current attentive head; heuristic audio scores | Per-target MAE/RMSE/r/Spearman/R?, human-rating agreement, calibration plots |
| E5 | Does visual feedback add useful information? | Speech-only vs available speech+visual; current placeholder emotion excluded from valid evaluation | Facing/posture agreement, human overall-rating agreement and blinded usefulness |
| E6 | Are temporal fusion flags reliable? | Independent per-modality thresholds vs current cross-modal flags | Flag precision/recall, timing accuracy, boundary double-count checks |
| E7 | What is actual user-perceived latency? | Cold/warm models; short/long clips; local-only vs cloud-enabled; increasing concurrent users | Upload, queue, processing, persistence, polling delay, end-to-end p50/p95, failures, RAM/VRAM, RTF |
| E8 | Does feedback support practice improvement? | Randomized/counterbalanced access to current feedback vs preset/no personalized feedback | Blinded repeated-session human rubric, task-matched event measures, usability; requires ethics and adequate sample planning |

These are proposed baseline **configurations**, not claims that baseline implementations or comparison results already exist. Alternative ASR/models require separate documented implementation and version control. Novelty cannot be inferred from a favorable ablation.

## Dataset protocol

1. Establish authoritative archive provenance/licenses and a consent protocol for new recordings. Verify annotation/audio alignment and document synthetic versus natural stutters.
2. Create immutable source manifest with cryptographic hashes, duration, source dataset, speaker/episode/recording group and label provenance. Detect exact and overlapping duplicates, including descriptive mirror folders and event-centered clips.
3. Define target semantics before training. Keep votes/binary labels distinct from event counts. Replace estimated WPM/clarity/WER with directly measured targets where research claims require them; otherwise explicitly study proxy prediction.
4. Split by speaker/episode/parent recording before crop generation, with fixed train/development/test IDs. Retain an external corpus or leave-one-corpus-out test to expose domain effects. Choose ratios based on group counts rather than asserting an invented sample allocation.
5. Fit scalers and train models only on training data; choose thresholds/weights/checkpoint on development data. Evaluate the test once after freezing choices. Pass test-only metadata to `evaluate.py`, since it otherwise evaluates every supplied row.
6. Align labels to the 15-second crop or implement independently reviewed windowed inference before interpreting whole-session counts. Record whether predictions cover a crop or full session.
7. Obtain independent blinded annotations using a written rubric and multiple raters. Resolve disagreement and report inter-rater reliability. Human clarity and clinical constructs must not be replaced by formulas and then evaluated as if independently observed.

## Metrics and statistical analysis

For each scalar target report MAE=`mean(abs(pred?reference))`, RMSE=`sqrt(mean((pred?reference)^2))`, correlation with confidence intervals and sample/group counts. WER=`(S+D+I)/N_reference` is only meaningful with independent transcript/reference definitions. For events predeclare matching tolerance/overlap, one-to-one matching, precision/recall/F1 and error breakdown. Use weighted or macro summaries only alongside source- and subgroup-specific results.

For ratings consider Spearman/Pearson, agreement/error and inter-rater ICC or appropriate categorical agreement. Correlation alone does not establish agreement. Use paired comparisons on the same recordings, bootstrap confidence intervals clustered by speaker/episode, report effect sizes and predeclare multiple-comparison handling. Repeat training across predeclared seeds with full RNG settings. Conduct a sample-size/power analysis for the primary endpoint; do not invent participant counts.

## Runtime instrumentation limits

`jobs.py::process_video_job` records audio_extraction_sec, transcription_sec, video_analysis_sec, scoring_sec and RTF=worker elapsed/media duration. Upload, cold Whisper acquisition before worker creation, request queuing, polling/network delay, persistence and final cleanup are not all included in that timing numerator. These fields are useful instrumentation, **not existing latency results**. Measure monotonic wall time and end-to-end UI time separately. Treat RTF<1 as a processing-rate property, not proof of live streaming.

No score targets, throughput promises or accuracy improvements are supplied here. The output of this plan should be versioned per-item predictions, manifests, run configs, aggregate tables, confidence intervals and error analyses, all tied to the exact application revision.
