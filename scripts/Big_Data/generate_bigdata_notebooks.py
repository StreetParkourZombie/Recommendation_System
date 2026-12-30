"""Sinh 3 notebook Big Data đã chú thích chi tiết (theo mẫu Deep Learning).

Mỗi notebook gồm 3 loại cell:
  1. Markdown "tổng quan" — mục tiêu + bảng nội dung + điều kiện tiên quyết.
  2. Markdown "lý thuyết" — giải thích KHÁI NIỆM trước khi code (vì sao làm vậy).
  3. Code cell            — comment từng khối, bám sát module trong src/bigdata/
                            và driver trong scripts/Big_Data/.

Chạy:  python scripts/generate_bigdata_notebooks.py
Tùy chọn: --verify  (tự chạy DRY-RUN 3 notebook + đồng bộ bản .executed.ipynb)

Không tạo cluster khi chạy mặc định. Sửa code ở file này rồi sinh lại — đừng sửa
trực tiếp 7 file .ipynb (dễ lệch giữa bản source và bản executed).
"""
from __future__ import annotations
import json, sys
from pathlib import Path

def find_root() -> Path:
    p = Path(__file__).resolve()
    for cur in (p, *p.parents):
        if (cur / "docs/About/Report_Structure.md").exists(): return cur
    raise RuntimeError("project root not found")

def md(text: str) -> dict:
    """Tạo cell Markdown (tổng quan / lý thuyết / cảnh báo)."""
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip("\n").splitlines(True)}

def code(text: str) -> dict:
    """Tạo cell code nbformat 4.5; outputs được điền khi chạy replay/LIVE."""
    return {"cell_type": "code", "execution_count": None, "metadata": {},
            "outputs": [], "source": text.strip("\n").splitlines(True)}

def write_nb(path: Path, cells: list[dict], name: str):
    nb = {"cells": cells,
          "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                       "language_info": {"name": "python"}},
          "nbformat": 4, "nbformat_minor": 5}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    print("WROTE", path.name, len(cells), "cells")

SETUP = """# =============================================================================
# BƯỚC 0 — IMPORT & ĐỊNH VỊ PROJECT ROOT (chạy trước mọi cell khác)
# =============================================================================
# Mục đích: (a) nạp thư viện chuẩn + tiện ích src/bigdata, (b) dò PROJECT_ROOT
# thay vì tin Path.cwd() (Jupyter có thể khởi động ở C:/), (c) tạo thư mục
# figures/ và logs/ để mọi biểu đồ/log có một nơi duy nhất.
import sys, os, json, time
for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        try: _s.reconfigure(encoding="utf-8", errors="replace")
        except Exception: pass
from pathlib import Path
from IPython.display import display, HTML, Image, SVG
def _root():
    for base in (Path.cwd(), Path("D:/Master Exers/Big Data/Recomendation_System"), Path("/home/hadoop/Recomendation_System")):
        for q in (base, *base.parents):
            if (q / "docs/About/Report_Structure.md").exists(): return q
    raise RuntimeError("Không tìm thấy project root")
# Dò ngược từ cwd hoặc đường dẫn project đã biết tới khi thấy Report_Structure.md
ROOT = _root()
# Đưa ROOT/src vào sys.path để import package bigdata (live/artifacts/viz)
sys.path.insert(0, str(ROOT / "src"))
from bigdata import (stream_command, stream_replay, run_or_replay, find_root, bigdata_dir,
                     runs_dir, parse_hdfs_report, read_report, read_fault_scenarios, summarize_metrics_csv,
                     inventory, canonical_numbers, read_json,
                     svg_bar, svg_timeline, svg_grouped_bars, save_and_display)
BD = bigdata_dir(ROOT); RUNS = runs_dir(ROOT); # SCRIPTS = driver đã verify (run_gcp_pilot.py, fault_injection_run.py, ...)
SCRIPTS = ROOT / "scripts/Big_Data"
# Bật chế độ stream real-time bên trong sh() của driver (xem MetErrors/python.md mục 14:
# token OAuth luôn bị che [REDACTED] trước khi in)
LIVE_ENV = {**os.environ, "BIGDATA_LIVE_STREAM": "1"}
GC = r"C:/Users/PC/AppData/Local/Google/Cloud SDK/google-cloud-sdk/bin/gcloud.cmd"
PROJECT, REGION = "master-degree-518211", "asia-southeast1"
FIG = ROOT / "notebooks/Big_Data/figures"; LOGS = ROOT / "notebooks/Big_Data/logs"
# Biểu đồ SVG không cần matplotlib -> chạy được trên VM Dataproc lẫn local
FIG.mkdir(parents=True, exist_ok=True); LOGS.mkdir(parents=True, exist_ok=True)
print("ROOT", ROOT, "| BẮT ĐẦU", time.strftime("%Y-%m-%d %H:%M:%S"), flush=True)"""

def build_00(out: Path):
    cells = [
      md("""# 00 — Tổng quan Big Data RecSys (trực quan & truy vết)

**Mục đích:** thống nhất toàn bộ bằng chứng rải rác thành một điểm nhìn: kiến trúc → số canonical → 3 nguồn run (canonical / Colab smoke / GCP pilot) → fault tolerance A/B/C.

> **An toàn:** notebook này **không tạo resource cloud**, chỉ đọc artifact thật và vẽ biểu đồ. Nguồn số tách bạch: canonical 25M (`20261126_134605_09_compare_and_reversal_6b0b99be`), smoke (`bigdata_colab_sim_002`), pilot (`bigdata_gcp_001/002`, `bigdata_gcp_fault_001`). **Không** đưa số ALS pilot vào bảng hiệu năng.

**Điều hướng:** `01_Cluster_Pipeline.ipynb` (chạy cluster thuần) · `02_Fault_Tolerance.ipynb` (A/B/C + UI/watchdog)."""),
      md("""## 📖 Lý thuyết — Vì sao tách 3 nguồn số và không dùng số pilot?

**1. Ba nguồn số không trộn:** canonical 25M (PPNCKH, 5 baseline) là bảng hiệu năng
duy nhất cho báo cáo §4.1; smoke Colab (`bigdata_colab_sim_002`) chứng minh notebook
chạy được; GCP pilot (`bigdata_gcp_001/002`, `bigdata_gcp_fault_001/002`) chứng minh
triển khai thật Spark/HDFS/R + chịu lỗi. Số ALS pilot có anomaly (NDCG ≈ 0) nên
**không** đưa vào bảng so sánh, không tự kết luận root cause.

**2. Checksum manifest:** `run_manifest.json` ký hash 14 artifact job. Nếu journal
được append dòng `finished` sau khi sinh manifest thì hash lệch — bản sửa đã ghi
`finished` trước khi hash. Cell dưới kiểm tra lại 14/14 để tránh tái diễn lỗi
đã gặp ở `bigdata_gcp_001/fault_001/002` (xem `Provenance_and_Checks.md`).

**3. SVG thay matplotlib:** VM Dataproc không outbound internet, không cài matplotlib.
`src/bigdata/viz.py` sinh SVG bằng stdlib → hiển thị inline trong Jupyter, lưu về
`notebooks/Big_Data/figures/` để dán báo cáo."""),
      code(SETUP),
      md("## 1. Kiến trúc & số canonical"),
      code("""from src_none import *""") if False else code("""for name in ["bigdata_architecture_overview.png", "bigdata_architecture_faults.png"]:
    p = BD / "report/Big_Data/figures" / name
    if p.exists():
        print("HÌNH:", p.relative_to(ROOT), flush=True)
        display(Image(filename=str(p)))
# --- 1.2 Nạp số canonical cố định từ src/bigdata/artifacts.py (KHÔNG đọc số pilot) ---
canon = canonical_numbers()
print("CANONICAL", canon["run_id"], "|", canon["interactions"], "tương tác |",
      canon["users"], "user |", canon["movies"], "phim", flush=True)
rows = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in canon["baselines_ndcg10"].items())
display(HTML(f"<h4>NDCG@10 canonical (KHÔNG lấy từ GCP pilot)</h4><table border='1' cellpadding='5'>"
             f"<tr><th>Model</th><th>NDCG@10</th></tr>{rows}</table>"))
save_and_display(svg_bar("NDCG@10 — nguồn canonical 25M",
                         list(canon["baselines_ndcg10"].items()),
                         subtitle=f"source: {canon['run_id']} | không trộn số pilot"),
                 FIG / "00_canonical_baselines.svg")"""),
      md("## 2. Bảng so sánh 3 nguồn run & kích thước artifact"),
      code("""# --- 2.1 Đếm file & dung lượng thật trên đĩa của từng run, không ước lượng ---
names = ["bigdata_colab_sim_002", "bigdata_gcp_001", "bigdata_gcp_002", "bigdata_gcp_003", "bigdata_gcp_fault_001"]
stats, sizes = [], []
for n in names:
    inv = inventory(RUNS / n)
    tot = sum(b for _, b in inv)
    stats.append((n, len(inv), f"{tot/1024/1024:.2f} MB"))
    sizes.append((n, round(tot/1024/1024, 2)))
display(HTML("<table border='1' cellpadding='5'><tr><th>Run</th><th>Files</th><th>Tổng dung lượng</th></tr>"
             + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a,b,c in stats) + "</table>"))
save_and_display(svg_bar("Dung lượng artifact theo run (MB)", sizes,
                         subtitle="đếm từ file thật trên đĩa — không ước lượng"),
                 FIG / "00_artifact_sizes.svg")"""),
      md("## 3. Bằng chứng fault tolerance full 25M (`bigdata_gcp_fault_001`)"),
      code("""# --- 3.1 Đọc scenario A/B đã chốt + ảnh timeline vẽ từ artifact thật (không phải UI) ---
fr = RUNS / "bigdata_gcp_fault_001"
p = fr / "figures/fault_tolerance_timeline.png"
if p.exists():
    print("HÌNH:", p.relative_to(ROOT), "(vẽ từ artifact thật, không phải screenshot UI)", flush=True)
    display(Image(filename=str(p)))
print("SCENARIOS:", flush=True)
for r in read_fault_scenarios(fr):
    print(" ", r.get("case"), "|", r.get("status"), "|", r.get("target"), flush=True)
ui = RUNS / "bigdata_gcp_003" / "screenshots"
for shot in ["02_hdfs_datanodes_summary.png", "07_gcp_cluster_detail.png"]:
    sp = ui / shot
    if sp.exists():
        print("ẢNH UI THẬT (pipeline thuần 003):", sp.relative_to(ROOT), flush=True)
        display(Image(filename=str(sp)))
ev = fr / "fault_tolerance_evidence.md"
if ev.exists():
    print("--- fault_tolerance_evidence.md (đầu) ---")
    print(chr(10).join(ev.read_text(encoding="utf-8").splitlines()[:14]))"""),
    ]
    write_nb(out, cells, "00")

def build_01(out: Path):
    cells = [
      md("""# 01 — Cluster Pipeline thuần (Dataproc full 25M)

**Chạy ở đâu:** Jupyter qua Component Gateway trên master Dataproc, hoặc local để điều phối `gcloud`. Spark chạy bằng **headless job** (`bigdata_gcp_pipeline.py`), notebook chỉ **submit + stream log real-time + vẽ biểu đồ**.

> **`DRY_RUN = True` mặc định** → không tạo cluster, không tốn tiền; replay log thật từ `bigdata_gcp_003`. Đổi `False` **chỉ sau khi anh đã duyệt chi phí**. Budget alert `600kVND` là cảnh báo, không phải hard cap.
>
> **Chạy lại sau khi 003 đã chốt (31 file + 9 ảnh UI):** để xem lại → giữ `DRY_RUN=True`; để chạy LIVE mới → đổi `TARGET_RUN`/`TARGET_CLUSTER` sang `bigdata_gcp_004`/`bigdata-gcp-004` (đã verify trống); **chỉ** bật `ALLOW_OVERWRITE=True` khi thật sự muốn ghi đè artifact/R2 của 003 (preflight/pass `--force` chỉ khi đó). Nếu không, preflight chặn đúng guard: `Resource/artifact cùng tên đã tồn tại`."""),
      md("""## 📖 Lý thuyết — 4 cổng an toàn & log real-time hoạt động thế nào?

| Biến | Mặc định | Ý nghĩa |
|---|---|---|
| `DRY_RUN` | `True` | `True` → phát lại log thật từ `bigdata_gcp_003`, **không tạo resource**; `False` → chạy LIVE |
| `CONFIRM_CLUSTER` | `False` | Cổng xác nhận tiền: bắt buộc `True` khi `DRY_RUN=False` |
| `CONFIRM_CLEANUP` | `False` | `False` giữ cluster sau export để chụp UI; `True` mới xoá ở cell 5 |
| `ALLOW_OVERWRITE` | `False` | Chỉ thêm `--force` khi thật sự muốn ghi đè artifact/R2 của run đã chốt |

**Streaming real-time:** driver `scripts/Big_Data/run_gcp_pilot.py` có `sh()` đọc
`BIGDATA_LIVE_STREAM=1` → đổi `subprocess.run` thành `Popen` in từng dòng `[HH:MM:SS]`.
Lệnh `gcloud auth print-access-token` luôn bị che `[REDACTED]` (xem `MetErrors/python.md` mục 14).

**Zone:** driver chốt `--zone=asia-southeast1-c` để tránh `ZONE_RESOURCE_POOL_EXHAUSTED`
ở `-a`, topology cứng 1 master + 3 worker (nên **không** truyền `--workers` vào driver này)."""),
      code(SETUP + """

# --- 2.1 Đọc cổng từ globals() để runner có thể override mà không sửa file notebook ---
# --- 2.1 Cổng xác nhận + run riêng, không đụng bigdata_gcp_fault_001 đã chốt ---
DRY_RUN = globals().get("DRY_RUN", True)
CONFIRM_CLUSTER = globals().get("CONFIRM_CLUSTER", False)  # BẮT BUỘC True khi LIVE
CONFIRM_CLEANUP = globals().get("CONFIRM_CLEANUP", False)  # mặc định giữ cluster chụp UI
ALLOW_OVERWRITE = globals().get("ALLOW_OVERWRITE", False)  # chỉ True khi thật sự muốn ghi đè run đã chốt
TARGET_RUN, TARGET_CLUSTER = "bigdata_gcp_003", "bigdata-gcp-003"
REPLAY_RUN = "bigdata_gcp_003"  # artifact LIVE thuần đã chốt để trực quan hoá khi DRY_RUN
REPLAY_LOG = RUNS / REPLAY_RUN / "driver_output.txt"
# --- 2.2 Guard: không bao giờ tạo cluster trả phí nếu chưa xác nhận riêng ---
assert DRY_RUN or CONFIRM_CLUSTER, "Chưa xác nhận tạo cluster trả phí (CONFIRM_CLUSTER=True)"
print("CHẾ ĐỘ:", "DRY-RUN (replay artifact thật)" if DRY_RUN else "LIVE CLOUD (ĐÃ XÁC NHẬN)", flush=True)
if ALLOW_OVERWRITE:
    print("CẢNH BÁO: ALLOW_OVERWRITE=True sẽ ghi đè artifact/repo/R2 của", TARGET_RUN, flush=True)"""),
      md("## 1. Preflight read-only"),
      code("""# --- 3.1 Preflight read-only: auth/quota/budget/rclone/GCS; chỉ thêm --force nếu cho ghi đè ---
pre_cmd = [sys.executable, str(SCRIPTS / "run_gcp_pilot.py"),
           "--run-id", TARGET_RUN, "--cluster", TARGET_CLUSTER, "--preflight-only"]
if ALLOW_OVERWRITE: pre_cmd.append("--force")
if DRY_RUN:
    # DRY-RUN đọc trạng thái artifact thật thay vì giả vờ chạy preflight cloud
    summ = read_json(RUNS / REPLAY_RUN / "run_summary.json")
    print("DRY-RUN preflight: đọc trạng thái artifact thật", REPLAY_RUN,
          "| cluster_deleted =", summ.get("cluster_deleted"),
          "| job_id =", summ.get("job_id"), flush=True)
    print("Khi bật DRY_RUN=False: chạy", " ".join(pre_cmd), flush=True)
else:
    r = stream_command(pre_cmd, log_path=LOGS / "01_preflight.log", env=LIVE_ENV)
    if r.rc != 0:
        tail = chr(10).join((LOGS / "01_preflight.log").read_text(encoding="utf-8", errors="replace").splitlines()[-12:])
        print("PREFLIGHT_LOG_TAIL:" + chr(10) + tail, flush=True)
        if "force" in tail and "Resource/artifact" in tail:
            raise AssertionError(
                "Preflight chặn: run/cluster cùng tên đã có artifact. "
                "Đổi TARGET_RUN/TARGET_CLUSTER sang số mới (vd bigdata_gcp_004/bigdata-gcp-004), "
                "hoặc bật ALLOW_OVERWRITE=True nếu thật sự muốn ghi đè 003.")
        raise AssertionError("Preflight thất bại — dừng trước khi tạo cluster")
    print("PREFLIGHT_RC", r.rc, "| mode", r.mode, "| lines", r.lines, flush=True)"""),
      md("""## 2. Chạy toàn bộ quy trình — tạo cluster → stage → Spark/HDFS/R → export → cleanup

Khi `DRY_RUN=False`, cell này gọi `scripts/Big_Data/run_gcp_pilot.py` với `BIGDATA_LIVE_STREAM=1`: **mọi lệnh con** (`gcloud dataproc clusters create`, `compute ssh`, `hdfs dfs`, `dataproc jobs submit/wait`, `rclone`, `Rscript`) được in **từng dòng real-time có timestamp** `[HH:MM:SS]`, giống như log train model. TTL 12h + `atexit` vẫn là guardrail; cluster chỉ xoá cuối driver hoặc ở cell cleanup."""),
      code("""# --- 4.1 Gọi driver canonical: nó tự tạo cluster, stage raw/Spark/R, export repo/R2 ---
# run_gcp_pilot.py chốt 1 master + 3 worker; hỗ trợ --zone (mặc định c, tránh stockout -a)
run_cmd = [sys.executable, str(SCRIPTS / "run_gcp_pilot.py"),
           "--run-id", TARGET_RUN, "--cluster", TARGET_CLUSTER,
           "--zone", "asia-southeast1-c"]
if ALLOW_OVERWRITE: run_cmd.append("--force")
# Giữ cluster sau export khi chưa xác nhận cleanup để còn chụp UI Component Gateway
if not DRY_RUN and not CONFIRM_CLEANUP:
    run_cmd.append("--skip-cleanup")  # giữ cluster để cell 2c/5 chụp UI rồi mới xoá có kiểm soát
r = run_or_replay(run_cmd, REPLAY_LOG, dry_run=DRY_RUN,
                  log_path=LOGS / "01_cluster_pipeline.log", env=LIVE_ENV)
print("PIPELINE_RC", r.rc, "| mode", r.mode, "| lines", r.lines, flush=True)
if not DRY_RUN and r.rc != 0:
    raise RuntimeError("Pipeline lỗi — dừng, kiểm tra log trước khi xoá cluster")"""),
      md("## 2b. Quan sát trực tiếp VM / HDFS / step-timeline"),
      code("""# --- 4.2 Quan sát trực tiếp HDFS trên master (LIVE) hoặc đọc hdfs_report.txt (DRY) ---
if not DRY_RUN:
    ssh_cmd = [GC, "compute", "ssh", TARGET_CLUSTER + "-m",
               f"--project={PROJECT}", f"--zone=asia-southeast1-c",
               "--tunnel-through-iap", "--quiet",
               "--command", "hdfs dfsadmin -report && echo === FSCK === && hdfs fsck /"]
    obs = stream_command(ssh_cmd, log_path=LOGS / "01_hdfs_live.log")
    txt = (LOGS / "01_hdfs_live.log").read_text(encoding="utf-8", errors="replace")
else:
    hp = RUNS / REPLAY_RUN / "hdfs_report.txt"
    txt = hp.read_text(encoding="utf-8", errors="replace") if hp.exists() else ""
# parse_hdfs_report dùng regex lấy Live datanodes / Under replicated / Missing blocks
parse = parse_hdfs_report(txt)
print("HDFS:", parse, flush=True)
save_and_display(svg_bar("Trạng thái HDFS (Live DataNodes / Under-replicated)",
                         [("Live DataNodes", parse.get("live_datanodes", 0)),
                          ("Under-replicated", parse.get("under_replicated", 0)),
                          ("Missing", parse.get("missing_blocks", 0))],
                         subtitle="live ssh dfsadmin -report" if not DRY_RUN else f"replay {REPLAY_RUN}/hdfs_report.txt"),
                 FIG / "01_hdfs_state.svg")
steps = [l for l in (LOGS / "01_cluster_pipeline.log").read_text(encoding="utf-8", errors="replace").splitlines() if l.startswith("$ ") or ("] $ " in l) or ("] REPLAY $ " in l)]
if steps:
    print("SỐ BƯỚC LỆNH (LIVE):", len(steps), "| 12 bước đầu:", flush=True)
    for s0 in steps[:12]: print(" ", s0[:180], flush=True)
else:
    jid = RUNS / (TARGET_RUN if not DRY_RUN else REPLAY_RUN) / "job_id.txt"
    print("DRY-RUN: replay driver_output.txt là metadata job (không có dòng '$');", flush=True)
    print("  khi LIVE, BIGDATA_LIVE_STREAM=1 sẽ in từng bước '$ ...' kèm timestamp.", flush=True)
    if jid.exists(): print("  JOB_ID:", jid.read_text(encoding="utf-8").strip(), flush=True)"""),
      md("## 2c. Endpoint UI & xác nhận export R2"),
      code("""# --- 4.3 Endpoint UI chỉ active khi cluster còn sống; lưu sẵn trước cleanup ---
ep = RUNS / (TARGET_RUN if not DRY_RUN else REPLAY_RUN) / "browser_endpoints.json"
if ep.exists():
    endpoints = read_json(ep)
    display(HTML("<h4>Component Gateway endpoints (chỉ active khi cluster còn sống)</h4><ul>"
                 + "".join(f"<li><b>{k}</b>: {v}</li>" for k, v in endpoints.items()) + "</ul>"))
r2l = RUNS / (TARGET_RUN if not DRY_RUN else REPLAY_RUN) / "r2_list.txt"
if r2l.exists():
    lines = r2l.read_text(encoding="utf-8").splitlines()
    print("R2 export:", len(lines), "dòng |", (RUNS / (TARGET_RUN if not DRY_RUN else REPLAY_RUN)).name, flush=True)
mf = RUNS / (TARGET_RUN if not DRY_RUN else REPLAY_RUN) / "run_manifest.json"
if mf.exists():
    mm = read_json(mf)
    # Verify từng artifact trong manifest bằng SHA256 thực trên đĩa (phát hiện lệch journal)
    import hashlib
    bad = [a.get("path") or a.get("name") for a in mm.get("artifacts", [])
           if not ((RUNS / (TARGET_RUN if not DRY_RUN else REPLAY_RUN) / (a.get("path") or a.get("name"))).exists()
                   and hashlib.sha256((RUNS / (TARGET_RUN if not DRY_RUN else REPLAY_RUN) / (a.get("path") or a.get("name"))).read_bytes()).hexdigest() == a.get("sha256"))]
    print("MANIFEST:", len(mm.get("artifacts", [])), "artifact | lệch hash:", bad, flush=True)"""),
      md("## 3. Số liệu & biểu đồ từ artifact thật"),
      code("""# --- 5.1 Stream metrics.csv (có thể 546.660 dòng) thay vì nạp toàn bộ vào RAM ---
src_run = RUNS / (REPLAY_RUN if DRY_RUN else TARGET_RUN)
vs = src_run / "validation_summary.json"
if vs.exists():
    v = read_json(vs)
    display(HTML("<h4>Validation summary</h4><pre>" + json.dumps(v, ensure_ascii=False, indent=2)[:2500] + "</pre>"))
m = summarize_metrics_csv(src_run / "metrics.csv")
print("METRICS", m["total_rows"], "dòng | by_split", m["by_split"], "| by_model", m["by_model"], flush=True)
if m["by_split"]:
    save_and_display(svg_bar("Số dòng metrics theo split (nguồn pilot)",
                             list(m["by_split"].items()),
                             subtitle="metrics.csv dạng per-user — không phải bảng hiệu năng canonical"),
                     FIG / "01_metrics_rows.svg")
inv = inventory(src_run)
save_and_display(svg_bar("Top 12 artifact lớn nhất (MB)",
                         [(n, round(b/1024/1024, 2)) for n, b in inv[:12]],
                         subtitle=f"run {src_run.name}"),
                 FIG / "01_top_artifacts.svg")
j = src_run / "journal.ndjson"
if j.exists():
    from collections import Counter
    ev = Counter()
    for line in j.read_text(encoding="utf-8").splitlines():
        try: ev[json.loads(line).get("event", "?")] += 1
        except Exception: pass
    save_and_display(svg_bar("Sự kiện A7 journal", list(ev.items()), subtitle="journal.ndjson"),
                     FIG / "01_journal_events.svg")"""),
      md("## 4. R layer & tách bạch nguồn số"),
      code("""# --- 6.1 R layer: PNG pilot chỉ để minh hoạ, không thay bảng canonical §4.1 ---
p_r = src_run / "figures/ndcg_by_split.png"
if p_r.exists():
    print("R PNG:", p_r.relative_to(ROOT), "— PILOT, ALS anomaly, KHÔNG đưa vào §4.1", flush=True)
    display(Image(filename=str(p_r)))
canon = canonical_numbers()
save_and_display(svg_bar("Tham chiếu NDCG@10 CANONICAL 25M",
                         list(canon["baselines_ndcg10"].items()),
                         subtitle=f"source {canon['run_id']} — bảng hiệu năng duy nhất"),
                 FIG / "01_canonical_reference.svg")"""),
      md("## 5. Gate cleanup (bắt buộc — xác nhận riêng)"),
      code("""# --- 7.1 Cleanup có cổng riêng: xoá tay + xác nhận clusters list rỗng ---
del_cmd = [GC, "dataproc", "clusters", "delete", TARGET_CLUSTER,
           f"--project={PROJECT}", f"--region={REGION}", "--quiet"]
list_cmd = [GC, "dataproc", "clusters", "list",
            f"--project={PROJECT}", f"--region={REGION}", "--format=value(clusterName)"]
if not DRY_RUN and CONFIRM_CLEANUP:
    stream_command(del_cmd, log_path=LOGS / "01_cleanup.log")
    stream_command(list_cmd, log_path=LOGS / "01_cleanup_list.log")
elif not DRY_RUN:
    print("CONFIRM_CLEANUP=False -> GIỮ cluster để chụp UI. Xoá tay khi xong:", flush=True)
    print(" ", " ".join(del_cmd), flush=True)
else:
    print("DRY-RUN: không đụng cloud. Lệnh khi LIVE:", flush=True)
    print(" ", " ".join(del_cmd), flush=True)
    print(" ", " ".join(list_cmd), flush=True)"""),
    ]
    write_nb(out, cells, "01")

def build_02(out: Path):
    cells = [
      md("""# 02 — Fault Tolerance A/B/C + UI trực quan

**A:** stop DataNode daemon → đọc full 25M → hồi phục. **B:** stop NodeManager → shuffle full 25M → event log/YARN. **C:** NameNode **restart/recovery drill** + `fsimage` snapshot + watchdog độc lập — **KHÔNG HA / KHÔNG failover**.

> `DRY_RUN = True` mặc định → replay log & artifact thật `bigdata_gcp_fault_001`, không tạo cluster. Khi chạy LIVE cần: `--run-scenario-c` + `fault_namenode_recovery.py` (watchdog/fail-closed) đã implement & self-test OK; vẫn cần anh duyệt chi phí trước LIVE.

> **Cổng an toàn (giống notebook 01):** `DRY_RUN=False` + `CONFIRM_CLUSTER=True` để tạo cluster; `CONFIRM_CLEANUP=False` mặc định giữ cluster sau export để chụp UI (driver luôn `--skip-cleanup`); `ALLOW_OVERWRITE=False` mặc định, chỉ bật nếu thật sự muốn ghi đè `bigdata_gcp_fault_002`. Nếu preflight báo `Cluster/scratch/repo cùng tên đã tồn tại`, đổi sang `bigdata_gcp_fault_003`/`bigdata-gcp-fault-003`."""),
      md("""## 📖 Lý thuyết — A/B/C đo cái gì, và vì sao C không phải HA?

- **A (DataNode daemon):** RF=3 trên 3 worker → tắt 1 DataNode còn 2 live,
  under-replicated tăng, **missing = 0**, Spark vẫn đọc đủ 25.000.095 dòng.
  Không tự re-replicate về 3 khi node vẫn down (cần worker thứ 4).
- **B (NodeManager):** tắt NM trên 1 worker → executor loss / `FetchFailed`;
  **tối thiểu** để nhận "job hoàn tất sau lỗi" là app `SUCCEEDED` + 25M dòng;
  để nhận "task retry thành công" cần event log có attempt sau thành công.
- **C (NameNode recovery drill):** `systemctl stop` graceful → HDFS unavailable
  (SPOF), restart → replay `fsimage` + `edits`, DataNode re-register. **Không mất
  dataset**, nhưng **KHÔNG có failover/HA**; Secondary NameNode không phải HA.
- **Watchdog & fail-closed:** watchdog chạy độc lập trên master, timeout 20 phút
  **từ lúc khởi động** (không phụ thuộc `STOP_ACK`), tự `unmask && start "$NN_UNIT"`;
  discovery phải tìm **đúng 1** unit, nếu 0/>1 hoặc rollback không xác nhận → dừng, giữ cluster.

| Biến | Mặc định | Ý nghĩa |
|---|---|---|
| `DRY_RUN` | `True` | `True` replay artifact 001; `False` chạy LIVE |
| `CONFIRM_CLUSTER` | `False` | Bắt buộc `True` khi LIVE để xác nhận chi phí |
| `CONFIRM_CLEANUP` | `False` | **Khác notebook 01:** driver **luôn** chạy `--skip-cleanup` (C fail-closed bắt buộc); biến này chỉ bật lệnh xoá cluster ở cell 5 sau khi anh chụp xong UI |
| `ALLOW_OVERWRITE` | `False` | Chỉ thêm `--force` khi thật sự muốn ghi đè run/cluster cùng tên."""),
      code(SETUP + """

# --- 2.1 Đọc 4 cổng từ globals() để runner/người dùng override mà không sửa file ---
DRY_RUN = globals().get("DRY_RUN", True)
CONFIRM_CLUSTER = globals().get("CONFIRM_CLUSTER", False)
CONFIRM_CLEANUP = globals().get("CONFIRM_CLEANUP", False)
ALLOW_OVERWRITE = globals().get("ALLOW_OVERWRITE", False)
TARGET_RUN, TARGET_CLUSTER = "bigdata_gcp_fault_002", "bigdata-gcp-fault-002"
REPLAY_RUN = "bigdata_gcp_fault_001"
REPLAY_LOG = RUNS / REPLAY_RUN / "nodemanager_shuffle_driver_output.txt"
# --- 2.2 Guard: không tạo cluster trả phí nếu chưa xác nhận riêng ---
assert DRY_RUN or CONFIRM_CLUSTER, "Chưa xác nhận tạo cluster trả phí (CONFIRM_CLUSTER=True)"
print("CHẾ ĐỘ:", "DRY-RUN (replay artifact thật 001)" if DRY_RUN else "LIVE CLOUD (ĐÃ XÁC NHẬN)", flush=True)
if ALLOW_OVERWRITE:
    print("CẢNH BÁO: ALLOW_OVERWRITE=True sẽ ghi đè artifact/repo/R2 của", TARGET_RUN, flush=True)"""),
      md("## 1. Preflight + kiểm tra sẵn sàng Scenario C"),
      code("""if not DRY_RUN:
    # Fail-closed trước khi chạy LIVE: thiếu --run-scenario-c hoặc watchdog thì dừng
    drv = (SCRIPTS / "fault_injection_run.py").read_text(encoding="utf-8")
    assert "--run-scenario-c" in drv, "Chưa implement --run-scenario-c; không chạy LIVE"
    assert "fault_namenode_recovery.py" in drv, "Chưa có helper watchdog C; không chạy LIVE"
    pre = [sys.executable, str(SCRIPTS / "fault_injection_run.py"),
           "--run-id", TARGET_RUN, "--cluster", TARGET_CLUSTER, "--preflight-only"]
    if ALLOW_OVERWRITE: pre.append("--force")
    r = stream_command(pre, log_path=LOGS / "02_preflight.log", env=LIVE_ENV)
    if r.rc != 0:
        tail = chr(10).join((LOGS / "02_preflight.log").read_text(encoding="utf-8", errors="replace").splitlines()[-12:])
        print("PREFLIGHT_LOG_TAIL:" + chr(10) + tail, flush=True)
        if "force" in tail and "c" in tail:
            raise AssertionError(
                "Preflight chặn: cluster/scratch/repo cùng tên đã có dữ liệu. "
                "Đổi TARGET_RUN/TARGET_CLUSTER sang bigdata_gcp_fault_003/bigdata-gcp-fault-003, "
                "hoặc bật ALLOW_OVERWRITE=True nếu thật sự muốn ghi đè.")
        raise AssertionError("Preflight thất bại — dừng trước khi tạo cluster")
    print("PREFLIGHT_RC", r.rc, flush=True)
else:
    print("DRY-RUN: bỏ qua preflight cloud", flush=True)"""),
      md("## 2. Chạy A/B/C — log real-time"),
      code("""cmd = [sys.executable, str(SCRIPTS / "fault_injection_run.py"),
       "--run-id", TARGET_RUN, "--cluster", TARGET_CLUSTER,
       "--workers", "3", "--zone", "asia-southeast1-c", "--run-scenario-c"]
if ALLOW_OVERWRITE: cmd.append("--force")
# Scenario C fail-closed → driver BẮT BUỘC --skip-cleanup dù CONFIRM_CLEANUP=True.
# CONFIRM_CLEANUP chỉ điều khiển cell 5 (xoá tay sau khi chụp UI).
cmd.append("--skip-cleanup")
if not DRY_RUN and CONFIRM_CLEANUP:
    print("LƯU Ý: CONFIRM_CLEANUP=True chỉ xoá ở cell 5; driver vẫn giữ cluster để C fail-closed.", flush=True)
r = run_or_replay(cmd, REPLAY_LOG, dry_run=DRY_RUN, log_path=LOGS / "02_fault_tolerance.log", env=LIVE_ENV)
print("FAULT_RC", r.rc, "| mode", r.mode, "| lines", r.lines, flush=True)"""),
      md("## 3. Trạng thái HDFS & biểu đồ A/B/C từ artifact thật"),
      code("""src_run = RUNS / (REPLAY_RUN if DRY_RUN else TARGET_RUN)
# --- 4.1 Đọc trước/trong/sau A + kịch bản B/C từ artifact thật ---
pre  = read_report(src_run, "pre_report.txt")
stop = read_report(src_run, "post_stop_report.txt")
post = read_report(src_run, "post_restart_report.txt")
c_un = src_run / "reports/c_hdfs_unavailable.txt"
c_re = read_report(src_run, "c_recovery_report.txt")
print("HDFS A:", pre, "->", stop, "->", post, flush=True)
stages = [("BASELINE", [f"Live: {pre.get('live_datanodes')}", f"Under: {pre.get('under_replicated')}",
                        f"Missing: {pre.get('missing_blocks')}"]),
          ("A: DATANODE STOP", [f"Live: {stop.get('live_datanodes')}", f"Under: {stop.get('under_replicated')}",
                                f"Missing: {stop.get('missing_blocks')}", "Read full 25M: DONE"]),
          ("A: RECOVERED", [f"Live: {post.get('live_datanodes')}", f"Under: {post.get('under_replicated')}"])]
if c_un.exists() or c_re:
    stages.append(("C: RECOVERY DRILL", ["NameNode unavailable", "restart + fsimage/edits",
                                         f"Live: {c_re.get('live_datanodes')}", "KHÔNG HA"]))
save_and_display(svg_timeline("Fault tolerance timeline — full MovieLens 25M", stages,
                              subtitle=f"nguồn {src_run.name} | số thực tế từ reports/*.txt"),
                 FIG / "02_fault_timeline.svg")
save_and_display(svg_bar("Under-replicated blocks theo trạng thái",
                         [("baseline", pre.get("under_replicated", 0)),
                          ("DataNode stop", stop.get("under_replicated", 0)),
                          ("sau restart", post.get("under_replicated", 0))],
                         subtitle="KHÔNG hardcode số của run trước — đọc reports/*.txt"),
                 FIG / "02_under_replicated.svg")
sc = read_fault_scenarios(src_run)
for r in sc:
    print("SCENARIO", r.get("case"), "|", r.get("status"), "|", r.get("target"), flush=True)
log_b = src_run / "nodemanager_shuffle_driver_output.txt"
if log_b.exists():
    t = log_b.read_text(encoding="utf-8", errors="replace")
    save_and_display(svg_bar("Tín hiệu lỗi/thumbnail B (số lần xuất hiện trong driver log)",
                             [(k, t.count(k)) for k in ("Lost", "Retrying", "FetchFailed")],
                             subtitle="có lỗi + job DONE; attempt-level retry cần Spark event log"),
                     FIG / "02_b_signals.svg")"""),
      md("## 4. Ảnh UI / GCP (chỉ hiển thị khi có file thật)"),
      code("""# --- 5.1 Chỉ hiển thị ảnh UI khi file thật tồn tại (không dựng ảnh giả) ---
shots = sorted((src_run / "screenshots").glob("*.png")) if (src_run / "screenshots").exists() else []
if shots:
    for s in shots:
        print("UI:", s.relative_to(ROOT), flush=True)
        display(Image(filename=str(s)))
else:
    print("Chưa có screenshot UI thật trong", src_run.name,
          "— xem danh mục 12 ảnh trong Evidence_Capture_Plan.md §3.1", flush=True)
timeline_png = src_run / "figures/fault_tolerance_timeline.png"
if timeline_png.exists():
    display(Image(filename=str(timeline_png)))"""),
      md("## 5. Gate cleanup & giới hạn báo cáo"),
      code("""print("C = recovery drill có truy vết, KHÔNG HA/failover; không đổi canonical; không speedup", flush=True)
del_cmd = [GC, "dataproc", "clusters", "delete", TARGET_CLUSTER,
           f"--project={PROJECT}", f"--region={REGION}", "--quiet"]
list_cmd = [GC, "dataproc", "clusters", "list",
            f"--project={PROJECT}", f"--region={REGION}", "--format=value(clusterName)"]
if not DRY_RUN and CONFIRM_CLEANUP:
    stream_command(del_cmd, log_path=LOGS / "02_cleanup.log")
    stream_command(list_cmd, log_path=LOGS / "02_cleanup_list.log")
elif not DRY_RUN:
    print("CONFIRM_CLEANUP=False -> GIỮ cluster để chụp UI. Xoá tay khi xong:", flush=True)
    print(" ", " ".join(del_cmd), flush=True)
else:
    print("DRY-RUN: không đụng cloud. Lệnh khi LIVE:", flush=True)
    print(" ", " ".join(del_cmd), flush=True)
    print(" ", " ".join(list_cmd), flush=True)"""),
    ]
    write_nb(out, cells, "02")

def main():
    out = find_root() / "notebooks/Big_Data"
    build_00(out / "00_Big_Data_Overview.ipynb")
    build_01(out / "01_Cluster_Pipeline.ipynb")
    build_02(out / "02_Fault_Tolerance.ipynb")
    sync_pipeline_notebook()
    (out / "README.md").write_text("""# Notebooks Big Data — điểm truy cập thống nhất

| Notebook | Mục đích | Chế độ mặc định |
|---|---|---|
| `00_Big_Data_Overview.ipynb` | Tổng quan: kiến trúc, canonical, 3 nguồn run, fault evidence | Đọc artifact, **không tốn cloud** |
| `01_Cluster_Pipeline.ipynb` | Chạy cluster thuần full 25M, stream log real-time, biểu đồ | `DRY_RUN=True` (replay `bigdata_gcp_003`) |
| `02_Fault_Tolerance.ipynb` | A/B/C recovery drill + UI + watchdog | `DRY_RUN=True` (replay `bigdata_gcp_fault_001`) |

- `scripts/Big_Data/bigdata_gcp_pipeline.ipynb` = **source notebook của job Spark thuần**
  (đồng bộ tự động từ `bigdata_gcp_pipeline.py` qua generator), **không phải fault A/B/C**.
- `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` = **orchestrator** tạo cluster + submit job
  thuần + stream log + vẽ biểu đồ; LIVE đã ra `runs/bigdata_gcp_003/` (30 file,
  cùng loại artifact với `bigdata_gcp_002` + 9 ảnh UI).
- `notebooks/Big_Data/02_Fault_Tolerance.ipynb` = A/B/C recovery drill.
- **Nguồn duy nhất để sửa/sinh lại:** `scripts/generate_bigdata_notebooks.py` (chạy `python scripts/generate_bigdata_notebooks.py --verify`).
- Code dùng chung: `src/bigdata/` (`live.py`, `artifacts.py`, `viz.py`, `notebook_runner.py`).
- Biểu đồ SVG không cần matplotlib → chạy được cả Dataproc VM lẫn local; `save_and_display()` hiển thị inline trong Jupyter và lưu vào `figures/`.
- Log real-time: `stream_command()` in từng dòng với timestamp + lưu `logs/*.log`; `run_or_replay()` phát lại artifact thật khi `DRY_RUN=True` (không bịa log).
- Bật LIVE: đổi `DRY_RUN=False` **chỉ sau** anh duyệt cluster; Scenario C cần `--run-scenario-c` + watchdog đã review/dry-run.
""", encoding="utf-8")

def sync_pipeline_notebook() -> Path:
    """Đồng bộ `scripts/Big_Data/bigdata_gcp_pipeline.ipynb` từ file .py (chuẩn # %%).

    Đây là NOTEBOOK CỦA JOB SPARK THUẦN (không phải fault tolerance A/B/C).
    Mỗi khối `# %%` trở thành 1 cell; khối đầu là Markdown tổng quan, các khối sau
    là code. Chạy lại hàm này sau khi sửa .py để hai bản không bao giờ lệch nhau.
    """
    import re
    py = find_root() / "scripts/Big_Data/bigdata_gcp_pipeline.py"
    out_ipynb = py.with_suffix(".ipynb")
    blocks = re.split(r"(?m)^# %%\s*.*$", py.read_text(encoding="utf-8"))
    cells = [md(blocks[0].strip())] + [code(b.strip()) for b in blocks[1:] if b.strip()]
    write_nb(out_ipynb, cells, "pipeline")
    return out_ipynb


def verify_and_sync(out: Path) -> None:
    """Chạy DRY-RUN 3 notebook để tạo bản .executed.ipynb có output thật.

    Đồng thời cập nhật comment/markdown cho bản .live.executed.ipynb nhưng GIỮ NGUYÊN
    output LIVE đã chụp (không chạy lại cluster, không tốn tiền).
    """
    import sys
    sys.path.insert(0, str(find_root() / "src"))
    from bigdata.notebook_runner import execute_notebook
    for name in ("00_Big_Data_Overview", "01_Cluster_Pipeline", "02_Fault_Tolerance"):
        r = execute_notebook(out / f"{name}.ipynb", out / f"{name}.executed.ipynb")
        print("VERIFY", name, r["cells_run"], r["status"], flush=True)
        assert r["status"] == "OK", f"{name} lỗi: {r['status']}"

    live_path = out / "01_Cluster_Pipeline.live.executed.ipynb"
    if live_path.exists():
        import json
        src_nb = json.loads((out / "01_Cluster_Pipeline.ipynb").read_text(encoding="utf-8"))
        live_nb = json.loads(live_path.read_text(encoding="utf-8"))
        # Có thể lệch số cell do thêm markdown "lý thuyết"; khớp code cell theo thứ tự,
        # khớp markdown theo dòng tiêu đề, chèn cell lý thuyết mới mà KHÔNG đụng output LIVE.
        live_code = [c for c in live_nb["cells"] if c["cell_type"] == "code"]
        src_code = [c for c in src_nb["cells"] if c["cell_type"] == "code"]
        assert len(live_code) == len(src_code), "Số code cell LIVE/source lệch nhau"
        live_md = {}
        for c in live_nb["cells"]:
            if c["cell_type"] == "markdown" and c.get("source"):
                live_md[c["source"][0].strip()] = c
        merged, ci = [], 0
        for sc in src_nb["cells"]:
            if sc["cell_type"] == "markdown":
                title = sc["source"][0].strip() if sc.get("source") else ""
                if title in live_md:
                    lc = live_md[title]; lc["source"] = sc["source"]; merged.append(lc)
                else:
                    merged.append({"cell_type": "markdown", "metadata": {}, "source": sc["source"]})
            else:
                lc = live_code[ci]; lc["source"] = sc["source"]; merged.append(lc); ci += 1
        live_nb["cells"] = merged
        live_path.write_text(json.dumps(live_nb, ensure_ascii=False, indent=1), encoding="utf-8")
        print("SYNC_COMMENTS", live_path.name, "(giữ nguyên", len(live_code), "code outputs LIVE)", flush=True)


if __name__ == "__main__":
    main()
    if "--verify" in sys.argv:
        verify_and_sync(find_root() / "notebooks/Big_Data")
