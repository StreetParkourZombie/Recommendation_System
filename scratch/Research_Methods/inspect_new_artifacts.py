import json
import pathlib

ROOT = pathlib.Path(r"D:\Master Exers\Big Data\Recomendation_System")
RUNS = [
    "20261126_134612_12_paired_stats_54c01e2b",
    "20261118_151202_12_paired_stats_9b864f59",
    "20261126_134605_09_compare_and_reversal_6b0b99be",
    "20261120_012944_09_compare_and_reversal_21d0811a",
]
OUT = {
    "20261126_134612_12_paired_stats_54c01e2b": "paired_stats.json",
    "20261118_151202_12_paired_stats_9b864f59": "paired_stats.json",
    "20261126_134605_09_compare_and_reversal_6b0b99be": "comparison.json",
    "20261120_012944_09_compare_and_reversal_21d0811a": "comparison.json",
}

for run in RUNS:
    print(f"=== {run} ===")
    out = ROOT / "runs" / run / "outputs" / OUT[run]
    if not out.exists():
        print("MISSING", out)
        continue
    data = json.loads(out.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        print("top keys:", sorted(data.keys())[:30])
        for key in ("model_count", "min_n", "reversals_found", "best_model_reversals_found"):
            if key in data:
                print(key, data[key])
        for key, val in data.items():
            if isinstance(val, list):
                print("list", key, "len", len(val))
                if val and isinstance(val[0], dict):
                    print("  item keys:", sorted(val[0].keys())[:20])
                    for item in val[:25]:
                        model_a = item.get("model_a") or item.get("model1") or item.get("a")
                        model_b = item.get("model_b") or item.get("model2") or item.get("b")
                        split = item.get("split")
                        if model_a or model_b or split:
                            print("  ", split, model_a, "vs", model_b)
    manifest = ROOT / "runs" / run / "manifest.json"
    if manifest.exists():
        man = json.loads(manifest.read_text(encoding="utf-8"))
        total = 0.0
        def walk(node):
            global total
            if isinstance(node, dict):
                for k, v in node.items():
                    if k in ("duration_seconds", "duration_ms", "elapsed_seconds") and isinstance(v, (int, float)):
                        total += float(v) / (1000 if k == "duration_ms" else 1)
                    walk(v)
            elif isinstance(node, list):
                for item in node:
                    walk(item)
        walk(man)
        print("manifest duration-ish total:", round(total, 4))
    print()

