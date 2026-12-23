# 🏗️ ARCHITECTURE — BIG DATA RECOMMENDER SYSTEM

> **Trạng thái đã đối chiếu (2026-12-21):** Pilot Dataproc có thật: 1 master + 3 worker VM, HDFS RF=3, Spark/R, trace A7. Cluster đã xoá sau khi export artifact.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be` (PPNCKH); smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn này.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

## 1. Kiến trúc tổng thể

```
Browser local / gcloud CLI
        │
        ▼
Component Gateway (Jupyter/JupyterLab, Spark History, YARN RM)
        │
        ▼
Master VM  ── Spark driver ── Rscript analysis.R
   │                         │
   ├── HDFS NameNode         └── artifact /tmp/runs/bigdata_gcp_001
   │
   ├── Worker VM 1: DataNode + NodeManager + executor
   ├── Worker VM 2: DataNode + NodeManager + executor
   └── Worker VM 3: DataNode + NodeManager + executor
        │
        ▼
HDFS /data/raw → /data/curated → /data/gold
        │
        ▼
GCS staging bucket → local scratch → Cloudflare R2 `runs/bigdata_gcp_001/`
```

Đây là **cụm VM phân tán**, không phải container monolith. Mỗi worker là VM riêng chạy DataNode, NodeManager và Spark executor.

## 2. Ánh xạ P10 → project

| Lớp P10 (Goyal 2026) | Project Big Data | Ghi chú |
|---|---|---|
| 3 node Docker, Hadoop/Spark | 1 master + 3 worker Dataproc, Spark 3.5.3 | regional `asia-southeast1`, zone `asia-southeast1-c` |
| HDFS RF=3 | `hdfs:dfs.replication=3` | `hdfs_report.txt`: 3 DataNode, 0 under-replicated |
| Pig → Hive → Spark MLlib/Mahout | Spark SQL + ALS/MostPopular | không dùng Pig/Hive/Mahout |
| Flask serving | `get_metrics` simulation | không HTTP thật |
| 1 split cố định | 3 split canonical + 3 split pilot | không trộn số giữa hai nguồn |
| Code on request | script/notebook project public trong repo | `bigdata_gcp_pipeline.py`, `.ipynb` |

## 3. Lớp tin cậy A7

Artifact bắt buộc: `validation_summary.json`, `checkpoint.json`, `journal.ndjson`, `replica_manifest.json`, `fault_injection_log.csv`, `request_log.csv`, `run_manifest.json`.

> ⚠️ RF=3 là replication của HDFS trên 3 DataNode. `replica_manifest.json` là **kiểm tra artifact-level bổ sung**, không phải thay cho HDFS replica. Không có NameNode HA.

## 4. Bằng chứng triển khai

- `runs/bigdata_gcp_001/hdfs_report.txt`: 3 DataNode, 0 under-replicated block.
- `runs/bigdata_gcp_001/validation_summary.json`: 25.000.095 dòng, 0 reject.
- `runs/bigdata_gcp_001/run_manifest.json`: 15 artifact.
- R2: `r2:runs/bigdata_gcp_001/`.

Không có bằng chứng speedup cluster/local; không tuyên bố cụm nhanh hơn PPNCKH.
