# 🔧 OPTIMIZATION — CẤU HÌNH VÀ ĐIỀU ĐÃ TỐI ƯU

> **Trạng thái đã đối chiếu (2026-12-21):** Tối ưu chi phí/khả năng triển khai, không phải tối ưu tốc độ và không có speedup claim.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be` (PPNCKH); smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn này.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

## 1. Cấu hình cụm đã chạy

| Tham số | Giá trị |
|---|---|
| Master | `e2-standard-4`, 4 vCPU / 16 GB, 50 GB |
| Worker | 3 × `e2-highmem-2`, 2 vCPU / 16 GB, 30 GB |
| Tổng | 10 vCPU, ~64 GB RAM, 140 GB PD |
| Disk | `pd-balanced` |
| Image | `2.2.90-debian12` |
| Spark | driver 6g, executor 6g, 2 core/executor, 3 executor |
| Shuffle | `spark.sql.shuffle.partitions=200` |
| HDFS | `dfs.replication=3`, block 128 MiB |

## 2. Quyết định tiết kiệm

- Không dùng Spot: preemption làm nhiễu fault injection.
- Không dùng Lightning Engine: add-on không cần cho pilot.
- Không dùng shared-core: Dataproc không hỗ trợ `e2-medium`.
- Không dùng master 8 GB / worker 4 GB: driver 6g không vừa, executor quá nhỏ cho ALS 25M.
- TTL 12h; idle delete tắt trong lúc setup/chạy; xoá thủ công sau export artifact.
- Budget alert 600.000 VND (~$24), alerts-only, không cap spend.

## 3. Tối ưu dữ liệu và artifact

- Raw staged 1 lần từ local/R2 lên HDFS; không đọc GroupLens trong job.
- Curated/gold ghi Parquet trên HDFS; artifact traces ghi local master rồi copy vào staging bucket.
- File >300 MB lên R2 dùng rclone multipart (`--s3-chunk-size=100M`).

## 4. Không có gì được tối ưu

- Không đo speedup cluster/local.
- Không khẳng định Dataproc nhanh hơn local machine.
- Không đổi hyperparameters canonical để "sửa" ALS pilot anomaly.

Xem [Drawbacks.md](Drawbacks.md), [Environment.md](Environment.md).

## 5. Tối ưu cho fault injection

- Ép zone `asia-southeast1-c` khi regional placement rơi vào `asia-southeast1-a` stockout.
- Dùng `systemctl mask && stop` thay vì `stop` đơn thuần để tránh Dataproc tự khởi động daemon.
- Dùng `hdfs fsck /` + `fsck <1 file>` thay vì full `fsck / -files -blocks -locations` để tránh crash stdout Plink.
- Poll `dfsadmin -report` tới trạng thái `Live datanodes (2)` + `Under replicated > 0` trước khi chạy read test.

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.

## Bằng chứng UI thật từ LIVE notebook 01 (`bigdata_gcp_003`, 2026-12-25)

Chạy full `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` LIVE (`DRY_RUN=False`, `CONFIRM_CLUSTER=True`, `BIGDATA_LIVE_STREAM=1`): **8/8 cell OK**, cluster `asia-southeast1-c`, Spark `application_1798194564146_0001` (`17:34:03 → 18:02:33`), 86 completed jobs / 155 completed stages, validation 25.000.095 dòng / 0 reject, manifest **14/14 khớp**. **9 ảnh UI thật** tại `runs/bigdata_gcp_003/screenshots/` (NameNode 3 Live Nodes / 0 under-rep, Spark History, YARN RM, GCP cluster detail, JupyterLab, Billing) + `screenshots/_redaction_check.md`. Không đổi canonical; ALS pilot anomaly không đưa vào §4.1.
