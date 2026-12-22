# Reproduction guide

## Data

The notebooks identify the [Kaggle collection](https://www.kaggle.com/datasets/saurabd/chest-x-ray-with-masks-montgomery-shenzhen-darwin) by its dataset handle. Check access terms and obtain a permitted copy. On Kaggle attach the dataset as input. On Colab supply DATA_ROOT or allow the notebook to attempt the Kaggle download and mount Drive. Keep credentials outside the notebook. For local use, supply a parent directory containing the three folders below, each with img and mask subfolders.

| Folder | Matched pairs | Retained | Inferred groups |
|---|---:|---:|---:|
| Montgomery | 138 | 138 | 138 |
| Shenzhen | 566 | 566 | 566 |
| Darwin | 6,106 | 6,025 | 3,198 |

Preserve filenames and mask suffixes. The archived code carries a legacy expected count of 6,023 for Darwin. The observed count was 6,025 after excluding 81 empty masks. Check results/dataset_audit.csv and the partition fingerprints if the warning appears. For 459 Darwin images, grouping relied on pixel identity alone. The group keys cannot establish complete patient independence.

## Local environment

The recorded Kaggle environment included Python 3.13.16, TensorFlow 2.21.0 and Keras 3.13.2. The full dependency lock was unavailable. Use a compatible Python environment. GPU execution requires compatible drivers and TensorFlow GPU libraries. The experiment code may retrieve ImageNet weights on first use.

From the repository root on Linux or macOS, replace the data path with your actual directory.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export CXRSEG_PLATFORM=local
export CXRSEG_DATA_ROOT="/absolute/path/to/datasets"
export CXRSEG_WORK_ROOT="$PWD/local_work"
export CXRSEG_FORCE_DRY_RUN=1
python -m jupyter lab
```

Start with notebook 01 and run cells in order. Dry-run results are for pipeline checks only. To train, stop Jupyter, unset CXRSEG_FORCE_DRY_RUN and restart Jupyter from the same shell. Use a fresh kernel for each notebook. Keep the working directory writable and avoid concurrent notebooks in the same directory. Cache and scratch folders are managed by the code. Use a dedicated work root.

## Execution order

1. Complete 01 first. MC uses five folds. SZ and DRW use five group-disjoint hold-outs with seeds 42, 123, 2026, 3407 and 777. For DRW, the archived comparison omitted the two dual-attention variants and included the first three Transformer U-Net repetitions. The release driver selects these runs.
2. Run 02–04 using the same work root. Run 05 separately on an idle machine for timing. Use one session for the model comparisons. On Kaggle, attach prior output folders to subsequent notebooks. If a time budget interrupts training, retain the outputs and resume before interpreting summaries.
3. Run 06 with completed within-domain, transfer, resolution and ablation outputs available. Isolate old or incomplete runs in a separate directory. The archived statistics export from an earlier session had partial transfer coverage. Use 02 for the complete five configurations.
4. Run 07 and 08 on the first split with their checkpoint or retraining steps. Selection of difficult cases is model-specific. These analyses are separate from the 228 benchmark runs.

After training, execute from the repository root with the same environment variables.

```bash
python scripts/verify.py "$CXRSEG_WORK_ROOT/cxrseg_results"
python scripts/summarize.py "$CXRSEG_WORK_ROOT/cxrseg_results" --out regenerated
```

The optional verification argument checks the 15 local manifests against the archived fingerprints. The summary script reads fixed-threshold rows from per_image_metrics.csv and writes run_means.csv and segmentation.csv. Compare the new outputs to results/ using experiment, context, img_size, model and, for individual runs, run_id. Training and hardware timings can vary across environments.
