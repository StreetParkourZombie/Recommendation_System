# 📅 PLANNING — TIẾN ĐỘ PILOT BIG DATA

> **Trạng thái đã đối chiếu (2026-12-21):** Triển khai GCP hoàn tất, artifact chốt, cluster cleanup. ALS anomaly là follow-up tùy chọn.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be` (PPNCKH); smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn này.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

## 1. Checklist triển khai

- [x] Bật Dataproc API và Billing Budget API.
- [x] Tạo budget alert `bigdata-recsys-pilot-600kVND`, alerts-only.
- [x] Tạo cụm regional `asia-southeast1` sau khi zone `asia-southeast1-a` hết stock.
- [x] Stage `ratings.csv` 25M vào HDFS `/data/raw/ratings.csv`.
- [x] Cài R 4.2.2 từ `.deb` local do VM không có outbound internet.
- [x] Chạy hai job Dataproc; cả hai `DONE`.
- [x] Verify 3 DataNode, 0 under-replicated.
- [x] Export 15 artifact: repo + R2.
- [x] Xoá cluster `bigdata-gcp-001`.

## 2. Trạng thái nguồn số

| Nguồn | Trạng thái | Dùng cho |
|---|---|---|
| Canonical PPNCKH | chốt | bảng hiệu năng chính |
| Smoke Colab `002` | chốt | bằng chứng notebook chạy |
| GCP `bigdata_gcp_001` | chốt artifact | bằng chứng triển khai kiến trúc |

## 3. Follow-up

- [ ] Phân tích root cause ALS pilot NDCG gần 0. Không chặn nộp báo cáo; không thay canonical table.
- [ ] Nếu có thời gian: chạy debug sample trên cụm mới, kiểm tra `recommendations` và train/test relevance trước khi đưa bất kỳ số ALS pilot nào vào phụ lục.

## 4. Nguyên tắc khi viết báo cáo

- Trục architecture-first: hệ thống → dữ liệu → Spark/HDFS/R → fault trace → artifact → rủi ro.
- Độ đo đặt sau kiến trúc; canonical là số chính.
- Không viết "cluster tăng tốc", "REST API thật", "NameNode HA" khi chưa có bằng chứng.

## 3. Fault test full 25M

- [x] Anh duyệt full 25M + topology 3 worker bám gap `Synthesis_Matrix.md` §2.
- [x] Plan `Fault_Tolerance_Test_Plan.md`, script driver + helper, preflight.
- [x] Chạy fault test `bigdata_gcp_fault_001`: baseline full 25M → stop DataNode daemon → read full 25M → recover → stop NodeManager → shuffle → export repo/R2 → xoá cluster.
- [x] Verify C1–C5, C7–C8: **OK**. C6 (NameNode negative test) `NOT_RUN_NO_HA`. Không đổi canonical.

> Không chạy 4 worker / NameNode stop khi chưa có duyệt riêng.

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.

## Bằng chứng UI thật từ LIVE notebook 01 (`bigdata_gcp_003`, 2026-12-25)

Chạy full `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` LIVE (`DRY_RUN=False`, `CONFIRM_CLUSTER=True`, `BIGDATA_LIVE_STREAM=1`): **8/8 cell OK**, cluster `asia-southeast1-c`, Spark `application_1798194564146_0001` (`17:34:03 → 18:02:33`), 86 completed jobs / 155 completed stages, validation 25.000.095 dòng / 0 reject, manifest **14/14 khớp**. **9 ảnh UI thật** tại `runs/bigdata_gcp_003/screenshots/` (NameNode 3 Live Nodes / 0 under-rep, Spark History, YARN RM, GCP cluster detail, JupyterLab, Billing) + `screenshots/_redaction_check.md`. Không đổi canonical; ALS pilot anomaly không đưa vào §4.1.
