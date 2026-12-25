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
