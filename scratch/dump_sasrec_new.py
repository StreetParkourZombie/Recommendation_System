import json
from pathlib import Path

root = Path(r"D:\Master Exers\Big Data\Recomendation_System")
sas = root / "runs" / "20261126_122314_13_sasrec_ce_9ff61016" / "outputs" / "sasrec_summary.json"
d = json.loads(sas.read_text(encoding="utf-8"))
print("KEYS", list(d.keys()))
for split in ("random80_20", "temporal_global", "leave_one_out"):
    r = d["results"].get(split, {})
    print("RESULT", split, json.dumps(r, ensure_ascii=False, sort_keys=True))
    h = d.get("training", {}).get(split, [])
    print("HIST", split, json.dumps(h, ensure_ascii=False))

