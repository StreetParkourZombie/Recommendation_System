# 🔌 PLATFORM APIs — DATAPROC, SPARK, GCS, R2

> **Trạng thái đã đối chiếu (2026-12-21):** Các API/services đã bật và dùng; cluster đã xoá, API vẫn enabled.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be`; smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

Tài liệu ghi lại nền tảng thực tế đã dùng để không phải mò lại.

## 1. Google Cloud

| API / service | Trạng thái | Dùng cho |
|---|---|---|
| `dataproc.googleapis.com` | enabled | tạo cụm, submit/wait/kill job |
| `billingbudgets.googleapis.com` | enabled | budget alert `bigdata-recsys-pilot-600kVND` |
| `compute.googleapis.com` | enabled | SSH/SCP qua IAP |
| Dataproc 2.2.90-debian12 | đã dùng | Spark 3.5.3, HDFS, YARN, JUPYTER |
| GCS staging bucket | đã dùng | raw/deps staging + artifact bridge |
| Component Gateway | đã dùng | Jupyter/Spark History/YARN UI |

## 2. Spark / HDFS / R

| Thành phần | API / lệnh | Ghi chú |
|---|---|---|
| SparkSession | `SparkSession.builder...getOrCreate()` | không dùng `.master("local[*]")` trong job GCP |
| ALS | `ALS(userCol="userId", itemCol="movieId", ...)` | đúng cho Spark 3.5.3 |
| `recommendForAllUsers(10)` | array `(itemCol, rating)` | field là `movieId` |
| HDFS | `hdfs dfs -put`, `hdfs dfsadmin -report`, `hdfs fsck` | RF=3 proof |
| R | `Rscript analysis_gcp.R metrics.csv out_dir` | base graphics, không ggplot2 |

## 3. Cloudflare R2

| Chức năng | Cách dùng |
|---|---|
| Large object upload | rclone S3-compatible multipart |
| Chunk | `--s3-chunk-size=100M --s3-upload-cutoff=100M` |
| Artifact | `rclone copy local/ r2:runs/bigdata_gcp_001/` |
| Raw bucket | `r2:raw/`, 8 object ~1,1 GB |
| Credential | local config, không repo/chat |

> ⚠️ VM không ra internet, nên không gọi R2 API từ cluster. Artifact đi GCS staging → local → rclone.

## 4. Gotcha

- `gcloud dataproc ssh` không tồn tại trong SDK 596; dùng `gcloud compute ssh ... --tunnel-through-iap`.
- `gcloud dataproc jobs cancel` không có; dùng `jobs kill`.
- Bash script chứa đường dẫn gcloud có dấu cách có thể fail; dùng Python `subprocess` list args.

## 5. Systemd / HDFS admin đã dùng trong fault test

| Lệnh | Mục đích |
|---|---|
| `systemctl list-units --type=service --all` | tự discovery unit DataNode/NodeManager |
| `systemctl mask && systemctl stop <unit>` | cô lập daemon, tránh Dataproc tự start lại |
| `systemctl unmask && systemctl start <unit>` | khôi phục |
| `hdfs dfsadmin -report` | poll live DataNode / under-replicated |
| `hdfs fsck /` | summary nhẹ, không crash stdout |
| `gcloud compute instances stop/start` | dùng để quan sát MIG auto-repair, **không** làm DataNode failure test |

Nguồn unit NodeManager: [31] https://cloud.google.com/dataproc/docs/support/spark-job-tuning

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.

## Bằng chứng UI thật từ LIVE notebook 01 (`bigdata_gcp_003`, 2026-12-25)

Chạy full `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` LIVE (`DRY_RUN=False`, `CONFIRM_CLUSTER=True`, `BIGDATA_LIVE_STREAM=1`): **8/8 cell OK**, cluster `asia-southeast1-c`, Spark `application_1798194564146_0001` (`17:34:03 → 18:02:33`), 86 completed jobs / 155 completed stages, validation 25.000.095 dòng / 0 reject, manifest **14/14 khớp**. **9 ảnh UI thật** tại `runs/bigdata_gcp_003/screenshots/` (NameNode 3 Live Nodes / 0 under-rep, Spark History, YARN RM, GCP cluster detail, JupyterLab, Billing) + `screenshots/_redaction_check.md`. Không đổi canonical; ALS pilot anomaly không đưa vào §4.1.
