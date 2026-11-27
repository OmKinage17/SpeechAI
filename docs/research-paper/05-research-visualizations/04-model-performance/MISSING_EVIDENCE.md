# Missing runtime-performance evidence

The supported artifact-footprint figure measures the existing checkpoint file: 379,688,882 bytes, approximately 362.10 MiB. ZIP inspection and restricted tensor loading identify 379,594,780 serialized/logical tensor bytes and 94,898,695 state elements including buffers. These quantities do not establish trainable-parameter count, RAM/VRAM requirements or inference speed.

| Requested graph | Current evidence gap | Required reproducible measurement |
|---|---|---|
| Inference latency | No saved per-item timings with model/input/hardware conditions | Frozen model/environment, documented audio duration/batch size, warmup, repeated synchronized timings, exclusions and median/p95 |
| Real-time factor or throughput | Timing code exists but no saved benchmark observations were found | Item-level processing and duration logs; separately define worker RTF and user-visible elapsed time |
| Resource usage | No measured inference RSS/VRAM/CPU utilization trace | Defined process baseline, sampling method, peak/steady-state resource logs and hardware |
| Whisper WER/CER | No paired reference/transcript evaluation output exists | Reference transcripts, actual hypotheses, text normalization, language/speaker split and edit-count denominators |
| Consistent model comparison | One local scorer artifact and no matched comparator outputs | Actual identified models evaluated with identical input sets, preprocessing and hardware/protocol |
| Export optimization advantage | No verified exported inference benchmark | Successfully exported artifacts and numerical equivalence/performance measurements |

The learned wer output is a metadata disfluency proxy, not ASR WER. Configured frame sampling at 5 fps is not measured model throughput. A worker RTF field is not an end-to-end measurement, and its current timer omits upload/poll/render and later persistence/cleanup. Stored checkpoint batch size 2 is a training configuration field, not an inference batch benchmark. No latency or accuracy figure is inferred from literature or source constants.
