# Tri-Attention Transfer U-Net for Lung Field Segmentation in Chest Radiographs Under Domain Shift

Research code | v1.0.0

This repository accompanies a study of lung-field segmentation on Montgomery County (MC), Shenzhen (SZ) and Darwin (DRW) radiographs. It contains eight experiment notebooks, recorded configurations and aggregate evaluation results. The cross-dataset comparisons evaluate the complete pretrained model against a U-Net trained from scratch. They do not isolate the effect of attention. No prospective clinical deployment was evaluated.

## Check the archived results

From the repository root, run the following command with Python 3.10 or later. No dependencies, images, GPU or network connection are needed.

```bash
python scripts/verify.py
```

The script compiles notebook cells, verifies the embedded module fingerprints, checks the partition summaries, recalculates run-level SDs and counts the significant degradation contrasts. It reads the archived group means. Recomputing those means requires the per-image files generated during evaluation.

| Training → evaluation | Proposed Dice | U-Net Dice |
|---|---:|---:|
| MC → SZ | 0.9492 | 0.8992 |
| SZ → MC | 0.9570 | 0.8848 |
| MC + SZ → DRW | 0.7726 | 0.7604 |
| MC + DRW → SZ | 0.8935 | 0.8944 |
| SZ + DRW → MC | 0.8974 | 0.9039 |

Each row gives equal weight to the target groups and uses a fixed threshold of 0.5. For all 50 summaries, see [segmentation.csv](results/segmentation.csv).

## Reproduce the experiments

Read the [execution guide](docs/reproduction.md) before running the first notebook. Full training is enabled by default. Run the notebooks sequentially in fresh kernels because each writes its own version of cxrseg.py.

| Notebook | Scope | Archived coverage |
|---|---|---|
| [01 Within-domain](notebooks/01_within_domain.ipynb) | Main comparison at 128 × 128 | 108 runs |
| [02 Cross-dataset](notebooks/02_cross_dataset.ipynb) | Five transfers without target fine-tuning | 30 runs |
| [03 Resolution](notebooks/03_resolution.ipynb) | MC and SZ at 256 × 256 | 20 runs |
| [04 Ablation](notebooks/04_ablation.ipynb) | Seven configurations on MC and SZ | 70 runs plus the full model from 01 |
| [05 Latency](notebooks/05_latency.ipynb) | Model-only and file-to-mask timings | Hardware-specific benchmarks |
| [06 Statistics](notebooks/06_statistics.ipynb) | Paired tests and uncertainty calculations | Reads outputs from 01–04 |
| [07 Explainability](notebooks/07_explainability.ipynb) | Attribution, controls and deletion | Selected cases on the first split |
| [08 Robustness](notebooks/08_robustness.ipynb) | Simulated acquisition changes | 18 dataset–condition contrasts |

[Results and provenance](docs/results.md) explains exclusions, aggregation, and differences between the archived notebooks and these copies. No radiographs, masks, model weights, individual predictions or identifying split lists are distributed. Obtain the datasets separately under their source terms.

## Citation and use

See [CITATION.cff](CITATION.cff) for the software citation. This is research software. No open-source licence has been granted in this package.
