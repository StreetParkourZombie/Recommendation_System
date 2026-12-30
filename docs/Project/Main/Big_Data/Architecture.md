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

### 5. Mức độ kiểm chứng chịu lỗi

| Cơ chế | Trạng thái | Bằng chứng / giới hạn |
|---|---|---|
| HDFS RF=3 trên 3 DataNode | **Đã cấu hình và kiểm tra** | `runs/bigdata_gcp_002/hdfs_report.txt`: 3 live DataNode, 0 under-replicated; `fsck` có `Live_repl=3` |
| Chịu 1 DataNode lỗi (đọc replica) | **Đã chạy thật full 25M** | 2 DataNode, 1023 under-replicated, 0 missing, read 25.000.095 dòng `DONE`; không đo re-replicate khi node vẫn down |
| Artifact corrupt → fallback replica | **Đã chạy thật** | `fault_injection_log.csv`: sha256 mismatch → đọc replica, `OK`; `request_log.csv` fallback `True` |
| YARN retry / Spark lineage | **Đã quan sát full 25M** | `Lost|Retrying|FetchFailed` trong driver log; shuffle job `DONE` |
| Checkpoint/journal | **Đã sinh** | `checkpoint.json`, `journal.ndjson`; chưa test replay/resume sau lỗi |
| Master/NameNode failure | **Không có HA, chưa test** | Single master; không có standby NameNode/failover được kiểm chứng |

> Đã inject **DataNode daemon** và **NodeManager** trên full 25M; **chưa thử NameNode/master failure**, không có HA. Không tuyên bố NameNode failover.

## 6. Fault test full 25M (DONE)

- Plan: `docs/Project/Plans/Big_Data/Fault_Tolerance_Test_Plan.md`.
- Topology **1 master + 3 worker** khớp báo cáo, RF=3, workload **full 25.000.095 dòng**, không sample.
- Phát hiện hạ tầng: `gcloud compute instances stop <worker>` bị Dataproc MIG **auto-repair** (thay worker mới, `Live datanodes 3 → 4`); muốn test DataNode phải tắt daemon nội bộ.
- `systemctl stop hadoop-hdfs-datanode.service` bị tự start lại → dùng `systemctl mask && stop`; tương tự NodeManager.
- Không có NameNode HA; scenario C chỉ negative test tùy chọn.
- Kết quả thật:
  - **A OK:** `mask && stop hadoop-hdfs-datanode.service` trên `w-0` → 2 DataNode, 1023 under-replicated, 0 missing; đọc full 25M `DONE`; `unmask && start` → 3 DataNode, 0 under-replicated.
  - **B OK:** `mask && stop hadoop-yarn-nodemanager.service` trên `w-1` trong app `application_1798123258270_0003`; log có `Lost|Retrying|FetchFailed`; shuffle full 25M `DONE`.
  - **C:** `NOT_RUN_NO_HA`.
- Artifact: `runs/bigdata_gcp_fault_001/` (repo + R2), `fault_injection_scenarios.csv`, `reports/*.txt`.
Hình bằng chứng trực quan (vẽ từ artifact thật, **không phải screenshot UI**): [fault_tolerance_timeline.png](runs/bigdata_gcp_fault_001/figures/fault_tolerance_timeline.png). Bảng hash: [fault_tolerance_evidence.md](runs/bigdata_gcp_fault_001/fault_tolerance_evidence.md).

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.

## Bằng chứng UI thật từ LIVE notebook 01 (`bigdata_gcp_003`, 2026-12-25)

Chạy full `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` LIVE (`DRY_RUN=False`, `CONFIRM_CLUSTER=True`, `BIGDATA_LIVE_STREAM=1`): **8/8 cell OK**, cluster `asia-southeast1-c`, Spark `application_1798194564146_0001` (`17:34:03 → 18:02:33`), 86 completed jobs / 155 completed stages, validation 25.000.095 dòng / 0 reject, manifest **14/14 khớp**. **9 ảnh UI thật** tại `runs/bigdata_gcp_003/screenshots/` (NameNode 3 Live Nodes / 0 under-rep, Spark History, YARN RM, GCP cluster detail, JupyterLab, Billing) + `screenshots/_redaction_check.md`. Không đổi canonical; ALS pilot anomaly không đưa vào §4.1.
