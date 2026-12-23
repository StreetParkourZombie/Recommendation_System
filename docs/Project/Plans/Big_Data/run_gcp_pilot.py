#!/usr/bin/env python3
"""End-to-end GCP pilot runner for Big Data RecSys.

Dựng cluster mới, stage dữ liệu, submit job, export artifact lên R2/repo, xoá cluster.
Không in secret. Mọi credential R2 nằm ở local rclone config.
"""
import argparse
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

GC = r"C:/Users/PC/AppData/Local/Google/Cloud SDK/google-cloud-sdk/bin/gcloud.cmd"
RCLONE = r"C:/Users/PC/AppData/Local/hermes/cache/scratch/rclone_tool/rclone-v1.76.1-windows-amd64/rclone.exe"
RCONF = r"C:/Users/PC/AppData/Local/hermes/cache/scratch/rclone_tool/rclone.conf"
REPO = Path(r"D:/Master Exers/Big Data/Recomendation_System")
SCRATCH = Path(r"C:/Users/PC/AppData/Local/hermes/cache/scratch")
BUCKET = "dataproc-staging-asia-southeast1-98261893917-okccwev2"
PROJECT = "master-degree-518211"
REGION = "asia-southeast1"
PROPERTIES = ("hdfs:dfs.replication=3,hdfs:dfs.blocksize=134217728,"
              "spark:spark.driver.memory=6g,spark:spark.executor.memory=6g,"
              "spark:spark.executor.cores=2,spark:spark.executor.instances=3,"
              "spark:spark.sql.shuffle.partitions=200,spark:spark.default.parallelism=200,"
              "spark:spark.network.timeout=300s,spark:spark.executor.heartbeatInterval=30s")


def sh(args, timeout=1800, check=True, stdin_data=None):
    printable = " ".join(a if " " not in a else repr(a) for a in args)
    print(f"$ {printable}", flush=True)
    p = subprocess.run(args, input=stdin_data, capture_output=True, text=True, timeout=timeout)
    if check and p.returncode != 0:
        raise RuntimeError(f"FAILED rc={p.returncode}\nSTDOUT:\n{p.stdout[-2000:]}\nSTDERR:\n{p.stderr[-2000:]}")
    return p


def jout(p):
    return json.loads(p.stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", default="bigdata_gcp_002")
    ap.add_argument("--cluster", default="bigdata-gcp-002")
    ap.add_argument("--skip-cleanup", action="store_true", help="Giữ cluster để debug tay")
    args = ap.parse_args()
    RUN, CLUSTER = args.run_id, args.cluster
    master = f"{CLUSTER}-m"
    local_run = SCRATCH / "gcp_runs" / RUN
    if local_run.exists():
        shutil.rmtree(local_run)
    local_run.mkdir(parents=True, exist_ok=True)

    print(f"RUN_ID={RUN} CLUSTER={CLUSTER} BUCKET={BUCKET}", flush=True)

    # 0. Preflight
    sh([GC, "auth", "print-access-token"], timeout=120)  # chỉ verify, không print token
    sh([GC, "dataproc", "clusters", "list", f"--project={PROJECT}", f"--region={REGION}",
        "--format=value(clusterName,status.state)"], timeout=120)

    # 1. Recreate cluster from scratch
    existing = sh([GC, "dataproc", "clusters", "describe", CLUSTER, f"--project={PROJECT}",
                   f"--region={REGION}", "--format=value(status.state)"], check=False, timeout=120)
    if existing.returncode == 0:
        state = existing.stdout.strip().splitlines()[-1] if existing.stdout.strip() else "UNKNOWN"
        print(f"Existing cluster state={state}; deleting before fresh create", flush=True)
        sh([GC, "dataproc", "clusters", "delete", CLUSTER, f"--project={PROJECT}",
            f"--region={REGION}", "--quiet"], timeout=900)

    sh([GC, "dataproc", "clusters", "create", CLUSTER,
        f"--project={PROJECT}", f"--region={REGION}",
        "--master-machine-type=e2-standard-4", "--worker-machine-type=e2-highmem-2",
        "--num-workers=3", "--master-boot-disk-type=pd-balanced",
        "--master-boot-disk-size=50GB", "--worker-boot-disk-type=pd-balanced",
        "--worker-boot-disk-size=30GB", "--image-version=2.2.90-debian12",
        "--optional-components=JUPYTER", "--enable-component-gateway",
        f"--properties={PROPERTIES}",
        f"--labels=project=bigdata-recsys,run={RUN}",
        "--delete-max-age=12h", "--delete-max-idle=0", "--quiet"], timeout=1800)

    for i in range(60):
        d = jout(sh([GC, "dataproc", "clusters", "describe", CLUSTER, f"--project={PROJECT}",
                     f"--region={REGION}", "--format=json"], timeout=120))
        state = d.get("status", {}).get("state")
        print(f"cluster state={state}", flush=True)
        if state == "RUNNING":
            break
        if state == "ERROR":
            raise RuntimeError(d.get("status", {}).get("detail", "cluster ERROR")[:2500])
        time.sleep(20)
    else:
        raise RuntimeError("cluster not RUNNING after wait loop")

    # 2. Capture browser endpoints while cluster is alive
    desc = jout(sh([GC, "dataproc", "clusters", "describe", CLUSTER, f"--project={PROJECT}",
                    f"--region={REGION}", "--format=json"], timeout=120))
    zone_uri = desc.get("config", {}).get("gceClusterConfig", {}).get("zoneUri", "")
    zone = zone_uri.rstrip("/").split("/")[-1] if zone_uri else REGION + "-c"
    print("ZONE", zone, flush=True)
    ports = desc.get("config", {}).get("endpointConfig", {}).get("httpPorts", {})
    ep_file = local_run / "browser_endpoints.json"
    ep_file.write_text(json.dumps(ports, indent=2), encoding="utf-8")
    print("BROWSER ENDPOINTS:", flush=True)
    for k in ("Jupyter", "JupyterLab", "Spark History Server", "YARN ResourceManager"):
        print(f"  {k}: {ports.get(k)}", flush=True)
    print(f"  saved -> {ep_file}", flush=True)

    # 3. Upload latest code/R script to staging bucket
    py = REPO / "docs/Project/Plans/Big_Data/bigdata_gcp_pipeline.py"
    nb = REPO / "docs/Project/Plans/Big_Data/bigdata_gcp_pipeline.ipynb"
    rscript = REPO / "docs/Project/Plans/Big_Data/analysis_gcp.R"
    for src, name in [(py, "bigdata_gcp_pipeline.py"), (nb, "bigdata_gcp_pipeline.ipynb"),
                      (rscript, "analysis_gcp.R")]:
        sh([GC, "storage", "cp", str(src), f"gs://{BUCKET}/pilot/{name}"], timeout=300)

    # 4. Bootstrap master: raw HDFS + R + writable artifact dir
    boot = f"""set -e
if ! command -v Rscript >/dev/null 2>&1; then
  gcloud storage cp gs://{BUCKET}/pilot/r-base-core.deb /tmp/r-base-core.deb
  sudo dpkg -i /tmp/r-base-core.deb
fi
gcloud storage cp gs://{BUCKET}/pilot/ratings.csv /tmp/ratings.csv
gcloud storage cp gs://{BUCKET}/pilot/bigdata_gcp_pipeline.py /tmp/bigdata_gcp_pipeline.py
gcloud storage cp gs://{BUCKET}/pilot/analysis_gcp.R /tmp/analysis.R
mkdir -p /tmp/runs && chmod 777 /tmp/runs
hdfs dfs -mkdir -p /data/raw
hdfs dfs -put -f /tmp/ratings.csv /data/raw/ratings.csv
Rscript --version
hdfs dfs -ls -h /data/raw
hdfs dfsadmin -report | head -25
"""
    boot_file = SCRATCH / f"bootstrap_{RUN}.sh"
    with boot_file.open("w", encoding="utf-8", newline="\n") as f:
        f.write(boot)
    sh([GC, "storage", "cp", str(boot_file), f"gs://{BUCKET}/pilot/bootstrap_master.sh"], timeout=300)
    sh([GC, "compute", "ssh", master, f"--project={PROJECT}",
        f"--zone={zone}", "--tunnel-through-iap", "--quiet",
        "--command", "true"], timeout=300, stdin_data="y\n")
    boot_cmd = ("gcloud storage cp "
                f"gs://{BUCKET}/pilot/bootstrap_master.sh /tmp/bootstrap_master.sh "
                "&& bash /tmp/bootstrap_master.sh")
    sh([GC, "compute", "ssh", master, f"--project={PROJECT}",
        f"--zone={zone}", "--tunnel-through-iap", "--quiet",
        "--command", boot_cmd], timeout=1800)
    verify_cmd = "test -s /tmp/ratings.csv && hdfs dfs -test -e /data/raw/ratings.csv && hdfs dfs -ls -h /data/raw"
    sh([GC, "compute", "ssh", master, f"--project={PROJECT}",
        f"--zone={zone}", "--tunnel-through-iap", "--quiet",
        "--command", verify_cmd], timeout=300)
    print("BOOTSTRAP_OK", flush=True)

    # 5. Submit job async, then wait
    submit = sh([GC, "dataproc", "jobs", "submit", "pyspark",
                 f"--project={PROJECT}", f"--region={REGION}", f"--cluster={CLUSTER}",
                 "--async", "--format=value(reference.jobId)",
                 f"gs://{BUCKET}/pilot/bigdata_gcp_pipeline.py",
                 "--", "--run-id", RUN], timeout=300)
    jid = submit.stdout.strip().splitlines()[-1].strip()
    (local_run / "job_id.txt").write_text(jid, encoding="utf-8")
    print("JOB_ID", jid, flush=True)

    wait = sh([GC, "dataproc", "jobs", "wait", jid, f"--project={PROJECT}",
               f"--region={REGION}"], timeout=10800)
    (local_run / "driver_output.txt").write_text(wait.stdout + "\n" + wait.stderr, encoding="utf-8")
    jd = jout(sh([GC, "dataproc", "jobs", "describe", jid, f"--project={PROJECT}",
                  f"--region={REGION}", "--format=json"], timeout=120))
    jstate = jd.get("status", {}).get("state")
    print("JOB_STATE", jstate, flush=True)
    if jstate != "DONE":
        raise RuntimeError(f"job ended state={jstate}: {jd.get('status', {}).get('details', '')[:2000]}")

    # 6. Export artifacts: GCS -> local -> R2 -> repo
    sh([GC, "storage", "rsync", f"gs://{BUCKET}/runs/{RUN}/", str(local_run), "--recursive"],
       timeout=900)

    sh([RCLONE, "--config", RCONF, "copy", str(local_run) + "/", f"r2:runs/{RUN}/",
        "--s3-chunk-size=100M", "--s3-upload-cutoff=100M"], timeout=900)
    r2list = sh([RCLONE, "--config", RCONF, "ls", f"r2:runs/{RUN}/"], timeout=300)
    (local_run / "r2_list.txt").write_text(r2list.stdout, encoding="utf-8")
    repo_dst = REPO / "docs/Project/Main/Big_Data/runs" / RUN
    if repo_dst.exists():
        shutil.rmtree(repo_dst)
    shutil.copytree(local_run, repo_dst)
    files = [p for p in repo_dst.rglob("*") if p.is_file()]
    print("REPO_ARTIFACTS", len(files), "BYTES", sum(p.stat().st_size for p in files), flush=True)

    summary = {
        "run_id": RUN, "cluster": CLUSTER, "job_id": jid, "job_state": jstate,
        "browser_endpoints": ports, "repo_artifacts": len(files),
        "repo_bytes": sum(p.stat().st_size for p in files),
        "r2_prefix": f"r2:runs/{RUN}/", "cluster_deleted": False,
    }
    (local_run / "run_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    # 7. Cleanup
    if not args.skip_cleanup:
        sh([GC, "dataproc", "clusters", "delete", CLUSTER, f"--project={PROJECT}",
            f"--region={REGION}", "--quiet"], timeout=900)
        summary["cluster_deleted"] = True
        (local_run / "run_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        shutil.copy2(local_run / "run_summary.json", repo_dst / "run_summary.json")
        sh([RCLONE, "--config", RCONF, "copyto", str(local_run / "run_summary.json"),
            f"r2:runs/{RUN}/run_summary.json"], timeout=120)
        print("CLUSTER_DELETED", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
