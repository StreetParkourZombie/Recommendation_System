#!/usr/bin/env bash
# Cluster GCP pilot cho Big Data RecSys — đã được anh duyệt chạy 2026-12-20.
# Không dùng lệnh `gcloud compute instances create` mẫu: đó là 1 VM e2-medium
# (shared-core) — Dataproc KHÔNG hỗ trợ shared-core. Dùng `dataproc clusters create`.
# Không tạo snapshot schedule/ops-agent policy như mẫu: tăng chi phí, không cần cho pilot.

set -euo pipefail

GC="C:/Users/PC/AppData/Local/Google/Cloud SDK/google-cloud-sdk/bin/gcloud.cmd"

# Read-only preflight
"$GC" auth list
"$GC" config get-value project
"$GC" services list --enabled \
  --filter='name:(dataproc.googleapis.com OR compute.googleapis.com)'

# Tạo cluster — CHỈ chạy sau khi anh duyệt budget + xác nhận resource.
"$GC" dataproc clusters create bigdata-gcp-001 \
  --project=master-degree-518211 \
  --region=asia-southeast1 \
  # Không truyền --zone: regional placement tránh ZONE_RESOURCE_POOL_EXHAUSTED
  --master-machine-type=e2-standard-4 \
  --worker-machine-type=e2-highmem-2 \
  --num-workers=3 \
  --master-boot-disk-type=pd-balanced \
  --master-boot-disk-size=50GB \
  --worker-boot-disk-type=pd-balanced \
  --worker-boot-disk-size=30GB \
  --image-version=2.2.90-debian12 \
  --optional-components=JUPYTER \
  --enable-component-gateway \
  --properties='hdfs:dfs.replication=3,hdfs:dfs.blocksize=134217728,spark:spark.driver.memory=6g,spark:spark.executor.memory=6g,spark:spark.executor.cores=2,spark:spark.executor.instances=3,spark:spark.sql.shuffle.partitions=200,spark:spark.default.parallelism=200,spark:spark.network.timeout=300s,spark:spark.executor.heartbeatInterval=30s' \
  --labels=project=bigdata-recsys,run=bigdata-gcp-001 \
  --delete-max-age=12h \
  --delete-max-idle=0  # tắt idle delete trong lúc setup/chạy; bật lại 30m sau job
# Jupyter: mở từ Component Gateway trên Cloud Console; không cần scp notebook mỗi lần.
# R/export: cài R trên master qua SSH, chạy `cluster_run_export.sh` để copy artifact ra R2 trước khi TTL xoá cluster.
# Fault mapping:
#  - 3 worker + hdfs:dfs.replication=3 = replica HDFS thật trên 3 DataNode VM riêng.
#  - --delete-max-* = cost guardrail, KHÔNG phải fault injection.
#  - validation/replica_manifest/checkpoint/journal/fault_injection_log do notebook sinh;
#    kill executor/node thật là bước riêng SAU khi job chạy.
#  - KHÔNG có NameNode HA: không nhận đã khôi phục NameNode thật.
# --no-address  # bật nếu dùng IAP; nếu không thì giữ IP để SSH trực tiếp từ IP anh

# Sau khi cluster chạy: kiểm tra RF=3 bằng lệnh trên master
# "$GC" dataproc ssh bigdata-gcp-001 --region=asia-southeast1 --command='hdfs dfsadmin -report && hdfs fsck / -files -blocks -locations'

# Dọn sau khi copy artifact ra R2/Drive:
# "$GC" dataproc clusters delete bigdata-gcp-001 --region=asia-southeast1 --quiet
