# ⚠️ DRAWBACKS & LIMITATIONS — BIG DATA PROJECT

> **Trạng thái đã đối chiếu (2026-12-21):** Ghi trung thực giới hạn của pilot GCP, số ALS bất thường và các tuyên bố không được phép.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be` (PPNCKH); smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn này.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

## 1. Hạ tầng

### 1.1 VM không có outbound internet
- `pypi.org`, `github.com`, `deb.debian.org`, R2 endpoint đều timeout từ cluster.
- apt/pip cài trực tiếp thất bại; phải tải `r-base-core.deb` và rclone Linux từ local, đưa qua GCS staging.
- Artifact không ghi thẳng R2 từ VM; đi qua GCS staging → local → rclone.

### 1.2 Scheduled deletion
- `--delete-max-idle=30m` từng xoá cluster lúc đang stage dữ liệu.
- Cấu hình chạy dùng `--delete-max-idle=0`; TTL 12h vẫn giữ. Cluster đã xoá thủ công sau khi export artifact.

### 1.3 Không có NameNode HA
- RF=3 chứng minh replica dữ liệu trên 3 DataNode.
- Không có failover NameNode thật; không được ngụy báo chịu lỗi NameNode.

## 2. Mô hình và số liệu

### 2.1 ALS pilot bất thường
- GCP pilot ALS NDCG@10 gần 0: `4,408e-06` (random), `0,000213` (temporal), `0` (LOO).
- Chưa xác định root cause. Không diễn giải là ALS kém, không đưa vào bảng canonical, không suy luận về speedup.

### 2.2 Không đo speedup
- Không chạy cùng workload trên local và cluster để so wall-clock theo nghĩa tốc độ.
- Số PPNCKH local giữ nguyên làm canonical; pilot chỉ chứng minh triển khai.

## 3. Phạm vi bài báo

- P10 dùng Amazon review text + Pig/Hive/Mahout/Flask; project dùng MovieLens + Spark SQL + A7 trace.
- Không nhận TF-IDF review text trên MovieLens.
- Không copy RMSE/Precision@10 của P10 vào bảng NDCG project.

## 4. Trạng thái cleanup

- `bigdata-gcp-001` đã xoá; endpoint Jupyter/Spark/YARN không còn active.
- Budget alert vẫn bật nhưng không tạo compute mới.

## Ghi chú rerun 002
Rerun dựng cluster từ đầu cho cùng anomaly ALS. Không có bằng chứng root cause; không đổi kết luận báo cáo. Một số bước export từng bị lỗi nested prefix/missing manifest; driver và Run_Guide đã sửa (`rsync`, `upload_list` có manifest).

## 5. Phát hiện khi chuẩn bị fault test

- `gcloud compute instances stop <worker>` không cô lập được lỗi DataNode: Dataproc MIG tự tạo worker thay thế (`Live datanodes 3 → 4`). Đây là VM-level auto-repair, không phải HDFS DataNode failover.
- `systemctl stop hadoop-hdfs-datanode.service` bị tự start lại; cần `systemctl mask && stop` rồi `unmask && start`.
- `hdfs fsck / -files -blocks -locations` trên full 25M trả output quá lớn làm Plink/gcloud crash `rc=3221225477`; dùng `fsck /` + `fsck <1 file>`.
