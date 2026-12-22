"""Offline release checks. Requires only Python 3.10+ and the packaged files."""
from pathlib import Path
from collections import Counter
import csv, json, hashlib, statistics, sys

root = Path(__file__).resolve().parents[1]
def rows(path):
    with (root/path).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def check(condition, message):
    if not condition:
        raise ValueError(message)

def digest(b):
    return hashlib.sha256(b).hexdigest()

def verify():
    provenance = rows('docs/provenance.csv')
    check(len(provenance)==8,'Notebook inventory')
    for item in provenance:
        path = root/'notebooks'/(item['notebook']+'.ipynb')
        modules = []
        for cell in json.loads(path.read_text(encoding='utf8'))['cells']:
            if cell['cell_type'] != 'code':
                continue
            check(not cell['outputs'],path.name)
            code = ''.join(cell['source'])
            if code.startswith('%%writefile cxrseg.py'):
                code = code.split('\n',1)[1]
                modules.append(digest(code.encode()))
            compile(code,path.name,'exec')
        check(modules==[item['embedded_module_source_sha256']],path.name)
    print('8 notebooks compile. Embedded module hashes match.')
    counts = {'Montgomery':138,'Shenzhen':566,'Darwin':6025}
    splits = rows('results/split_manifests.csv')
    check(Counter(r['dataset'] for r in splits)=={k:5 for k in counts},'Split count')
    for r in splits:
        check(sum(int(r[x]) for x in ('train','val','test'))==counts[r['dataset']] and int(r['groups_crossing_partitions'])==0,r)
        if len(sys.argv)>1:
            p = Path(sys.argv[1])/'manifests'/r['dataset']/(r['run_id']+'.csv')
            m = rows(p.resolve())
            lines = sorted(x['sample_id']+','+x['split'] for x in m)
            check(digest('\n'.join(lines).encode())[:12]==r['manifest_sha'],p)
    runs = rows('results/run_means.csv')
    check(Counter(r['experiment'] for r in runs)==dict(within_domain=108,cross_domain=30,ablation=70,resolution_256=20),'Run counts')
    summaries=rows('results/segmentation.csv')
    check(len(summaries)==50,'Summary count')
    for r in summaries:
        subset = [x for x in runs if all(x[k]==r[k] for k in ('experiment','context','model','img_size'))]
        check(len(subset)==int(r['n_runs']),r)
        for metric in ('dice','iou'):
            sd = statistics.stdev(float(x[metric]) for x in subset)
            check(abs(sd-float(r[metric+'_run_sd']))<1e-8,r)
    for kind in ('within_domain','cross_domain'):
        for r in summaries:
            if r['experiment']==kind and r['model']=='tri_attention':
                print(r['context'],format(float(r['dice_group_mean']),'.4f'))
    robust = rows('results/robustness_paired.csv')
    check(len(robust)==18 and sum(float(x['p_holm'])<.05 and float(x['extra_dice_change_proposed_minus_unet'])>0 for x in robust)==15,'Robustness')
    print('15 split summaries, 228 runs, 50 summaries and 18 degradation contrasts checked.')
    if len(sys.argv)>1:
        print('Local split fingerprints match.')
if __name__=='__main__':
    verify()
