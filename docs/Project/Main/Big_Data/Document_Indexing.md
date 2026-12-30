# 📑 DOCUMENT INDEX — BIG DATA PROJECT

> **Trạng thái đã đối chiếu (2026-12-21):** Index của docs/Project/Main/Big_Data sau khi chuẩn hoá theo style Deep Learning.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be` (PPNCKH); smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn này.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

## docs/Project/Main/Big_Data/

| File | Mô tả |
|---|---|
| [System_Context.md](System_Context.md) | Ngữ cảnh project Big Data, trục architecture-first, trạng thái canonical/smoke/GCP |
| [Architecture.md](Architecture.md) | Kiến trúc Dataproc, 3 worker VM, HDFS RF=3, Spark/R, trace A7 |
| [API.md](API.md) | API mô phỏng, CLI, endpoint quan sát, gotcha |
| [Metrics.md](Metrics.md) | Giao thức đo, số canonical, smoke/GCP tách bạch |
| [Dataset_Selection.md](Dataset_Selection.md) | Lý do chọn MovieLens ml-25m và phân biệt ba nguồn số |
| [Environment.md](Environment.md) | Local/Colab/GCP/R2 environment, Spark/R versions, budget |
| [ConnectionInformation.md](ConnectionInformation.md) | Đường dẫn, project/region/zone, lệnh recreate/đối chiếu |
| [Optimization.md](Optimization.md) | Cấu hình cụm, tối ưu chi phí, giới hạn tốc độ |
| [Planning.md](Planning.md) | Checklist triển khai, trạng thái xong/chưa xong |
| [PlatformAPIs.md](PlatformAPIs.md) | Dataproc/Spark/HDFS/GCS/R2/gcloud API đã dùng |
| [Structure_Plan.md](Structure_Plan.md) | Cấu trúc thư mục và conventions |
| [Document_Indexing.md](Document_Indexing.md) | File này |
| [Synthesis_Matrix.md](Synthesis_Matrix.md) | Ma trận prior art 5 bài, gap architecture-first |
| [Drawbacks.md](Drawbacks.md) | Hạn chế đã quan sát |
| [Run_Guide.md](Run_Guide.md) | Cách dựng cluster, chạy job, mở Jupyter/Spark/YARN trên browser, export artifact |

## docs/Project/Main/Big_Data/MetErrors/

| File | Mô tả |
|---|---|
| [MetErrors/datasets.md](MetErrors/datasets.md) | Leakage split, cold-start, lỗi dataset/script |
| [MetErrors/io.md](MetErrors/io.md) | Upload R2 >300MB, GCS nested prefix, artifact export |
| [MetErrors/presentation_app.md](MetErrors/presentation_app.md) | Không có app thật; lỗi trình bày/báo cáo |
| [MetErrors/python.md](MetErrors/python.md) | PySpark, R, gcloud, bash, fault-injection gotcha |

## Related plans and evidence

| Đường dẫn | Vai trò |
|---|---|
| `docs/Project/Plans/Big_Data/Cluster_Implementation.md` | Plan GCP chi tiết |
| `scripts/Big_Data/cluster_create.sh` | Script tạo cụm review-only |
| `scripts/Big_Data/bigdata_gcp_pipeline.py` | Job Spark chốt |
| `scripts/Big_Data/bigdata_gcp_pipeline.ipynb` | Notebook GCP variant |
| `docs/Project/Main/Big_Data/runs/bigdata_gcp_001/` | 15 artifact GCP thật |
| `docs/Project/Main/Big_Data/runs/bigdata_colab_sim_002/` | 17 artifact smoke |

## Related fault-tolerance test files

| Đường dẫn | Vai trò |
|---|---|
| `docs/Project/Plans/Big_Data/Fault_Tolerance_Test_Plan.md` | Plan full 25M, scenario A/B/C, C1–C8, auto-repair/mask notes |
| `scripts/Big_Data/fault_injection_run.py` | Driver dựng cluster, inject, export, cleanup |
| `scripts/Big_Data/fault_read_25m.py` | Đọc full 25M trong lúc mất DataNode |
| `scripts/Big_Data/fault_shuffle_25m.py` | Shuffle full 25M cho scenario NodeManager |
| `docs/Project/Main/Big_Data/runs/bigdata_gcp_fault_001/` | Artifact fault test full 25M đã chốt (A/B OK, C not run) |

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.

## Bằng chứng UI thật từ LIVE notebook 01 (`bigdata_gcp_003`, 2026-12-25)

Chạy full `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` LIVE (`DRY_RUN=False`, `CONFIRM_CLUSTER=True`, `BIGDATA_LIVE_STREAM=1`): **8/8 cell OK**, cluster `asia-southeast1-c`, Spark `application_1798194564146_0001` (`17:34:03 → 18:02:33`), 86 completed jobs / 155 completed stages, validation 25.000.095 dòng / 0 reject, manifest **14/14 khớp**. **9 ảnh UI thật** tại `runs/bigdata_gcp_003/screenshots/` (NameNode 3 Live Nodes / 0 under-rep, Spark History, YARN RM, GCP cluster detail, JupyterLab, Billing) + `screenshots/_redaction_check.md`. Không đổi canonical; ALS pilot anomaly không đưa vào §4.1.
