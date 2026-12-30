# 🐛 PROBLEMS MET & SOLUTIONS — DATASETS (BIG DATA)

**Cập nhật:** 2026-12-21 03:15 GMT+7

Các lỗi dữ liệu/đường split gặp khi tái dùng project PPNCKH cho báo cáo Big Data.

---

## 1. Random split làm rò rỉ 98,9158%

- **Triệu chứng:** baseline random 80/20 cho NDCG ALS cao bất thường; audit cho thấy phần lớn item trong test đã xuất hiện ở train cùng user.
- **Nguyên nhân:** split random không tôn trọng thứ tự thời gian tương tác.
- **Cách sửa:** giữ kết quả random nhưng gắn nhãn leakage; bổ sung `temporal_global` và `leave_one_out`.
- **Kết quả:** random leakage `98,9158%`; temporal `0%`; LOO theo user `0%`.

> ⚠️ Không xoá số random; phải trình bày cùng leakage. Không dùng nó làm bằng chứng dự đoán tương lai.

## 2. LOO toàn cục rò rỉ 99,9988%

- LOO theo user sạch (`0%`), nhưng LOO toàn cục gần như mọi item test đã thấy ở train ở mức dataset.
- Dùng LOO toàn cục chỉ làm diagnostic, không làm bảng so sánh chính.

## 3. Cold-start và unseen item

| Chỉ số | Giá trị |
|---|---:|
| Unseen item | 8,7595% |
| Cold-start interactions | 4.235.246 |

**Cách xử lý:** dùng `coldStartStrategy="drop"` cho ALS; báo cáo riêng cold-start, không ép mô hình đoán user/item chưa từng thấy.

## 4. `metrics.json` là array, không phải object

- **Triệu chứng:** `d['_simulated_corruption']=True` gây `TypeError` khi `d` là list.
- **Cách sửa:** `if isinstance(d, list): d = d + [{'_simulated_corruption': True}]`.
- **RUN_ID:** đổi từ `..._001` sang `bigdata_colab_sim_002` để không ghi đè run lỗi.

## 5. Validate 25M trên GCP

- **Triệu chứng cần tránh:** đọc nhầm file, thiếu header, cast sai kiểu.
- **Cách làm:** Spark đọc `/data/raw/ratings.csv`, cast `userId/movieId` int, `rating` double, `timestamp` long; ghi `validation_summary.json`.
- **Kết quả:** `rows_before=25.000.095`, `rows_rejected=0`.

## 6. Không trộn source

| Nguồn | Dataset | Dùng cho |
|---|---|---|
| Canonical | ml-25m | hiệu năng |
| Smoke | ml-latest-small | execution proof |
| GCP | ml-25m | deployment proof |

Không đưa số smoke 100k vào bảng canonical 25M.

## 7. Fault test full 25M không dùng sample

- Plan cũ từng đề xuất sample ~1M; anh duyệt **full 25M** để phù hợp yêu cầu kiểm chứng chặt.
- Fault test dùng `/data/raw/ratings.csv` full 25.000.095 dòng, `/data/curated/ratings` full 25M; không trộn với số canonical/smoke/GCP 001/002.

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.
