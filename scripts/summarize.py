"""Build aggregate fixed-threshold results from a local cxrseg_results directory."""
import argparse
from pathlib import Path
import pandas as pd

def summarize(paths, destination):
    parts = []
    keys = ['experiment','context','img_size','model']
    for path in paths:
        frame = pd.read_csv(path)
        frame = frame[frame.threshold_mode.eq('fixed_0.5')]
        if len(frame):
            parts.append(frame[keys+['group_id','sample_id','run_id','dice','iou']])
    if not parts:
        raise ValueError('No fixed-threshold results found')
    data = pd.concat(parts,ignore_index=True)
    if data.duplicated(keys+['sample_id','run_id']).any():
        raise ValueError('Duplicate run and image keys. Use one results tree.')
    metrics = ['dice','iou']
    per_run = data.groupby(keys+['run_id'])[metrics].mean()
    per_image = data.groupby(keys+['group_id','sample_id'])[metrics].mean()
    groups = per_image.groupby(keys+['group_id'])[metrics].mean()
    means = groups.groupby(keys).mean().add_suffix('_group_mean')
    means['n_groups'] = groups.groupby(keys).size()
    means['n_runs'] = per_run.groupby(keys).size()
    means = means.join(per_run.groupby(keys).std().add_suffix('_run_sd'))
    destination.mkdir(exist_ok=True,parents=True)
    means.to_csv(destination/'segmentation.csv',float_format='%.10f')
    per_run.to_csv(destination/'run_means.csv',float_format='%.10f')
    print(len(per_run),'runs and',len(means),'summaries')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('--out',type=Path,default=Path('regenerated'))
    args = parser.parse_args()
    folders = ['within_domain','cross_domain','resolution_256','ablation']
    summarize((p for f in folders for p in (args.root/f).rglob('per_image_metrics.csv')),args.out)
