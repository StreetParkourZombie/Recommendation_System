"""Đọc artifact thật của Big Data run để vẽ biểu đồ & bảng trong notebook.

Nguyên tắc: mọi số hiển thị phải truy ra file trên đĩa. `canonical_numbers()` là
hằng số cố định từ run PPNCKH đã verify, KHÔNG đọc/đổi từ số pilot GCP.
`summarize_metrics_csv()` đọc từng dòng (stream) vì metrics.csv có 546.660 dòng.
"""
from __future__ import annotations
import csv, json, re
from pathlib import Path
from typing import Any

def find_root(start: str | Path | None = None) -> Path:
    p = Path(start).resolve() if start else Path.cwd().resolve()
    for cur in (p, *p.parents):
        if (cur / "docs/About/Report_Structure.md").exists() and (cur / "src").exists():
            return cur
    raise FileNotFoundError("Không tìm thấy project root (cần docs/About/Report_Structure.md)")

def bigdata_dir(root: str | Path | None = None) -> Path:
    return find_root(root) / "docs/Project/Main/Big_Data"

def runs_dir(root: str | Path | None = None) -> Path:
    return bigdata_dir(root) / "runs"

def parse_hdfs_report(text: str) -> dict[str, int]:
    """Trích 3 số cốt lõi từ `hdfs dfsadmin -report` / `fsck /`.

    Chỉ lấy dòng summary (`Live datanodes (N)`, `Under replicated blocks: N`,
    `Missing blocks: N`) — không duyệt hàng nghìn dòng chi tiết block vì output
    full 25M từng làm Plink/gcloud crash rc=3221225477.
    """
    live = re.search(r"Live datanodes\s*\((\d+)\)", text)
    under = re.search(r"Under replicated blocks:\s*(\d+)", text)
    miss = re.search(r"Missing blocks:\s*(\d+)", text)
    return {"live_datanodes": int(live.group(1)) if live else -1,
            "under_replicated": int(under.group(1)) if under else -1,
            "missing_blocks": int(miss.group(1)) if miss else -1}

def read_report(run_dir: str | Path, name: str) -> dict[str, int]:
    p = Path(run_dir) / "reports" / name
    return parse_hdfs_report(p.read_text(encoding="utf-8", errors="replace")) if p.exists() else {}

def read_fault_scenarios(run_dir: str | Path) -> list[dict[str, str]]:
    p = Path(run_dir) / "fault_injection_scenarios.csv"
    if not p.exists(): return []
    with p.open(encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f) if any((v or "").strip() for v in r.values())]

def summarize_metrics_csv(path: str | Path, max_rows: int | None = None) -> dict[str, Any]:
    """Stream metrics.csv (có thể 546.660 dòng) — không nạp toàn bộ vào RAM."""
    p = Path(path)
    out: dict[str, Any] = {"total_rows": 0, "by_split": {}, "by_model": {}, "ndcg_mean_by_split": {}}
    if not p.exists(): return out
    sums: dict[str, list[float]] = {}
    with p.open(encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        for row in rd:
            if max_rows and out["total_rows"] >= max_rows: break
            out["total_rows"] += 1
            sp, mo = row.get("split", "?"), row.get("model", "?")
            out["by_split"][sp] = out["by_split"].get(sp, 0) + 1
            out["by_model"][mo] = out["by_model"].get(mo, 0) + 1
            try: sums.setdefault(sp, []).append(float(row.get("ndcg", 0)))
            except (TypeError, ValueError): pass
    out["ndcg_mean_by_split"] = {k: round(sum(v)/len(v), 6) for k, v in sums.items() if v}
    return out

def inventory(run_dir: str | Path, max_items: int = 60) -> list[tuple[str, int]]:
    p = Path(run_dir)
    if not p.exists(): return []
    items = sorted(((str(x.relative_to(p)), x.stat().st_size) for x in p.rglob("*") if x.is_file()),
                   key=lambda t: -t[1])
    return items[:max_items]

def canonical_numbers() -> dict[str, Any]:
    """Số canonical 25M từ PPNCKH — NGUỒN DUY NHẤT cho bảng hiệu năng báo cáo.

    Cấm thay bằng số ALS pilot (anomaly NDCG≈0) hoặc số smoke 100k.
    """
    """Số canonical PPNCKH — KHÔNG thay bằng số pilot."""
    return {"run_id": "20261126_134605_09_compare_and_reversal_6b0b99be",
            "interactions": 25000095, "users": 162541, "movies": 59047,
            "split_rows": {"eval": 158626, "6_214": 6214, "95_977": 95977},
            "ndcg_by_split": {"0_2581": 0.2581, "0_1332": 0.1332, "0_0469": 0.0469},
            "baselines_ndcg10": {"Random": 0.0003, "MostPopular": 0.0852,
                                 "ALS": 0.2581, "ItemKNN": 0.2679, "SASRec+CE": 0.1570}}

def read_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))
