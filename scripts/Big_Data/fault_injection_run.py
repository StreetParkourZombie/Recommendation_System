#!/usr/bin/env python3
"""Full-25M fault-tolerance injection runner (DataNode + NodeManager).

Review/approved execution only. Uses separate cluster/run id; never touches bigdata_gcp_001/002.
"""
import argparse
import atexit
import csv
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import run_gcp_pilot as rp  # noqa: E402

GC = rp.GC
RCLONE = rp.RCLONE
RCONF = rp.RCONF
REPO = rp.REPO
SCRATCH = rp.SCRATCH
BUCKET = rp.BUCKET
PROJECT = rp.PROJECT
REGION = rp.REGION
PROPERTIES = rp.PROPERTIES
sh = rp.sh


def ssh_out(master, zone, cmd, timeout=600, retries=5):
    """gcloud.cmd/Plink trên Windows đôi khi crash rc=3221225477 dù lệnh remote đã chạy."""
    for i in range(retries):
        try:
            return sh([GC, "compute", "ssh", master, f"--project={PROJECT}",
                       f"--zone={zone}", "--tunnel-through-iap", "--quiet",
                       "--command", cmd], timeout=timeout).stdout
        except RuntimeError as e:
            msg = str(e)
            transient = ("rc=3221225477" in msg
                         or "Remote side unexpectedly closed network connection" in msg)
            if transient and i + 1 < retries:
                print(f"SSH_TRANSIENT_RETRY {i+1}/{retries}", flush=True)
                time.sleep(5)
                continue
            raise


def daemon_unit(host, zone, pattern):
    txt = ssh_out(host, zone,
                  "systemctl list-units --type=service --all --no-pager | "
                  f"grep -E '{pattern}' | head -5", timeout=300)
    units = re.findall(r"[A-Za-z0-9@._-]+\.service", txt)
    if not units:
        raise RuntimeError(f"Không tìm thấy systemd unit khớp {pattern} trên {host}: {txt[:400]}")
    print(f"UNIT {host} {pattern} -> {units[0]}", flush=True)
    return units[0]


def submit_async(cluster, gcs_py, run_id, tag):
    p = sh([GC, "dataproc", "jobs", "submit", "pyspark",
            f"--project={PROJECT}", f"--region={REGION}", f"--cluster={cluster}",
            "--async", "--format=value(reference.jobId)", gcs_py,
            "--", "--run-id", run_id], timeout=300)
    jid = p.stdout.strip().splitlines()[-1].strip()
    (LOCAL / f"{tag}_job_id.txt").write_text(jid, encoding="utf-8")
    print(f"{tag.upper()}_JOB_ID {jid}", flush=True)
    return jid


def wait_job(jid, tag):
    p = sh([GC, "dataproc", "jobs", "wait", jid, f"--project={PROJECT}",
           f"--region={REGION}"], timeout=10800)
    (LOCAL / f"{tag}_driver_output.txt").write_text((p.stdout or "") + "\n" + (p.stderr or ""),
                                                    encoding="utf-8")
    d = json.loads(sh([GC, "dataproc", "jobs", "describe", jid,
                       f"--project={PROJECT}", f"--region={REGION}",
                       "--format=json"], timeout=120).stdout)
    state = d.get("status", {}).get("state")
    print(f"{tag.upper()}_JOB_STATE {state}", flush=True)
    return state


def parse_report(txt):
    live = re.search(r"Live datanodes \((\d+)\)", txt)
    under = re.search(r"Under replicated blocks:\s*(\d+)", txt)
    missing = re.search(r"Missing blocks:\s*(\d+)", txt)
    return {
        "live_datanodes": int(live.group(1)) if live else -1,
        "under_replicated": int(under.group(1)) if under else -1,
        "missing_blocks": int(missing.group(1)) if missing else -1,
    }


def snap(master, zone, name):
    cmd = ("hdfs dfsadmin -report && echo '=== FSCK SUMMARY ===' && "
           "hdfs fsck / && echo '=== FSCK ONE BLOCK ===' && "
           "FIRST=$(hdfs dfs -ls /data/curated/ratings 2>/dev/null | awk '/part-/ {print $NF; exit}') && "
           "if [ -n \"$FIRST\" ]; then hdfs fsck \"$FIRST\" -files -blocks -locations; fi")
    txt = ssh_out(master, zone, cmd, timeout=900)
    (REPORTS / name).write_text(txt, encoding="utf-8")
    return parse_report(txt)


def main():
    global LOCAL, REPORTS
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", default="bigdata_gcp_fault_001")
    ap.add_argument("--cluster", default="bigdata-gcp-fault-001")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--zone", default=None, help="Ép zone nếu regional placement stockout, ví dụ asia-southeast1-c")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--preflight-only", action="store_true")
    ap.add_argument("--skip-nodemanager", action="store_true")
    ap.add_argument("--run-scenario-c", action="store_true",
                    help="Chạy NameNode restart/recovery drill (KHÔNG HA); bắt buộc --skip-cleanup")
    ap.add_argument("--skip-cleanup", action="store_true")
    ap.add_argument("--replication-wait-sec", type=int, default=900)
    args = ap.parse_args()
    if args.run_scenario_c and not args.skip_cleanup:
        raise RuntimeError("--run-scenario-c bắt buộc đi kèm --skip-cleanup để giữ cluster nếu rollback fail-closed")
    RUN, CLUSTER, W = args.run_id, args.cluster, args.workers
    master = f"{CLUSTER}-m"
    LOCAL = SCRATCH / "gcp_runs" / RUN
    REPORTS = LOCAL / "reports"
    repo_dst = REPO / "docs/Project/Main/Big_Data/runs" / RUN

    print(f"FAULT_RUN={RUN} CLUSTER={CLUSTER} WORKERS={W}", flush=True)
    # Preflight
    sh([GC, "auth", "print-access-token"], timeout=120)
    proj = sh([GC, "config", "get-value", "project"], timeout=120).stdout.strip()
    if proj != PROJECT:
        raise RuntimeError(f"Sai project {proj}")
    existing = sh([GC, "dataproc", "clusters", "describe", CLUSTER,
                   f"--project={PROJECT}", f"--region={REGION}",
                   "--format=value(status.state)"], check=False, timeout=120)
    exists = existing.returncode == 0
    local_stale = LOCAL.exists() and any(LOCAL.iterdir())
    repo_stale = repo_dst.exists() and any(repo_dst.iterdir())
    if (exists or local_stale or repo_stale) and not args.force:
        raise RuntimeError("Cluster/scratch/repo cùng tên đã tồn tại; dùng --force nếu chắc chắn.")
    for f in (RCLONE, RCONF,
              REPO / "scripts/Big_Data/bigdata_gcp_pipeline.py",
              REPO / "scripts/Big_Data/fault_read_25m.py",
              REPO / "scripts/Big_Data/fault_shuffle_25m.py",
          REPO / "scripts/Big_Data/fault_namenode_recovery.py"):
        if not Path(f).is_file():
            raise RuntimeError(f"Thiếu file: {f}")
    sh([RCLONE, "--config", RCONF, "lsd", "r2:"], timeout=120)
    print("PREFLIGHT_OK", flush=True)
    if args.preflight_only:
        return

    if LOCAL.exists():
        shutil.rmtree(LOCAL)
    LOCAL.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)
    if exists:
        sh([GC, "dataproc", "clusters", "delete", CLUSTER, f"--project={PROJECT}",
            f"--region={REGION}", "--quiet"], timeout=900)

    create_args = [GC, "dataproc", "clusters", "create", CLUSTER,
                   f"--project={PROJECT}", f"--region={REGION}"]
    if args.zone:
        create_args.append(f"--zone={args.zone}")
    sh(create_args + [
        "--master-machine-type=e2-standard-4", "--worker-machine-type=e2-highmem-2",
        f"--num-workers={W}", "--master-boot-disk-type=pd-balanced",
        "--master-boot-disk-size=50GB", "--worker-boot-disk-type=pd-balanced",
        "--worker-boot-disk-size=30GB", "--image-version=2.2.90-debian12",
        "--optional-components=JUPYTER", "--enable-component-gateway",
        f"--properties={PROPERTIES}", f"--labels=project=bigdata-recsys,run={RUN}",
        "--delete-max-age=12h", "--delete-max-idle=0", "--quiet"], timeout=1800)

    for _ in range(60):
        d = json.loads(sh([GC, "dataproc", "clusters", "describe", CLUSTER,
                           f"--project={PROJECT}", f"--region={REGION}",
                           "--format=json"], timeout=120).stdout)
        state = d.get("status", {}).get("state")
        print("CLUSTER_STATE", state, flush=True)
        if state == "RUNNING":
            break
        if state == "ERROR":
            raise RuntimeError(d.get("status", {}).get("detail", "")[:2000])
        time.sleep(20)
    else:
        raise RuntimeError("cluster not RUNNING")

    active = {"cluster": CLUSTER}
    def emergency_cleanup():
        if not active["cluster"] or args.skip_cleanup:
            return
        print("EMERGENCY_CLEANUP", flush=True)
        sh([GC, "dataproc", "clusters", "delete", active["cluster"],
            f"--project={PROJECT}", f"--region={REGION}", "--quiet"],
           check=False, timeout=900)
    atexit.register(emergency_cleanup)

    desc = json.loads(sh([GC, "dataproc", "clusters", "describe", CLUSTER,
                          f"--project={PROJECT}", f"--region={REGION}",
                          "--format=json"], timeout=120).stdout)
    zone = desc["config"]["gceClusterConfig"]["zoneUri"].rstrip("/").split("/")[-1]
    ports = desc.get("config", {}).get("endpointConfig", {}).get("httpPorts", {})
    (LOCAL / "browser_endpoints.json").write_text(json.dumps(ports, indent=2), encoding="utf-8")
    print("ZONE", zone, "JUPYTER", ports.get("Jupyter"), flush=True)

    # Upload code + helper jobs
    plans = REPO / "scripts/Big_Data"
    for name in ("bigdata_gcp_pipeline.py", "bigdata_gcp_pipeline.ipynb",
                 "analysis_gcp.R", "fault_read_25m.py", "fault_shuffle_25m.py",
                 "fault_namenode_recovery.py"):
        sh([GC, "storage", "cp", str(plans / name), f"gs://{BUCKET}/pilot/{name}"], timeout=300)

    boot = f"""set -e
if ! command -v Rscript >/dev/null 2>&1; then
  gcloud storage cp gs://{BUCKET}/pilot/r-base-core.deb /tmp/r-base-core.deb
  sudo dpkg -i /tmp/r-base-core.deb
fi
gcloud storage cp gs://{BUCKET}/pilot/ratings.csv /tmp/ratings.csv
gcloud storage cp gs://{BUCKET}/pilot/analysis_gcp.R /tmp/analysis.R
mkdir -p /tmp/runs && chmod 777 /tmp/runs
hdfs dfs -mkdir -p /data/raw
hdfs dfs -put -f /tmp/ratings.csv /data/raw/ratings.csv
Rscript --version
hdfs dfs -ls -h /data/raw
"""
    bf = SCRATCH / f"bootstrap_fault_{RUN}.sh"
    with bf.open("w", encoding="utf-8", newline="\n") as f:
        f.write(boot)
    sh([GC, "storage", "cp", str(bf), f"gs://{BUCKET}/pilot/bootstrap_fault.sh"], timeout=300)
    sh([GC, "compute", "ssh", master, f"--project={PROJECT}", f"--zone={zone}",
        "--tunnel-through-iap", "--quiet", "--command",
        f"gcloud storage cp gs://{BUCKET}/pilot/bootstrap_fault.sh /tmp/bootstrap_fault.sh && bash /tmp/bootstrap_fault.sh"],
       timeout=1800)
    ssh_out(master, zone, f"gcloud storage cp gs://{BUCKET}/pilot/fault_namenode_recovery.py /tmp/fault_namenode_recovery.py", timeout=300)
    ssh_out(master, zone, "test -s /tmp/ratings.csv && hdfs dfs -test -e /data/raw/ratings.csv && hdfs dfs -ls -h /data/raw", timeout=300)
    print("BOOTSTRAP_OK", flush=True)

    rows = []
    # Baseline full 25M pipeline
    pre = snap(master, zone, "pre_report.txt")
    jid = submit_async(CLUSTER, f"gs://{BUCKET}/pilot/bigdata_gcp_pipeline.py", RUN, "baseline")
    baseline_state = wait_job(jid, "baseline")
    if baseline_state != "DONE":
        raise RuntimeError(f"baseline pipeline failed: {baseline_state}")

    # Scenario A: stop w-0
    w0 = f"{CLUSTER}-w-0"
    dn_unit = daemon_unit(w0, zone, "hadoop.*datanode|datanode")
    dn_check = ssh_out(w0, zone,
        f"sudo systemctl mask {dn_unit} && sudo systemctl stop {dn_unit} && "
        f"echo ACTIVE=$(systemctl is-active {dn_unit}) && "
        "echo DPID=$(pgrep -fc 'org.apache.hadoop.hdfs.server.datanode.DataNode' || true)", timeout=300)
    (REPORTS / "datanode_stop_unit_status.txt").write_text(dn_check, encoding="utf-8")
    print("DN_UNIT_STATUS", dn_check.strip()[-300:], flush=True)
    if "ACTIVE=active" in dn_check:
        raise RuntimeError(f"DataNode vẫn active sau mask+stop: {dn_check[-400:]}")
    during = None
    for _ in range(max(1, args.replication_wait_sec // 20)):
        during = snap(master, zone, "post_stop_report.txt")
        print(f"STOP_WAIT live={during['live_datanodes']} under={during['under_replicated']}", flush=True)
        if during["live_datanodes"] == W - 1 and during["under_replicated"] > 0:
            break
        time.sleep(20)
    read_jid = submit_async(CLUSTER, f"gs://{BUCKET}/pilot/fault_read_25m.py", RUN, "read_during_failure")
    read_state = wait_job(read_jid, "read_during_failure")
    (REPORTS / "read_during_failure.txt").write_text(
        (LOCAL / "read_during_failure_driver_output.txt").read_text(encoding="utf-8"), encoding="utf-8")

    sh([GC, "compute", "ssh", w0, f"--project={PROJECT}", f"--zone={zone}",
        "--tunnel-through-iap", "--quiet",
        "--command", f"sudo systemctl unmask {dn_unit} && sudo systemctl start {dn_unit}"], timeout=300)
    after = None
    for _ in range(max(1, args.replication_wait_sec // 20)):
        after = snap(master, zone, "post_restart_report.txt")
        if after["live_datanodes"] == W and after["under_replicated"] == 0:
            break
        time.sleep(20)
    a_status = "OK" if (during and during["live_datanodes"] == W - 1
                        and during["under_replicated"] > 0
                        and during["missing_blocks"] == 0
                        and read_state == "DONE"
                        and after and after["live_datanodes"] == W
                        and after["under_replicated"] == 0) else "FAILED"
    rows.append({
        "case": "datanode_stop_full25m", "target": w0,
        "command": f"sudo systemctl stop/start {dn_unit}",
        "before_live_datanodes": pre["live_datanodes"], "after_live_datanodes": during["live_datanodes"],
        "before_under_rep": pre["under_replicated"], "after_under_rep": during["under_replicated"],
        "missing_blocks": during["missing_blocks"], "read_status": read_state,
        "recovery_live_datanodes": after["live_datanodes"] if after else -1,
        "recovery_under_rep": after["under_replicated"] if after else -1,
        "status": a_status,
    })

    # Scenario B: NodeManager stop on w-1
    b_status = "SKIPPED"
    if not args.skip_nodemanager:
        w1 = f"{CLUSTER}-w-1"
        nm_unit = daemon_unit(w1, zone, "hadoop.*nodemanager|nodemanager")
        sh_job = submit_async(CLUSTER, f"gs://{BUCKET}/pilot/fault_shuffle_25m.py", RUN, "nodemanager_shuffle")
        apps = []
        yarn_txt = ""
        for _ in range(20):
            yarn_txt = ssh_out(master, zone, "yarn application -list -appStates RUNNING 2>&1 || true", timeout=300)
            apps = re.findall(r"application_\d+_\d+", yarn_txt)
            if apps:
                break
            time.sleep(6)
        (REPORTS / "yarn_running_before_kill.txt").write_text(yarn_txt, encoding="utf-8")
        ssh_out(w1, zone, f"sudo systemctl mask {nm_unit} && sudo systemctl stop {nm_unit}", timeout=300)
        nm_state = wait_job(sh_job, "nodemanager_shuffle")
        yarn_after = ssh_out(master, zone, "yarn application -list -appStates ALL 2>&1 | head -20 || true", timeout=300)
        (REPORTS / "yarn_after_kill.txt").write_text(yarn_after, encoding="utf-8")
        ssh_out(w1, zone, f"sudo systemctl unmask {nm_unit} && sudo systemctl start {nm_unit}", timeout=300)
        b_status = "OK" if nm_state == "DONE" else "FAILED"
        rows.append({
            "case": "nodemanager_stop_full25m", "target": w1,
            "command": f"sudo systemctl stop/start {nm_unit}",
            "yarn_app": apps[0] if apps else "",
            "job_state": nm_state, "status": b_status,
        })

    # Scenario C: NameNode restart/recovery drill (KHÔNG HA) — watchdog chạy trên master
    c_status = "NOT_RUN_NO_HA"
    if args.run_scenario_c:
        cout = ssh_out(master, zone,
                       f"python3 /tmp/fault_namenode_recovery.py --scenario-c {RUN} {BUCKET}",
                       timeout=1800)
        (REPORTS / "c_scenario_c_driver_output.txt").write_text(cout, encoding="utf-8")
        c_status = "EXPECTED_LIMITATION_RECOVERY_OK"
        rows.append({
            "case": "namenode_restart_drill_full25m", "target": master,
            "command": "fetchImage + watchdog + mask/stop/start $NN_UNIT (fail-closed)",
            "status": c_status, "ha": False,
        })
        print("SCENARIO_C", c_status, flush=True)

    log_path = LOCAL / "fault_injection_scenarios.csv"
    with log_path.open("w", newline="", encoding="utf-8") as f:
        fieldnames = sorted({k for r in rows for k in r})
        wr = csv.DictWriter(f, fieldnames=fieldnames)
        wr.writeheader(); wr.writerows(rows)

    # Export
    sh([GC, "storage", "rsync", f"gs://{BUCKET}/runs/{RUN}/", str(LOCAL), "--recursive"], timeout=900)
    shutil.copy2(log_path, LOCAL / "fault_injection_scenarios.csv")
    shutil.copytree(REPORTS, LOCAL / "reports", dirs_exist_ok=True)
    sh([RCLONE, "--config", RCONF, "copy", str(LOCAL) + "/", f"r2:runs/{RUN}/",
        "--s3-chunk-size=100M", "--s3-upload-cutoff=100M"], timeout=900)
    r2list = sh([RCLONE, "--config", RCONF, "ls", f"r2:runs/{RUN}/"], timeout=300)
    (LOCAL / "r2_list.txt").write_text(r2list.stdout, encoding="utf-8")
    if repo_dst.exists():
        shutil.rmtree(repo_dst)
    shutil.copytree(LOCAL, repo_dst)
    files = [p for p in repo_dst.rglob("*") if p.is_file()]
    summary = {
        "run_id": RUN, "cluster": CLUSTER, "workers": W, "zone": zone,
        "baseline_job_id": LOCAL / "baseline_job_id.txt",
        "baseline_state": baseline_state, "scenario_a": a_status, "scenario_b": b_status,
        "scenario_c_namenode": c_status,
        "repo_files": len(files), "r2_prefix": f"r2:runs/{RUN}/",
        "browser_endpoints": ports, "cluster_deleted": False,
    }
    summary["baseline_job_id"] = (LOCAL / "baseline_job_id.txt").read_text(encoding="utf-8").strip()
    (LOCAL / "run_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    shutil.copy2(LOCAL / "run_summary.json", repo_dst / "run_summary.json")

    if not args.skip_cleanup:
        sh([GC, "dataproc", "clusters", "delete", CLUSTER, f"--project={PROJECT}",
            f"--region={REGION}", "--quiet"], timeout=900)
        active["cluster"] = None
        summary["cluster_deleted"] = True
        (LOCAL / "run_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        shutil.copy2(LOCAL / "run_summary.json", repo_dst / "run_summary.json")
        sh([RCLONE, "--config", RCONF, "copyto", str(LOCAL / "run_summary.json"),
            f"r2:runs/{RUN}/run_summary.json"], timeout=120)
        print("CLUSTER_DELETED", flush=True)
    print("FAULT_RUN_DONE", json.dumps({"a": a_status, "b": b_status, "c": c_status}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
