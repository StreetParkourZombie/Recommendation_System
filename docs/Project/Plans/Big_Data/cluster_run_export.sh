#!/usr/bin/env bash
# Review-only: chạy job trên Dataproc, export artifact ra R2, rồi xoá cluster.
# KHÔNG chạy khi chưa có resource + budget approval.

set -euo pipefail

GC="C:/Users/PC/AppData/Local/Google/Cloud SDK/google-cloud-sdk/bin/gcloud.cmd"
R="C:/Users/PC/AppData/Local/hermes/cache/scratch/rclone_tool/rclone-v1.76.1-windows-amd64/rclone.exe"
RC="C:/Users/PC/AppData/Local/hermes/cache/scratch/rclone_tool/rclone.conf"
PROJECT="master-degree-518211"
REGION="asia-southeast1"
ZONE="asia-southeast1-a"
CLUSTER="bigdata-gcp-001"
RUN="bigdata_gcp_001"
LOCAL="C:/Users/PC/AppData/Local/hermes/cache/scratch/gcp_runs/$RUN"
PY="D:/Master Exers/Big Data/Recomendation_System/docs/Project/Plans/Big_Data/bigdata_gcp_pipeline.py"
RSCRIPT="D:/Master Exers/Big Data/Recomendation_System/docs/Project/Plans/Big_Data/analysis.R"

mkdir -p "$LOCAL"

# 0. Verify master instance name before scp (should be ${CLUSTER}-m)
"$GC" compute instances list --project="$PROJECT" --filter="name:$CLUSTER-m" \
  --format='value(name,zone)' 2>&1

# 1. Submit PySpark job — notebook cell code đã export thành .py; không chạy Colab UI.
"$GC" dataproc jobs submit pyspark "$PY" \
  --project="$PROJECT" --cluster="$CLUSTER" --region="$REGION" \
  -- --run-id="$RUN"

# 2. Prove replication before any fault claim.
"$GC" dataproc ssh "$CLUSTER" --region="$REGION" \
  --command='hdfs dfsadmin -report && hdfs fsck / -files -blocks -locations' \
  > "$LOCAL/hdfs_report.txt" 2>&1

# 3. Cài R trên master rồi chạy analysis.R trên metrics.csv của run này.
"$GC" dataproc ssh "$CLUSTER" --region="$REGION" \
  --command='sudo apt-get update -qq && sudo apt-get install -y -qq r-base r-cran-ggplot2'
"$GC" compute scp "$RSCRIPT" "$CLUSTER-m:/tmp/analysis.R" --project="$PROJECT" --zone="$ZONE" --quiet
"$GC" dataproc ssh "$CLUSTER" --region="$REGION" \
  --command="mkdir -p /tmp/$RUN && hdfs dfs -get /runs/$RUN/metrics.csv /tmp/$RUN/metrics.csv && cd /tmp/$RUN && Rscript /tmp/analysis.R"

# 4. Tar artifact từ HDFS, copy về local, upload R2.
"$GC" dataproc ssh "$CLUSTER" --region="$REGION" \
  --command="hdfs dfs -get /runs/$RUN /tmp/$RUN-final && tar -czf /tmp/$RUN.tar.gz -C /tmp $RUN-final"
"$GC" compute scp "$CLUSTER-m:/tmp/$RUN.tar.gz" "$LOCAL/$RUN.tar.gz" \
  --project="$PROJECT" --zone="$ZONE" --quiet
"$R" --config "$RC" copy "$LOCAL/$RUN.tar.gz" "r2:runs/$RUN/" \
  --s3-chunk-size=100M --s3-upload-cutoff=100M

# 5. Fault injection RUN RIÊNG (không trộn artifact run chính):
#    stop 1 worker VM hoặc kill 1 executor, capture log, rồi copy ra như bước 4 với run id mới.

# 6. Chỉ xoá cluster sau khi R2 có object + size khớp.
"$GC" dataproc clusters delete "$CLUSTER" --region="$REGION" --quiet
