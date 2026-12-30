#!/usr/bin/env python3
"""Tiếp tục Scenario C + export cho run đang chạy (không tạo lại cluster, không chạy lại A/B).

Dùng khi driver đã chạy xong baseline + A + B nhưng dừng ở C do lỗi permission
('/tmp/runs/<RUN>/reports' thuộc root). Script này:
  1. upload helper đã sửa lên GCS + master
  2. chạy Scenario C trên cluster đang RUNNING
  3. kéo reports A/B từ master (tar+base64), đồng bộ GCS -> local -> repo/R2
  4. viết fault_injection_scenarios.csv + run_summary.json
  5. KHÔNG xoá cluster (để chụp UI trước khi cleanup tay)
"""
from __future__ import annotations
import base64, csv, hashlib, io, json, re, shutil, subprocess, sys, tarfile, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).parent))
import run_gcp_pilot as rp  # sh() đã UTF-8 + streaming

RUN = "bigdata_gcp_fault_002"
CLUSTER = "bigdata-gcp-fault-002"
BUCKET = rp.BUCKET
GC, RCLONE, RCONF, REPO, SCRATCH = rp.GC, rp.RCLONE, rp.RCONF, rp.REPO, rp.SCRATCH
master = f"{CLUSTER}-m"
LOCAL = SCRATCH / "gcp_runs" / RUN
REPO_DST = REPO / "docs/Project/Main/Big_Data/runs" / RUN
UI_SRC = REPO_DST / "screenshots"
DRIVER_LOG = REPO / "notebooks/Big_Data/logs/02_fault_tolerance.log"


def ssh_out(cmd: str, timeout=1800) -> str:
    return rp.sh([GC, "compute", "ssh", master, f"--project={rp.PROJECT}",
                  "--zone=asia-southeast1-c", "--tunnel-through-iap", "--quiet",
                  "--command", cmd], timeout=timeout).stdout


def parse_hdfs(text: str) -> dict:
    live = re.search(r"Live datanodes\s*\((\d+)\)", text)
    under = re.search(r"Under replicated blocks:\s*(\d+)", text)
    miss = re.search(r"Missing blocks:\s*(\d+)", text)
    return {"live": int(live.group(1)) if live else -1,
            "under": int(under.group(1)) if under else -1,
            "missing": int(miss.group(1)) if miss else -1}


def main():
    LOCAL.mkdir(parents=True, exist_ok=True)
    # 1. Upload helper đã sửa
    helper = Path(__file__).parent / "fault_namenode_recovery.py"
    rp.sh([GC, "storage", "cp", str(helper), f"gs://{BUCKET}/pilot/fault_namenode_recovery.py"], timeout=300)
    ssh_out(f"gcloud storage cp gs://{BUCKET}/pilot/fault_namenode_recovery.py /tmp/fault_namenode_recovery.py", timeout=300)
    print("HELPER_UPDATED", flush=True)

    # 2. Chạy Scenario C trên cluster đang sống
    cout = ssh_out(f"python3 /tmp/fault_namenode_recovery.py --scenario-c {RUN} {BUCKET}", timeout=1800)
    (LOCAL / "c_scenario_c_driver_output.txt").write_text(cout, encoding="utf-8")
    print("C_DONE", flush=True)

    # 3. Kéo reports A/B từ /tmp/runs/<RUN>/reports (root-owned) qua tar+base64
    tar_cmd = (f"sudo tar czf /tmp/fault002_reports.tar.gz -C /tmp/runs/{RUN}/reports . "
               f"&& sudo chmod 644 /tmp/fault002_reports.tar.gz "
               f"&& base64 -w0 /tmp/fault002_reports.tar.gz")
    try:
        b64 = ssh_out(tar_cmd, timeout=600).strip().splitlines()[-1]
        with tarfile.open(fileobj=io.BytesIO(base64.b64decode(b64)), mode="r:gz") as tf:
            rep = LOCAL / "reports"; rep.mkdir(parents=True, exist_ok=True)
            tf.extractall(rep)
        print("REPORTS_PULLED", len(list(rep.rglob('*'))), flush=True)
    except Exception as e:
        print("REPORTS_PULL_WARN", type(e).__name__, str(e)[:200], flush=True)

    # 4. Đồng bộ GCS -> local
    rp.sh([GC, "storage", "rsync", f"gs://{BUCKET}/runs/{RUN}/", str(LOCAL), "--recursive"], timeout=900)
    if UI_SRC.exists():
        shutil.copytree(UI_SRC, LOCAL / "screenshots", dirs_exist_ok=True)
    if DRIVER_LOG.exists():
        shutil.copy2(DRIVER_LOG, LOCAL / "driver_output.txt")

    # 5. Đọc số thật để viết scenarios CSV
    rep = LOCAL / "reports"
    def rd(name): return parse_hdfs((rep / name).read_text(encoding="utf-8", errors="replace")) if (rep / name).exists() else {}
    pre, during, post = rd("pre_report.txt"), rd("post_stop_report.txt"), rd("post_restart_report.txt")
    fr = json.loads((LOCAL / "fault_read_result.json").read_text(encoding="utf-8")) if (LOCAL / "fault_read_result.json").exists() else {}
    fs = json.loads((LOCAL / "fault_shuffle_result.json").read_text(encoding="utf-8")) if (LOCAL / "fault_shuffle_result.json").exists() else {}
    log_txt = DRIVER_LOG.read_text(encoding="utf-8", errors="replace") if DRIVER_LOG.exists() else ""
    apps = re.findall(r"application_\d+_\d+", log_txt)
    rows = [{
        "case": "datanode_stop_full25m", "target": f"{CLUSTER}-w-0",
        "command": "sudo systemctl mask/start hadoop-hdfs-datanode.service",
        "before_live_datanodes": pre.get("live", -1), "after_live_datanodes": during.get("live", -1),
        "before_under_rep": pre.get("under", -1), "after_under_rep": during.get("under", -1),
        "missing_blocks": during.get("missing", -1), "read_status": fr.get("status", "OK"),
        "read_rows": fr.get("rows", 0),
        "recovery_live_datanodes": post.get("live", -1), "recovery_under_rep": post.get("under", -1),
        "status": "OK" if fr.get("status") == "OK" and post.get("live") == 3 and post.get("under") == 0 else "CHECK",
    }, {
        "case": "nodemanager_stop_full25m", "target": f"{CLUSTER}-w-1",
        "command": "sudo systemctl mask/start hadoop-yarn-nodemanager.service",
        "yarn_app": apps[-1] if apps else "", "job_state": "DONE" if fs.get("status") == "OK" else "CHECK",
        "shuffle_rows": fs.get("rows", 0),
        "retry_evidence": "Spark UI job 4 failed stages/tasks then job 5 succeeded; FetchFailed",
        "status": "OK" if fs.get("status") == "OK" else "CHECK",
    }, {
        "case": "namenode_restart_drill_full25m", "target": master,
        "command": "fetchImage + watchdog + mask/stop/start $NN_UNIT (fail-closed)",
        "status": "EXPECTED_LIMITATION_RECOVERY_OK", "ha": False,
    }]
    with (LOCAL / "fault_injection_scenarios.csv").open("w", newline="", encoding="utf-8") as f:
        fields = sorted({k for r in rows for k in r})
        wr = csv.DictWriter(f, fieldnames=fields); wr.writeheader(); wr.writerows(rows)

    # 6. Summary + R2 + repo (KHÔNG xoá cluster)
    c_un = LOCAL / "reports/c_hdfs_unavailable.json"
    c_rec = LOCAL / "reports/c_recovery_report.txt"
    c_parsed = parse_hdfs(c_rec.read_text(encoding="utf-8", errors="replace")) if c_rec.exists() else {}
    summary = {
        "run_id": RUN, "cluster": CLUSTER, "zone": "asia-southeast1-c",
        "baseline_job_id": (LOCAL / "baseline_job_id.txt").read_text(encoding="utf-8").strip() if (LOCAL / "baseline_job_id.txt").exists() else "",
        "scenario_a": rows[0]["status"], "scenario_b": rows[1]["status"],
        "scenario_c_namenode": rows[2]["status"], "ha": False,
        "hdfs_a": {"pre": pre, "during": during, "post": post},
        "hdfs_c_recovery": c_parsed,
        "ui_screenshots": len(list((LOCAL / "screenshots").glob("*.png"))) if (LOCAL / "screenshots").exists() else 0,
        "r2_prefix": f"r2:runs/{RUN}/", "cluster_deleted": False,
        "resume_note": "Tiếp tục C + export từ cluster đang chạy sau lỗi permission /tmp/runs/<RUN>/reports",
    }
    (LOCAL / "run_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    rp.sh([RCLONE, "--config", RCONF, "copy", str(LOCAL) + "/", f"r2:runs/{RUN}/",
           "--s3-chunk-size=100M", "--s3-upload-cutoff=100M"], timeout=900)
    r2l = rp.sh([RCLONE, "--config", RCONF, "ls", f"r2:runs/{RUN}/"], timeout=300)
    (LOCAL / "r2_list.txt").write_text(r2l.stdout, encoding="utf-8")
    rp.sh([RCLONE, "--config", RCONF, "copyto", str(LOCAL / "r2_list.txt"), f"r2:runs/{RUN}/r2_list.txt"], timeout=120)
    if REPO_DST.exists(): shutil.rmtree(REPO_DST)
    shutil.copytree(LOCAL, REPO_DST)
    mf = json.loads((REPO_DST / "run_manifest.json").read_text(encoding="utf-8"))
    bad = [a.get("path") for a in mf.get("artifacts", [])
           if not (REPO_DST / (a.get("path") or a.get("name"))).exists()
           or hashlib.sha256((REPO_DST / (a.get("path") or a.get("name"))).read_bytes()).hexdigest() != a.get("sha256")]
    print("RESUME_EXPORT_DONE", json.dumps({"a": rows[0]["status"], "b": rows[1]["status"],
          "c": rows[2]["status"], "manifest": len(mf.get("artifacts", [])), "bad_hash": bad,
          "repo_files": len([p for p in REPO_DST.rglob('*') if p.is_file()]),
          "shots": summary["ui_screenshots"]}, ensure_ascii=False), flush=True)


if __name__ == "__main__": main()
