# Missing dataset-comparison evidence

Supported figures describe current metadata source counts, UCLASS positive binary labels, SEP-28k vote-threshold coverage, LibriStutter paired annotation coverage, and native-unit proxy-target distributions. They use different denominators deliberately and are not pooled as a common classification benchmark.

| Requested graph | Current limitation | Required evidence |
|---|---|---|
| Historical training/validation/test counts and source breakdowns | No saved row/speaker/session split assignments or verified test partition were found. Source code's default random 80/20 split does not prove historical membership | Original split manifests, dataset hash/revision, seed and grouping protocol, and documented train/validation/test roles |
| Cross-dataset predictive performance | No matched evaluation outputs on identical tasks/target definitions exist | One frozen checkpoint, compatible targets, independently held-out data, per-corpus sample predictions and the same preprocessing/metric protocol |
| A single pooled diagnostic-class pie chart | Corpora have incompatible label/count/vote semantics and multiple labels can co-occur | Explicit common task/ontology and justified mapping, or retain source-specific annotation plots |
| Unique-speaker or demographic distributions | Unified CSV records source and proxy targets but no verified cross-source speaker/demographic manifest | Licensed participant metadata, pseudonymous grouping IDs and validated mappings with duplication checks |

UCLASS plot denominator is 4,712 binary-label rows. SEP-28k vote plot denominator is all 28,177 raw label rows, not the 27,922 retained project rows. LibriStutter coverage uses 4,736 retained recording annotation files and README label codes; the local README reports artificial stutters and annotation/audio mismatch history. No clinical validity or participant prevalence is inferred. The source-label bar chart totals 37,370 metadata rows, not full-corpus sizes or unique speakers.
