# 🖥️ ENVIRONMENT — LOCAL, COLAB, GCP, R2

> **Trạng thái đã đối chiếu (2026-12-21):** Ba môi trường tách bạch: local/PPNCKH canonical, Colab smoke, GCP pilot. Cluster đã cleanup.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be` (PPNCKH); smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn này.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

## 1. Local / PPNCKH

| Thành phần | Giá trị |
|---|---|
| OS | Windows 11, git-bash |
| Dataset local | `D:/recsys_data/raw/ml-25m/` |
| Canonical run | `20261126_134605_09_compare_and_reversal_6b0b99be` |
| Spark local | từng gặp `Python worker failed to connect back` với Spark 4.2 / Python 3.14; không dùng làm bằng chứng chạy chính |
| R local | không có; chỉ chạy trên Colab/GCP |

## 2. Colab smoke

| Thành phần | Giá trị |
|---|---|
| Notebook | `scripts/Big_Data/colab_simulated_pipeline.ipynb` |
| Drive copy | v25, 22 cell |
| Run ID | `bigdata_colab_sim_002` |
| Dataset | `ml-latest-small`, 100.836 dòng |
| Artifact | 17 file, trong đó `metrics.csv` 2.058 dòng |
| R | `r-base`, `r-cran-ggplot2`, output thật |

## 3. GCP pilot

| Thành phần | Giá trị |
|---|---|
| Project / region / zone | `master-degree-518211` / `asia-southeast1` / `asia-southeast1-c` |
| Image | Dataproc `2.2.90-debian12` |
| Master | `e2-standard-4`, 50 GB `pd-balanced` |
| Worker | 3 × `e2-highmem-2`, 30 GB `pd-balanced` |
| Spark | 3.5.3 |
| R | 4.2.2, cài từ `r-base-core.deb`, base graphics |
| JUPYTER | có, Component Gateway; đã xoá cùng cluster |
| Budget alert | `bigdata-recsys-pilot-600kVND`, alerts-only |

## 4. Storage

| Store | Vai trò |
|---|---|
| Local HDFS trên PD | job + RF=3 trong lúc cluster sống |
| GCS staging | raw deps + artifact bridge; bucket region `asia-southeast1` |
| Cloudflare R2 | artifact bền `r2:runs/bigdata_gcp_001/`; raw bucket `raw` |
| Repo | `docs/Project/Main/Big_Data/runs/bigdata_gcp_001/` |

> ⚠️ Không ghi credential vào env/repo. `secrets/` đã ignore; `git check-ignore secrets/R2_Info.md` sạch.

## 5. Fault test environment (đã cleanup)

| Thành phần | Giá trị |
|---|---|
| Cluster | `bigdata-gcp-fault-001`, zone `asia-southeast1-c`, 3 worker |
| Unit DataNode | `hadoop-hdfs-datanode.service` (tự discovery, mask/unmask) |
| Unit NodeManager | `hadoop-yarn-nodemanager.service` (tự discovery, mask/unmask) |
| Workload | full `ratings.csv` 25.000.095 dòng |
| Guardrail | TTL 12h, idle=0, `--force`, `atexit` cleanup |

> Không có outbound internet; mọi code/deps vẫn đi GCS staging. Cluster `bigdata-gcp-fault-001` đã xoá sau khi export artifact.

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.

## Bằng chứng UI thật từ LIVE notebook 01 (`bigdata_gcp_003`, 2026-12-25)

Chạy full `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` LIVE (`DRY_RUN=False`, `CONFIRM_CLUSTER=True`, `BIGDATA_LIVE_STREAM=1`): **8/8 cell OK**, cluster `asia-southeast1-c`, Spark `application_1798194564146_0001` (`17:34:03 → 18:02:33`), 86 completed jobs / 155 completed stages, validation 25.000.095 dòng / 0 reject, manifest **14/14 khớp**. **9 ảnh UI thật** tại `runs/bigdata_gcp_003/screenshots/` (NameNode 3 Live Nodes / 0 under-rep, Spark History, YARN RM, GCP cluster detail, JupyterLab, Billing) + `screenshots/_redaction_check.md`. Không đổi canonical; ALS pilot anomaly không đưa vào §4.1.
