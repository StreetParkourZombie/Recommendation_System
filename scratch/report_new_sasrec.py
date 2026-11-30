import sys
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def latest(pattern):
    found = sorted((ROOT / 'runs').glob(pattern), key=lambda p: p.stat().st_mtime, reverse=True)
    return found[0] if found else None


def show():
    sas = latest('*/outputs/sasrec_summary.json')
    cmp = latest('*/outputs/comparison.json')
    prs = latest('*/outputs/paired_stats.json')
    print('SASREC_RUN', sas.parents[1].name if sas else None)
    print('COMPARE_RUN', cmp.parents[1].name if cmp else None)
    print('PAIRED_RUN', prs.parents[1].name if prs else None)

    if sas:
        d = json.loads(sas.read_text(encoding='utf-8'))
        for split, r in d['results'].items():
            h = d.get('training', {}).get(split, [])
            print('SAS', split,
                  'ndcg10=', r.get('ndcg10'),
                  'mrr10=', r.get('mrr10'),
                  'hit10=', r.get('hit10'),
                  'recall10=', r.get('recall10'),
                  'novelty10=', r.get('novelty10'),
                  'diversity10=', r.get('diversity10'),
                  'eval_users=', r.get('eval_users'),
                  'best_epoch=', r.get('best_epoch'),
                  'epochs_run=', r.get('epochs_run'),
                  'fit_s=', r.get('fit_seconds'))
            print('  history:', [(x['epoch'], x['loss'], x['val_ndcg10']) for x in h[:6]])

    if cmp:
        c = json.loads(cmp.read_text(encoding='utf-8'))
        rows = c.get('results') or c.get('rows') or []
        for row in rows:
            if isinstance(row, dict):
                print('CMP', row.get('split'),
                      'sasrec_ndcg10=', row.get('sasrec_ndcg10'),
                      'knn=', row.get('knn_ndcg10'),
                      'als=', row.get('als_ndcg10'),
                      'sasrec_coverage=', row.get('sasrec_coverage'))

    if prs:
        p = json.loads(prs.read_text(encoding='utf-8'))
        for pair in p.get('pairs', []):
            if 'SASRec' in pair['pair']:
                print('PAIR', pair['pair'],
                      'n=', pair['n_paired'],
                      'd=', pair['mean_diff'],
                      'p=', pair['p_value'],
                      'ci=', (pair['ci95_low'], pair['ci95_high']),
                      'r=', pair['rank_biserial_r'])


if __name__ == '__main__':
    show()

