#!/usr/bin/env python3
"""Scenario C — NameNode restart/recovery drill (KHÔNG HA/failover).

Chạy TRÊN MASTER Dataproc, được gọi từ fault_injection_run.py qua SSH.

Ba chế độ:
  --discover <MDIR>          : fail-closed, tìm ĐÚNG 1 unit hdfs namenode
  --scenario-c <RUN> <BUCKET>: fetchImage snapshot → start watchdog độc lập →
                               mask/stop → capture lỗi có cấu trúc → restart → verify 3/0
  --watchdog <UNIT> <MDIR>   : chạy nền độc lập SSH/driver, timeout 20 phút TỪ LÚC
                               KHỞI ĐỘNG (không phụ thuộc STOP_ACK), tự unmask/start
  --self-test <DIR>          : kiểm tra capture returncode/stdout/stderr không cần systemd
"""
from __future__ import annotations
import argparse, hashlib, json, os, re, subprocess, sys, time
from datetime import datetime, timedelta, timezone
from pathlib import Path

TZ7 = timezone(timedelta(hours=7))
WATCHDOG_TIMEOUT_SEC = 20 * 60
RECOVERY_WAIT_SEC = 15 * 60

def now() -> str:
    return datetime.now(TZ7).isoformat(timespec="seconds")

def run(cmd, *, timeout=300, check=False):
    """Chạy lệnh, trả CompletedProcess; không bao giờ để exception lọt ra ngoài."""
    try:
        return subprocess.run(cmd, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=timeout)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(cmd, 124, "", "TIMEOUT")

def write_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")

def discover_unit() -> list[str]:
    p = run(["bash", "-lc",
             "systemctl list-units --type=service --all --no-pager | "
             "grep -E 'hdfs.*namenode' | grep -v -E 'secondary|zkfc|journal' || true"], timeout=120)
    return sorted(set(re.findall(r"[A-Za-z0-9@._-]+\.service", p.stdout)))

def fetch_snapshot(reports: Path, gcs_dest: str) -> dict:
    """Sao lưu fsimage bổ sung (KHÔNG phải cơ chế tự recover; recover là fsimage+edits)."""
    snap = Path("/tmp/nn_snapshot_fsimage")
    p = run(["bash", "-lc", f"sudo -u hdfs hdfs dfsadmin -fetchImage {snap}"], timeout=600)
    out = {"timestamp_utc7": now(), "command": f"hdfs dfsadmin -fetchImage {snap}",
           "returncode": p.returncode, "stdout": p.stdout[-2000:], "stderr": p.stderr[-2000:]}
    if p.returncode == 0 and snap.exists():
        run(["bash", "-lc", f"sudo chmod 644 {snap}"], timeout=60)
        out["sha256"] = hashlib.sha256(snap.read_bytes()).hexdigest()
        out["bytes"] = snap.stat().st_size
        cp = run(["gcloud", "storage", "cp", str(snap), f"{gcs_dest}/reports/nn_fsimage"], timeout=600)
        out["gcs_upload_rc"] = cp.returncode
    write_json(reports / "c_metadata_snapshot.json", out)
    return out

def parse_hdfs(text: str) -> dict:
    live = re.search(r"Live datanodes\s*\((\d+)\)", text)
    under = re.search(r"Under replicated blocks:\s*(\d+)", text)
    miss = re.search(r"Missing blocks:\s*(\d+)", text)
    return {"live_datanodes": int(live.group(1)) if live else -1,
            "under_replicated": int(under.group(1)) if under else -1,
            "missing_blocks": int(miss.group(1)) if miss else -1}

def watchdog(unit: str, mdir: Path):
    """Timeout tính từ lúc KHỞI ĐỘNG; không phụ thuộc STOP_ACK."""
    started = time.time()
    while time.time() - started < WATCHDOG_TIMEOUT_SEC:
        if (mdir / "RECOVERY_DONE").exists():
            write_json(mdir / "watchdog_result.json", {"action": "NO_ACTION", "reason": "RECOVERY_DONE", "at": now()})
            (mdir / "WATCHDOG_EXIT").write_text(now(), encoding="utf-8")
            return
        time.sleep(5)
    print("WATCHDOG_TIMEOUT -> rollback", unit, flush=True)
    run(["bash", "-lc", f"sudo systemctl unmask {unit} && sudo systemctl start {unit}"], timeout=600)
    ok = False
    deadline = time.time() + RECOVERY_WAIT_SEC
    while time.time() < deadline:
        p = run(["bash", "-lc", "hdfs dfsadmin -report"], timeout=300)
        st = parse_hdfs(p.stdout)
        if st["live_datanodes"] == 3 and st["under_replicated"] == 0:
            ok = True; break
        time.sleep(10)
    write_json(mdir / "watchdog_result.json",
               {"action": "ROLLBACK", "unit": unit, "recovery_confirmed": ok, "at": now()})
    (mdir / "WATCHDOG_EXIT").write_text(now(), encoding="utf-8")

def scenario_c(run_id: str, bucket: str):
    # /tmp/runs/<run> thuộc root (do pipeline tạo) → SSH user không mkdir được.
    # Dùng thư mục riêng user-owned, rồi upload c_* lên GCS prefix của run.
    reports = Path(f"/tmp/nn_recovery_{run_id}/reports"); reports.mkdir(parents=True, exist_ok=True)
    mdir = Path(f"/tmp/nn_watchdog_{run_id}")
    # Dọn sạch marker theo run để marker cũ không làm watchdog bỏ qua recovery
    run(["bash", "-lc", f"rm -rf {mdir} && mkdir -p {mdir}"], timeout=120)

    units = discover_unit()
    write_json(reports / "c_unit_discovery.json", {"timestamp_utc7": now(), "matches": units, "count": len(units)})
    if len(units) != 1:
        raise RuntimeError(f"Fail-closed: tìm thấy {len(units)} NameNode unit, cần đúng 1: {units}")
    unit = units[0]
    (reports / "c_unit_status.txt").write_text(unit + "\n", encoding="utf-8")
    print("NN_UNIT", unit, flush=True)

    gcs_dest = f"gs://{bucket}/runs/{run_id}"
    fetch_snapshot(reports, gcs_dest)

    # Watchdog độc lập, khởi chạy TRƯỚC khi stop
    wd_log = "/tmp/nn_watchdog.log"
    wp = run(["bash", "-lc",
              f"nohup setsid python3 /tmp/fault_namenode_recovery.py --watchdog {unit} {mdir} "
              f">{wd_log} 2>&1 & echo $!"], timeout=60)
    pid = int(wp.stdout.strip() or 0)
    write_json(reports / "c_watchdog.json", {"pid": pid, "unit": unit, "started_at_utc7": now(),
                                             "timeout_sec": WATCHDOG_TIMEOUT_SEC, "depends_on_STOP_ACK": False})

    (mdir / "STOP_ACK").write_text(now(), encoding="utf-8")  # chỉ thông tin
    run(["bash", "-lc", f"sudo systemctl mask {unit} && sudo systemctl stop {unit}"], timeout=600)
    st = run(["bash", "-lc", f"systemctl is-active {unit} || true"], timeout=120)
    active = st.stdout.strip()
    if active == "active":
        raise RuntimeError("NameNode vẫn active sau mask+stop")

    # Capture lỗi có cấu trúc (không inline $? qua gcloud.cmd)
    p = run(["hdfs", "dfs", "-ls", "/"], timeout=300)
    svc = run(["bash", "-lc", f"systemctl is-active {unit} || true"], timeout=120)
    write_json(reports / "c_hdfs_unavailable.json",
               {"timestamp_utc7": now(), "command": "hdfs dfs -ls /", "returncode": p.returncode,
                "stdout": p.stdout[-4000:], "stderr": p.stderr[-4000:], "service_state": svc.stdout.strip()})
    print("C_UNAVAILABLE_RC", p.returncode, "SERVICE", svc.stdout.strip(), flush=True)

    # Restart bằng cùng $NN_UNIT đã discover
    run(["bash", "-lc", f"sudo systemctl unmask {unit} && sudo systemctl start {unit}"], timeout=600)
    rec_txt = ""
    parsed = {"live_datanodes": -1, "under_replicated": -1, "missing_blocks": -1}
    deadline = time.time() + RECOVERY_WAIT_SEC
    while time.time() < deadline:
        r = run(["bash", "-lc", "hdfs dfsadmin -report"], timeout=300)
        rec_txt = r.stdout; parsed = parse_hdfs(rec_txt)
        if parsed["live_datanodes"] == 3 and parsed["under_replicated"] == 0:
            break
        time.sleep(10)
    (reports / "c_recovery_report.txt").write_text(rec_txt, encoding="utf-8")
    (mdir / "RECOVERY_DONE").write_text(now(), encoding="utf-8")

    # Đợi watchdog thoát và xác nhận process đã dừng trước cleanup
    wd_wait = time.time() + 90
    while time.time() < wd_wait and not (mdir / "WATCHDOG_EXIT").exists():
        time.sleep(2)
    alive = False
    if pid > 0:
        try: os.kill(pid, 0); alive = True
        except ProcessLookupError: alive = False
    write_json(reports / "c_watchdog_exit.json",
               {"pid": pid, "exit_marker": (mdir / "WATCHDOG_EXIT").exists(), "process_alive": alive, "at": now()})
    if parsed["live_datanodes"] != 3 or parsed["under_replicated"] != 0:
        raise RuntimeError(f"Fail-closed: recovery chưa xác nhận {parsed}; giữ cluster để xử lý tay")

    for f in sorted(reports.glob("c_*")):
        cp = run(["bash", "-lc", f"gcloud storage cp {f} {gcs_dest}/reports/{f.name}"], timeout=600)
        print("C_UPLOAD", f.name, cp.returncode, flush=True)
    print("C_RECOVERY_OK", parsed, flush=True)

def self_test(outdir: Path):
    p = run([sys.executable, "-c", "import sys; print('OUT'); print('ERR', file=sys.stderr); sys.exit(7)"], timeout=30)
    write_json(outdir / "c_hdfs_unavailable.json",
               {"timestamp_utc7": now(), "command": "mock_fail", "returncode": p.returncode,
                "stdout": p.stdout.strip(), "stderr": p.stderr.strip(), "service_state": "failed"})
    assert p.returncode == 7 and "ERR" in p.stderr

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--discover", action="store_true")
    ap.add_argument("--scenario-c", nargs=2, metavar=("RUN_ID", "BUCKET"))
    ap.add_argument("--watchdog", nargs=2, metavar=("NN_UNIT", "MDIR"))
    ap.add_argument("--self-test", metavar="DIR")
    a = ap.parse_args()
    if a.discover:
        print("\n".join(discover_unit()))
    elif a.scenario_c:
        scenario_c(a.scenario_c[0], a.scenario_c[1])
    elif a.watchdog:
        watchdog(a.watchdog[0], Path(a.watchdog[1]))
    elif a.self_test:
        self_test(Path(a.self_test))
        print("SELF_TEST_OK")
    else:
        ap.error("chọn một chế độ")

if __name__ == "__main__": main()
