# %% [markdown]
# # Big Data GCP pilot — Recommender System (Spark + HDFS RF=3 + R + R2)
# Chạy trên Dataproc. RUN_ID truyền qua `--run-id`; mặc định `bigdata_gcp_001`.
# Raw ratings được stage sẵn tại HDFS `/data/raw/ratings.csv`.

# %% [code]
from pathlib import Path
import csv, datetime, hashlib, json, math, subprocess, configparser, sys

RUN_ID = "bigdata_gcp_001"
for _i, _a in enumerate(sys.argv):
    if _a == "--run-id" and _i + 1 < len(sys.argv):
        RUN_ID = sys.argv[_i + 1]
    elif _a.startswith("--run-id="):
        RUN_ID = _a.split("=", 1)[1]
print("ARG RUN_ID", RUN_ID)
ART = Path("/tmp/runs") / RUN_ID
ART.mkdir(parents=True, exist_ok=True)
HDFS_RAW = "/data/raw/ratings.csv"
HDFS_CURATED = "/data/curated/ratings"
HDFS_GOLD = "/data/gold"
HDFS_RUN = f"/runs/{RUN_ID}"
RCLONE_CONF = Path("/tmp/rclone.conf")
RSCRIPT = Path("/tmp/analysis.R")
R2_BUCKET = "raw"
print("ART", ART, "HDFS_RAW", HDFS_RAW, "RUN", RUN_ID)

# %% [code]
def log_event(event, **kw):
    rec = {"ts": datetime.datetime.utcnow().isoformat() + "Z", "event": event}
    rec.update(kw)
    with (ART / "journal.ndjson").open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

def sha256p(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def hdfs(*args, check=True):
    cmd = ["hdfs", "dfs", *args]
    return subprocess.run(cmd, check=check, capture_output=True, text=True)

log_event("start", run_id=RUN_ID, platform="dataproc")

# %% [code]
from pyspark.sql import SparkSession, functions as F, Window
import pyspark

spark = (SparkSession.builder.appName("BigDataRecsysGcpPilot")
         .config("spark.sql.shuffle.partitions", "200")
         .getOrCreate())
spark.sparkContext.setLogLevel("ERROR")
print("Spark", spark.version, "master", spark.sparkContext.master)
log_event("spark_started", version=spark.version, master=spark.sparkContext.master)

# %% [code]
ratings = (spark.read.option("header", "true").option("inferSchema", "true")
           .csv(HDFS_RAW)
           .select(F.col("userId").cast("int"), F.col("movieId").cast("int"),
                   F.col("rating").cast("double"), F.col("timestamp").cast("long")))
ratings.write.mode("overwrite").parquet(HDFS_CURATED)
rows_before = ratings.count()
print("CURATED rows", rows_before)
log_event("curated_written", rows=rows_before, path=HDFS_CURATED)

# %% [code]
schema_cols = ["userId", "movieId", "rating", "timestamp"]
bad_rows = ratings.filter(
    F.col("userId").isNull() | F.col("movieId").isNull() |
    F.col("rating").isNull() | F.col("timestamp").isNull() |
    (F.col("rating") < F.lit(0.5)) | (F.col("rating") > F.lit(5.0)) |
    (F.col("timestamp") < F.lit(0))
)
rows_rejected = bad_rows.count()
bad_rows.limit(10000).write.mode("overwrite").csv(str(ART / "quarantine"))
validation = {
    "schema": schema_cols,
    "rows_before": rows_before,
    "rows_rejected": rows_rejected,
    "rules": ["not_null", "rating in [0.5,5.0]", "timestamp >= 0"],
    "note": "quarantine là dòng bị loại; không retry mù",
}
(ART / "validation_summary.json").write_text(json.dumps(validation, indent=2), encoding="utf-8")
print("VALIDATION", validation)
log_event("validation_written", rejected=rows_rejected)

# %% [code]
w = Window.partitionBy("userId").orderBy(F.col("timestamp").desc(), F.col("movieId").asc())
r = ratings.withColumn("rn", F.row_number().over(w))
train_loo = r.filter(F.col("rn") > 1).drop("rn")
test_loo = r.filter(F.col("rn") == 1).drop("rn")

rs = ratings.withColumn("is_test", F.rand(42) > F.lit(0.8))
train_rand = rs.filter(~F.col("is_test")).drop("is_test")
test_rand = rs.filter(F.col("is_test")).drop("is_test")

cut = ratings.select(F.expr("percentile_approx(timestamp, 0.8)")).first()[0]
train_temp = ratings.filter(F.col("timestamp") <= F.lit(cut))
test_temp = ratings.filter(F.col("timestamp") > F.lit(cut))

splits = {
    "random80_20": (train_rand, test_rand),
    "temporal_global": (train_temp, test_temp),
    "leave_one_out": (train_loo, test_loo),
}
for name, (tr, te) in splits.items():
    tr.write.mode("overwrite").parquet(f"{HDFS_GOLD}/{name}/train")
    te.write.mode("overwrite").parquet(f"{HDFS_GOLD}/{name}/test")
    print("GOLD", name, "train", tr.count(), "test", te.count())
log_event("splits_written", splits=list(splits))

# %% [code]
import pandas as pd
from pyspark.ml.recommendation import ALS
from pyspark.sql.types import DoubleType

def _ndcg(recs, rel):
    if not rel:
        return 0.0
    rel_set = set(rel)
    dcg = sum(1.0 / math.log2(i + 2) for i, m in enumerate(recs) if m in rel_set)
    idcg = sum(1.0 / math.log2(i + 2) for i in range(min(len(rel_set), 10)))
    return dcg / idcg if idcg > 0 else 0.0

ndcg_udf = F.udf(_ndcg, DoubleType())
frames = []

for split_name, (tr, te) in splits.items():
    rel = (te.filter(F.col("rating") >= 4.0)
             .groupBy("userId").agg(F.collect_set("movieId").alias("rel")))
    if rel.rdd.isEmpty():
        continue

    # Spark 3.x/4.x ALS dùng userCol/itemCol; bản cũ 2.x dùng userIdCol/itemIdCol.
    id_kwargs = (dict(userCol="userId", itemCol="movieId")
                 if not pyspark.__version__.startswith("2.")
                 else dict(userIdCol="userId", itemIdCol="movieId"))
    als = (ALS(ratingCol="rating", rank=10, maxIter=10, regParam=0.1,
               seed=42, coldStartStrategy="drop", **id_kwargs).fit(tr))
    top = (als.recommendForAllUsers(10)
           .select("userId", F.expr("transform(recommendations, x -> x.movieId)").alias("recs")))
    pop_ids = [int(x.movieId) for x in (tr.groupBy("movieId").count()
               .orderBy(F.desc("count"), F.asc("movieId")).limit(10).collect())]
    pop = rel.select("userId").withColumn(
        "recs", F.array(*[F.lit(m) for m in pop_ids]))

    for model_name, df_top in (("ALS", top), ("MostPopular", pop)):
        scored = df_top.join(F.broadcast(rel), "userId").withColumn(
            "ndcg", ndcg_udf(F.col("recs"), F.col("rel")))
        rows = scored.select("userId", "ndcg").collect()
        pdf = pd.DataFrame([(int(x.userId), float(x.ndcg)) for x in rows],
                           columns=["user_id", "ndcg"])
        pdf.insert(0, "model", model_name)
        pdf.insert(0, "split", split_name)
        frames.append(pdf)
        print(split_name, model_name, "users", len(pdf),
              "mean NDCG@10", round(pdf.ndcg.mean(), 6))
        log_event("model_scored", split=split_name, model=model_name, users=len(pdf))

# %% [code]
metrics = pd.concat(frames, ignore_index=True)
metrics.to_csv(ART / "metrics.csv", index=False)
summary = (metrics.groupby(["split", "model"]).ndcg
           .agg(["mean", "count"]).reset_index().to_dict("records"))
(ART / "metrics.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
hdfs("-mkdir", "-p", HDFS_RUN)
hdfs("-put", "-f", str(ART / "metrics.csv"), f"{HDFS_RUN}/metrics.csv")
hdfs("-put", "-f", str(ART / "metrics.json"), f"{HDFS_RUN}/metrics.json")
print(json.dumps(summary, indent=2))
log_event("metrics_exported", rows=len(metrics), hdfs_run=HDFS_RUN)

# %% [code]
# A7.1: checkpoint + journal append-only
input_hash = sha256p(ART / "metrics.csv")
checkpoint = {
    "run_id": RUN_ID,
    "stage": "metrics_done",
    "input_sha256": input_hash,
    "split": "random80_20,temporal_global,leave_one_out",
    "model": "ALS,MostPopular",
    "last_success_step": "metrics_export",
    "artifact_paths": ["metrics.csv", "metrics.json"],
    "platform": "Dataproc 1 master + 3 worker VM, HDFS replication=3",
}
(ART / "checkpoint.json").write_text(json.dumps(checkpoint, indent=2), encoding="utf-8")
log_event("checkpoint_written", path=str(ART / "checkpoint.json"))

# %% [code]
# A7.2: artifact-level replica check (bổ sung cho HDFS RF=3 thật)
primary = ART / "metrics.json"
replica_dir = ART / "replica"
replica_dir.mkdir(parents=True, exist_ok=True)
replica = replica_dir / "metrics.json"
replica.write_text(primary.read_text(encoding="utf-8"), encoding="utf-8")
manifest = {
    "primary": {"path": str(primary), "sha256": sha256p(primary)},
    "replicas": [{
        "path": str(replica), "sha256": sha256p(replica),
        "node_logic": "artifact-copy-B", "rack_logic": "rack-2",
        "note": "artifact-level check; HDFS replica thật được chứng minh bằng hdfs_report.txt",
    }],
    "hdfs_replication_factor": 3,
}
(ART / "replica_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

fault_dir = ART / "fault_injection"
fault_dir.mkdir(parents=True, exist_ok=True)
broken = fault_dir / "metrics_primary_corrupt.json"
d = json.loads(primary.read_text(encoding="utf-8"))
if isinstance(d, list):
    d = d + [{"_simulated_corruption": True}]
else:
    d["_simulated_corruption"] = True
broken.write_text(json.dumps(d, indent=2), encoding="utf-8")
detected = sha256p(broken) != manifest["primary"]["sha256"]
recovered = json.loads(replica.read_text(encoding="utf-8")) if detected else None
fault_row = {
    "case": "primary_corrupt",
    "detection": "sha256 mismatch",
    "action": "read artifact-level replica from replica_manifest.json",
    "artifact_before": str(broken),
    "artifact_after": str(replica),
    "status": "OK" if recovered is not None else "FAILED",
}
with (ART / "fault_injection_log.csv").open("w", newline="", encoding="utf-8") as f:
    wr = csv.DictWriter(f, fieldnames=list(fault_row.keys()))
    wr.writeheader(); wr.writerow(fault_row)
log_event("fault_injected", detected=detected, recovered=bool(recovered))
print("FAULT", fault_row)

# %% [code]
# A7.3: request-path simulation (không HTTP/Flask thật)
def get_metrics(broken_primary=False, missing_all=False):
    if missing_all:
        return {"status": "NOT_FOUND", "data": None, "source": None, "fallback": False}
    target = broken if broken_primary else primary
    if broken_primary and sha256p(target) != manifest["primary"]["sha256"]:
        return {"status": "OK", "data": json.loads(replica.read_text(encoding="utf-8")),
                "source": str(replica), "fallback": True}
    return {"status": "OK", "data": json.loads(primary.read_text(encoding="utf-8")),
            "source": str(primary), "fallback": False}

cases = [
    ("GET /metrics", False, False),
    ("GET /metrics?broken=primary", True, False),
    ("GET /metrics?missing=all", False, True),
]
rows = []
for req, bp, ma in cases:
    resp = get_metrics(bp, ma)
    rows.append({
        "request": req, "route": "simulated_get_metrics",
        "source": resp["source"] or "", "status": resp["status"],
        "fallback": resp["fallback"],
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
    })
    log_event("request_served", request=req, status=resp["status"], fallback=resp["fallback"])
with (ART / "request_log.csv").open("w", newline="", encoding="utf-8") as f:
    wr = csv.DictWriter(f, fieldnames=["request", "route", "source", "status", "fallback", "timestamp"])
    wr.writeheader(); wr.writerows(rows)
print("REQUESTS", [(x["request"], x["status"], x["fallback"]) for x in rows])

# %% [code]
# Bằng chứng HDFS RF=3 + R analysis (R/cài đặt được chuẩn bị trước qua SSH)
rpt = subprocess.run(
    ["bash", "-lc", "hdfs dfsadmin -report && hdfs fsck / -files -blocks -locations"],
    check=False, capture_output=True, text=True)
(ART / "hdfs_report.txt").write_text((rpt.stdout or "") + (rpt.stderr or ""), encoding="utf-8")
log_event("hdfs_report_written", rc=rpt.returncode)

if RSCRIPT.exists():
    rr = subprocess.run(["Rscript", str(RSCRIPT), str(ART / "metrics.csv"), str(ART)],
                        check=False, capture_output=True, text=True)
    (ART / "r_stdout.txt").write_text((rr.stdout or "") + (rr.stderr or ""), encoding="utf-8")
    log_event("r_finished", rc=rr.returncode)
    print("R rc", rr.returncode, (rr.stdout or "")[-400:])
else:
    print("RSCRIPT_MISSING", RSCRIPT)

# %% [code]
# A7.4: run manifest + copy artifact vào staging bucket (VM KHÔNG có outbound internet → không gọi R2 trực tiếp)
# Ghi event finished TRƯỚC khi hash manifest để journal.ndjson không đổi sau khi ký hash
log_event("finished", artifacts=14)
arts = []
for f in sorted(ART.rglob("*")):
    if f.is_file():
        arts.append({"path": str(f.relative_to(ART)).replace("\\", "/"),
                     "bytes": f.stat().st_size, "sha256": sha256p(f)})
run_manifest = {
    "run_id": RUN_ID,
    "note": "Dataproc pilot: Spark+HDFS RF=3 trên VM riêng; artifact log/trace; không phải 5-model 25M canonical",
    "platform": "Dataproc 2.2.90-debian12, 1 master e2-standard-4 + 3 worker e2-highmem-2",
    "note_manifest": "Sinh sau journal finished event; checksum phủ 14 artifact job, không phải toàn bộ thư mục run",
    "artifacts": arts,
}
(ART / "run_manifest.json").write_text(json.dumps(run_manifest, indent=2), encoding="utf-8")
print("RUN_MANIFEST", len(arts), "artifacts ->", ART / "run_manifest.json")

GCS_DEST = f"gs://dataproc-staging-asia-southeast1-98261893917-okccwev2/runs/{RUN_ID}/"
logs = []
upload_list = list(arts) + [{"path": "run_manifest.json"}]
for a in upload_list:
    rel = a["path"]
    cp = subprocess.run(["gcloud", "storage", "cp", str(ART / rel), f"{GCS_DEST}{rel}"],
                        capture_output=True, text=True)
    logs.append(f"{rel} rc={cp.returncode}\n{cp.stderr or ''}")
(ART.parent / f"{RUN_ID}_gcs.txt").write_text("\n".join(logs), encoding="utf-8")
bad = [x for x in logs if "rc=0" not in x]
log_event("gcs_artifacts_copied", files=len(arts), bad=len(bad), remote=GCS_DEST)
print("GCS_UPLOAD", len(arts), "files, bad", len(bad), "->", GCS_DEST)
if bad:
    print("\n".join(bad)[-1200:])
