> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Research paper readiness

The repository supports a detailed **implementation/methods description** and a reproducibility critique. It does not yet establish a validated clinical, comparative ML or intervention study. A credible empirical paper requires additional evidence, not more assertive writing.

| Paper element | Readiness | Available evidence / missing work |
|---|---|---|
| Problem/scope | Draftable with qualification | Coaching prototype; no needs assessment or verified clinical framing |
| Architecture/implementation | Draftable | Source paths, diagrams, APIs and algorithms in this package |
| Model method | Draftable | Pretrained backbone, project head, training pipeline and target formulas |
| Data section | Partial | Local inventories; authoritative provenance/license/semantics/split audit missing |
| Training results | Partial recorded artifacts | 25-epoch history, not independently reproduced or held-out test |
| Baselines and comparison | Not ready | No comparison predictions/results |
| Quantitative evaluation | Not ready | Independent test set, direct targets, uncertainty and human ratings missing |
| Performance | Instrumentation only | Worker timing fields exist; no measured benchmark records |
| Security/privacy | Deficiencies documented | Auth, retention, provenance and deployment controls need work |
| Usability/clinical benefit | NOT VERIFIED | No controlled user/clinical study |
| Novelty/related work | Not ready | No systematic primary-literature comparison |
| Reproducibility | Partial | npm lock present; Python/assets/run/split environment insufficient |
| Springer submission | NOT VERIFIED | Specific venue/template/policies not supplied or checked |

## Prioritized readiness gates

1. Decide whether the paper is a software/system description or an empirical prediction/coaching study; align every outcome claim accordingly.
2. Resolve identity/ownership and placeholder/missingness problems before collecting participant data or treating generated reports as research measurements.
3. Verify dataset provenance, labels and licensing; freeze speaker-independent splits and artifact hashes.
4. Reproduce training in a pinned environment and align labels with observed audio spans. Preserve run config, seeds, hardware, split IDs and predictions.
5. Run E1?E7 as appropriate with preregistered primary outcomes, valid baselines, confidence intervals and error analysis. E8 requires a separate ethical/user-study protocol.
6. Compare the actual approach with primary literature before claiming novelty. Document negative results and limitations.
7. Prepare data/code/model availability, ethics/consent, authorship, funding and conflicts statements using facts supplied by the authors.
8. Select the exact Springer venue and verify its current article requirements before final formatting/submission.

## Results boundary for drafting

Permissible recorded statement: ?The local training-history JSON contains 25 epochs and a minimum validation loss of 0.2596 at epoch 10, with target MAEs reported in document 12.? It must immediately state proxy-label, split and reproducibility limitations. Do not call these independent test metrics or clinical accuracy.

Permissible audit statement: ?Seven existing test functions passed in an isolated harness, and 41 Python files parsed.? Do not call this full application validation. Unrun checks are NOT VERIFIED, not successful by inference.

Expected benefits, proposed metrics and future improvements must remain in objectives/evaluation/future-work language. A functioning UI or screenshot cannot substitute for evidence of therapeutic efficacy, fair accent performance or novel predictive superiority.
