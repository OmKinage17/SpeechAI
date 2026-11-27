# F13 - Checkpoint file storage footprint

The stored best_model.pt checkpoint occupies 379,688,882 bytes (approximately 362.10 MiB). The package contains model state plus configuration and validation metadata; file storage does not represent inference memory.

Evidence: New filesystem measurement of an existing checkpoint

Limitations: No measured latency, RTF, throughput, resource profile or verified exported/deployed model size. Logical state tensors include buffers and are not a trainable-parameter count.
