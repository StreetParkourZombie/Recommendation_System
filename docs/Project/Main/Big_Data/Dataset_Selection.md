# 🗂️ DATASET SELECTION — MOVIELENS ML-25M

> **Trạng thái đã đối chiếu (2026-12-21):** Dataset canonical giữ nguyên từ PPNCKH; GCP pilot dùng chính ratings.csv 25M, không đổi dataset và không trộn số.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be` (PPNCKH); smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn này.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

## 1. Quyết định chọn dataset

| Tiêu chí | MovieLens ml-25m | Lựa chọn |
|---|---:|---|
| Tương tác | 25.000.095 | ✅ |
| User | 162.541 | ✅ |
| Phim | 59.047 | ✅ |
| Khoảng thời gian | 1995-01-09 → 2019-11-21 | ✅ |
| Có sẵn trong project PPNCKH | có | ✅ tái dùng artifacts |
| Review text như P10 | không | ❌ không nhận TF-IDF review |

Không đổi sang Amazon vì P10 dùng Amazon >40M review; project đã có MovieLens canonical và không có thời gian port TF-IDF review text trong tuần nộp.

## 2. Dataset theo từng nguồn số

| Nguồn | Dataset | Mục đích |
|---|---|---|
| Canonical PPNCKH | ml-25m, 3 split × 5 baseline | nguồn số hiệu năng chính |
| Smoke `bigdata_colab_sim_002` | `ml-latest-small`, 100.836 dòng | chứng minh notebook chạy |
| GCP `bigdata_gcp_001` | ml-25m, `ratings.csv` 678.260.987 B | chứng minh triển khai Spark/HDFS/R |

## 3. Kiểm tra trên GCP

- HDFS `/data/raw/ratings.csv`: 646,8 MiB theo `hdfs dfs -ls -h`.
- `validation_summary.json`: `rows_before=25.000.095`, `rows_rejected=0`.
- Rules: `not_null`, `rating in [0.5,5.0]`, `timestamp >= 0`.

## 4. Không được nhận

- Không nói MovieLens có review text TF-IDF như P10.
- Không dùng số GCP pilot để thay bảng canonical.
- Không nói "25M chạy nhanh hơn trên cluster" khi chưa đo cùng workload.

Xem [Metrics.md](Metrics.md), [Architecture.md](Architecture.md).

## 5. Fault test full 25M

Fault test dùng **chính `ratings.csv` full 25.000.095 dòng** trên HDFS `/data/raw/ratings.csv`, tạo `/data/curated/ratings` full 25M trước khi inject lỗi. Đọc full 25M trong lúc mất 1 DataNode và shuffle full 25M khi mất NodeManager đều `DONE`. Không lấy sample; không trộn số fault test với bảng canonical.
