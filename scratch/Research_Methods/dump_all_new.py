import json
from pathlib import Path

root = Path(r"D:\Master Exers\Big Data\Recomendation_System")
cmp_p = root / "runs" / "20261126_134605_09_compare_and_reversal_6b0b99be" / "outputs" / "comparison.json"
prs_p = root / "runs" / "20261126_134612_12_paired_stats_54c01e2b" / "outputs" / "paired_stats.json"
sas_p = root / "runs" / "20261126_122314_13_sasrec_ce_9ff61016" / "outputs" / "sasrec_summary.json"

c = json.loads(cmp_p.read_text(encoding="utf-8"))
p = json.loads(prs_p.read_text(encoding="utf-8"))
s = json.loads(sas_p.read_text(encoding="utf-8"))

print("=== COMPARISON ROWS ===")
for r in c["rows"]:
    print("SPLIT", r["split"])
    for m in ("pop", "als", "rnd", "knn", "sasrec"):
        print(" ", m, "ndcg=", r.get(m + "_ndcg10"), "mrr=", r.get(m + "_mrr10"),
              "hit=", r.get(m + "_hit10"), "cov=", r.get(m + "_coverage"),
              "bias=", r.get(m + "_bias_ratio"), "nov=", r.get(m + "_novelty10"),
              "div=", r.get(m + "_diversity10"), "sec=", r.get(m + "_seconds"))
    print("  best=", r.get("best_model"), r.get("best_ndcg10"),
          "winner=", r.get("winner"), "delta_sasrec_best=", r.get("delta_sasrec_vs_best"),
          "eval_users_sas=", r.get("eval_users_sasrec"), "eval_users_als=", r.get("eval_users_als"))

print("=== COMPARISON META ===")
print("protocol", c.get("protocol_id"), "models", c.get("models"), "fit_scope", c.get("fit_scope"))
print("sources", json.dumps(c.get("sources"), ensure_ascii=False))

print("=== PAIRED SASREC ===")
for x in p["pairs"]:
    if "SASRec" in x["pair"]:
        print(x["pair"], "n=", x["n_paired"], "diff=", x["mean_diff"],
              "p=", x["p_value"], "ci=", (x["ci95_low"], x["ci95_high"]),
              "r=", x["rank_biserial_r"], "size=", x.get("effect_size"))
print("PAIRED model_count", p.get("model_count"), "sources", json.dumps(p.get("sources"), ensure_ascii=False))
print("PAIRED total", len(p["pairs"]))

print("=== SASREC TRAINING ===")
for split in ("random80_20", "temporal_global", "leave_one_out"):
    rr = s["results"][split]
    print("R", split, json.dumps(rr, ensure_ascii=False, sort_keys=True))
    tr = s.get("training", {}).get(split, {})
    h = tr.get("history", tr) if isinstance(tr, dict) else tr
    if isinstance(h, list):
        print("  HIST", [(e.get("epoch"), e.get("loss"), e.get("val_ndcg10")) for e in h])
    else:
        print("  TRAIN_KEYS", list(tr.keys()) if isinstance(tr, dict) else type(tr))
print("SAS keys", list(s.keys()))

