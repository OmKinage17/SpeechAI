> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Technical contributions and limitations

## Candidate contributions supported by code

| Candidate engineering contribution | Evidence | What remains to establish |
|---|---|---|
| Integrated practice-to-feedback-to-history workflow | `App`, `analyze_speech`, `get_user_reports` | User benefit, reliability and comparison with existing tools |
| Hybrid lexical/acoustic gap heuristics | `detect_fillers`, `detect_acoustic_filled_pauses` | Event-level gain versus lexical-only baseline |
| Multi-output pretrained-backbone adaptation | `Wav2Vec2SpeechScorer`, `AttentivePooling`, `train` | Generalization using valid independent targets and baseline models |
| Explicit missing-dimension weighting | `compute_overall_scores` | Correct missingness propagation and calibrated scores; placeholder emotion undermines current use |
| Timestamped cross-modal feedback | `generate_fusion_timeline` | Boundary correctness and benefit beyond separate modalities |
| Source-aware score fallback | `evaluate_results_with_gemini`, `analyze_speech` | Consistent provenance and cross-source comparability |

These are implementation contributions or **potential research contributions**, not established novelty. No systematic literature comparison was conducted. Pretrained-model composition, attention pooling, regression, weighted sums and rules cannot be claimed novel merely because this project implements them.

## Material limitations

- Dataset targets conflate binary categories, annotator votes, event counts and heuristic clinical proxies. A model matching those labels is not proven to measure clinical fluency, acoustic clarity or true WER.
- Row-wise validation and overlapping clips can leak speaker/recording characteristics. Split membership and checkpoint/run provenance are not saved in a verified manifest.
- Random/first-15-second crops retain full-recording targets, and the API can mix full-session counts with crop-level model scores.
- Acoustic model score, heuristic recommendations and transcript counts use different definitions. WER replacement occurs after model advice construction.
- Emotion values are fixed and a default negative-emotion rate yields a nominal E score. G/V have no implemented producer. Missing frames/default analytics can appear as measurements.
- ASR confidence is used as clarity, text differences as pronunciation and repeated text as stammering. None alone isolates the named clinical construct.
- Five-second word assignment can double count or omit spans; phrase/acoustic filler counts differ between whole-session and timeline summaries.
- Video auth omits verification; report/poll access and deletion cache behavior are deficient. Raw-file cleanup is best effort and persistent text remains sensitive.
- Synchronous compute in async paths, unbounded process cache and no durable queue limit responsiveness/recovery. No throughput, resource or deployment results are verified.
- Dashboard ?accuracy,? radar and mastery can substitute default/derived values. Apparent trend does not establish learning or therapy efficacy.

## Appropriate paper language

Supported: ?We implemented an integrated prototype combining pretrained ASR, explicit heuristics, visual landmarks and an optional acoustic regression head.? Qualified: ?A local training-history artifact records validation errors against constructed targets.? Unsupported: ?clinically accurate,? ?novel state of the art,? ?real-time diagnosis,? ?validated emotion recognition,? ?37,625 clinically labeled samples,? ?robust Indian-English improvement,? or ?fully secure/private deployment.?

Limitations should be reported with their consequences, not only as future work. Claims must follow the exact source/status matrix in 16 and eventual independent experiments.
