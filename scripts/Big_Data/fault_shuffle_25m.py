from pathlib import Path
import json
import subprocess
import sys
from pyspark.sql import SparkSession, functions as F

RUN = "bigdata_gcp_fault_001"
BUCKET = "dataproc-staging-asia-southeast1-98261893917-okccwev2"
if "--run-id" in sys.argv:
    RUN = sys.argv[sys.argv.index("--run-id") + 1]

spark = SparkSession.builder.appName("FaultShuffleFull25M").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")
df = spark.read.parquet("/data/curated/ratings")
rows = df.count()
agg = (df.repartition(200).groupBy("userId").count()
         .orderBy(F.desc("count"), F.asc("userId")).limit(10).collect())
res = {
    "run_id": RUN,
    "scenario": "nodemanager_stop_shuffle_full25m",
    "rows": rows,
    "top_users": [(int(x.userId), int(x["count"])) for x in agg],
    "status": "OK" if rows == 25000095 else "UNEXPECTED_ROWS",
}
out = Path("/tmp/runs") / RUN / "fault_shuffle_result.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res, indent=2), encoding="utf-8")
p = subprocess.run(["gcloud", "storage", "cp", str(out),
                    f"gs://{BUCKET}/runs/{RUN}/fault_shuffle_result.json"],
                   capture_output=True, text=True)
print("FAULT_SHUFFLE", json.dumps(res))
print("GCS_UPLOAD_RC", p.returncode)
spark.stop()
