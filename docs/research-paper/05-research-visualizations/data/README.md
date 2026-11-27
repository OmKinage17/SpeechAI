# Visualization data and scripts

All files here are new audit/extraction outputs. Originals in the repository are read-only. No secrets, transcribed words or speaker identifiers are included in the numeric extracts.

- audit_and_extract.py: reads prior reports, source and selected data; uses restricted weights-only checkpoint inspection and exact numeric extraction. No training, inference, database or provider calls.
- plot_figures.py: generates all 14 publication-width figures in PNG/PDF/SVG from saved plotting inputs.
- validate_figures.py: independently reconciles extracts and plotted values to original sources and checks file preservation/figure formats.
- training_history_raw.json, scaler_raw.json: byte-for-byte copies of the original small JSON inputs.
- epoch_metrics.csv: all 25 epochs and six validation-MAE series, with original floating-point values.
- checkpoint_inspection.json: safe recovery of configuration, epoch-10 MAE/RMSE and tensor storage facts; not a new inference benchmark.
- best_epoch_validation_errors.csv: exact checkpoint MAE/RMSE values.
- metadata_plot_values.csv: every metadata row's six numeric targets and source label, with 1-based source-row index; audio paths excluded.
- dataset_source_counts.csv, metadata_boxplot_statistics.csv: deterministic descriptive aggregates; boxplots use linear quartiles and full-range whiskers.
- uclass_annotation_values.csv, sep28k_annotation_values.csv: exact five-label numeric columns with 1-based original row index; identifying columns excluded.
- annotation_prevalence.csv: positive-row counts and denominators for the specified thresholds; not model confusion counts.
- libristutter_per_recording_label_counts.csv: label-code counts for each retained recording, indexed by original metadata row; words and speaker IDs excluded.
- libristutter_annotation_prevalence.csv, libristutter_annotation_inputs.json: source-specific coverage and original paired annotation hashes.
- checkpoint_storage.csv/json: file size and separately scoped state-storage facts.
- prior_analysis_inputs.json, implementation_inputs.json, evidence_inventory.json: read/input inventories and scope summary.
- environment_feasibility.json: package-import availability checks; not the original training environment.
- preservation_snapshot.json: initial protected-source hashes, retained on extraction reruns.
- figure_manifest.json: per-figure source, caption, units, protocol and limitations.
- plot_coordinates.json: exact values/statistics passed to the plots, used by independent validation.
- validation_results.json: final source-value, integrity, output-format and layout checks.
- EVALUATION_PROTOCOL.md: future requirements for currently unsupported empirical figures.

Run extraction, plotting and validation in that order from the repository root. Existing environment versions are recorded; a different Matplotlib/font stack may change rendering while numeric source values remain fixed. Generated render-cache is local to this data directory. Paths and row indices identify source evidence; none proves historical speaker-disjoint partitions.
