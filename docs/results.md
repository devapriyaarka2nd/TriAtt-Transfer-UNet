# Results and provenance

The aggregate files in results/ support inspection without distributing the underlying images or filenames.

- **segmentation.csv** gives Dice and IoU at threshold 0.5. Repeated observations are averaged by image, then by group, then across groups with equal weights. Columns ending in run_sd give the sample SD of the image-weighted run means. These describe variation between runs.
- **run_means.csv** contains 228 image-weighted run means. A simple average of these rows may differ from a group-level result, especially on Darwin. The final within-domain run set, complete five-configuration transfer archive, final additive ablation archive and 256-pixel pilot were used. Partial sessions were excluded.
- **dataset_audit.csv** and **split_manifests.csv** give audit counts, seeds, split sizes and fingerprints. Notebook 01 regenerates image-level assignments locally.
- **paired_tests_within_domain.csv** contains the original rounded comparison export. The mean_a and mean_b columns are pooled observation means. The paired differences use matched groups. Use segmentation.csv for the headline group means. Reported zeros in rounded p-value columns are not evidence of an exact zero. Recompute tests from unrounded observations with 06.
- **robustness.csv** and **robustness_paired.csv** describe clean performance and synthetic degradation on one split per dataset. Positive paired differences favour the proposed model.
- **xai_summary.csv** and **xai_tests.csv** describe attribution and control comparisons. The two models may have different selected cases.
- **latency_batch1.csv**, **throughput_batch16.csv** and **latency_end_to_end.csv** record controlled benchmarks using randomly initialized models. Model-only inputs were synthetic. File-to-mask timings used a repeatedly processed Montgomery image.
- **configs/** contains one recorded run configuration and environment snapshot per training workflow. Notebook settings govern execution. Snapshots are examples and are not loaded automatically.

## Release preparation

Seven notebooks came from Final Codes.zip. Notebook 05 came from the latency benchmark archive. [Provenance](provenance.csv) records the original notebook digests and the SHA-256 digest of the embedded Python source after the writefile directive. Three distinct module versions were retained.

Outputs, execution counters and platform metadata were cleared. Font installation was disabled by default. The backup cell in 01 now uses the configured work root. The 01 driver restricts Darwin to the archived model and repetition coverage. The embedded library code remains unchanged. Earlier notebook commentary reflects development settings. The recorded run inventory defines reported coverage.

Release preparation included syntax checks and aggregation of archived measurements. Full notebook training, GPU benchmarking and fresh environment installation were not repeated.
