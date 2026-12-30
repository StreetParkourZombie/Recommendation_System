# Big Data — truy vết số & trạng thái triển khai (2026-12-14)

Nguồn số chuẩn: `docs/Project/Main/Research_Methods/Metrics.md`, đường **C/D/E-fix**, run canonical `20261126_134605_09_compare_and_reversal_6b0b99be`. Không dùng đường A lịch sử. File `docs/Project/Main/Big_Data/Metrics.md` đã được chuẩn hoá sang nội dung Big Data/RecSys; nguồn số vẫn lấy từ Research_Methods ở trên.

## 1. Bảng nguồn số project

| Số dùng trong báo cáo | Giá trị | Nguồn |
|---|---|---|
| Dataset ml-25m | 25.000.095 tương tác; 162.541 user; 59.047 phim; 1995-01-09 → 2019-11-21 | Harper & Konstan DOI `10.1145/2827872`; `Metrics.md` §1 |
| Rò rỉ user-relative | random `98,9158%`; temporal `0%`; LOO `0%` | `Metrics.md` §1.1; audit run `20261115_192229_05_audit_split_leakage_8e672786` |
| Rò rỉ toàn cục LOO | `99,9988%` | `Metrics.md` §1.1 |
| Unseen item temporal | `8,7595%`; cold-start user `4.235.246` dòng | `Metrics.md` §1.2 |
| Eval user (ALS) | `158.626 / 6.214 / 95.977` | `Metrics.md` §4.3; run canonical |
| Tỷ lệ mẫu / ngưỡng | `25,5 / 1,65 / 15,4`; ngưỡng `1,2` | `Metrics.md` audit SLI |
| NDCG@10 ALS | `0,2581 / 0,1332 / 0,0469` (random / temporal / LOO) | `Metrics.md` §4.3, §4.12 |
| Bias/coverage | Pop `101--165×`; ALS `11--12×`; Gini `0,97--0,9998`; `longtail_coverage = 0` | `Metrics.md` §4.3 |
| Kiểm định | Friedman `p≈0`; Nemenyi chỉ Random khác có nghĩa | `Metrics.md` paired stats canonical |
| Chi phí | ALS `35--39 s/split` CPU; SASRec+CE `>1000 s/split` GPU (tách riêng) | `Metrics.md` §4.12.7 |

Số của bài báo (P10 RMSE≈0,94 / P@10≈0,74 / 3 node / RF=3; P3 19% / 35,3% / ~25%; P11 xu hướng RMSE/P/R/F1/time) chỉ đặt cạnh tên bài, **không đưa vào bảng kết quả project**.

## 2. Số cấm — đã grep toàn bộ docs Big Data

Không dùng cho project: `0,2584`, `0,0474`, `0,1364`, `158.688`, `6.219`, `96.003`, `96,1%`, `0,0163`, `0,0188`, `0,0067`, `3+ seed`. Các chuỗi này chỉ được phép xuất hiện trong mục **Cấm** hoặc lệnh grep kiểm tra.

## 3. Cảnh báo artifact simulation

Thư mục `docs/Project/Main/Big_Data/artifacts_simulation/gold/` có sẵn các CSV (`coverage_comparison.csv`, `diversity_metrics.csv`, `mmr_reranked.csv`, `multiseed_results.csv`, `tfidf_ndcg_improvement.csv`) và `figures/ndcg_by_split.png`. Đây là **artifact mô phỏng/thử nghiệm phụ**, **không phải output canonical và không phải output `analysis.R`**. Không trích số từ mấy file này vào báo cáo; không gọi PNG đó là kết quả R. Output R thật phải do `Rscript analysis.R` tạo trên Colab (`wilcoxon_summary.csv`, `figures/ndcg_by_split.png`).

## 4. Trạng thái Phase A theo Implementation.md

| ID | Việc | Trạng thái hiện tại | Bằng chứng |
|---|---|---|---|
| A1 | TLTK 5 bài + Harper citation riêng | **Code sẵn** | `report/Big_Data/TLTK_Big_Data.tex` (5 \bibitem + citation riêng, không [6]) |
| A2 | Sơ đồ kiến trúc riêng 6 tầng | **Xong** | 6 file `bigdata_architecture_{overview,faults}.{html,svg,png}` + `scripts/Big_Data/generate_bigdata_figures.py` |
| A3 | Chạy notebook Colab Run all | **Xong (smoke)** | Run `bigdata_colab_sim_002`, ml-latest-small 100.836 dòng; `metrics.csv` 2.058 dòng (3 split × 2 model); artifact trên Drive `project_recsys/runs/bigdata_colab_sim_002/` |
| A4 | Chạy R thật | **Xong** | `R/wilcoxon_summary.csv` (3 dòng) + `R/ndcg_by_split.png` (40.641 byte, magic PNG) do `Rscript analysis.R` tạo trên Colab |
| A5 | Rà soát câu cấm | **Xong ở mức docs** | grep §2; vẫn phải grep lại thân báo cáo sau khi soạn |
| A6 | Truy vết số | **Xong** | Bảng §1 + `run_manifest.json` (17 artifact, run `002`) |
| A7 | Replica/fault/exception/request-path | **Xong (mô phỏng)** | `fault_injection_log.csv` (OK), `request_log.csv` (3 request), `replica_manifest.json`, `checkpoint.json`, `journal.ndjson`, `run_manifest.json` |

## 4b. Kết quả smoke run thật (2026-12-17)

Run `bigdata_colab_sim_002` dùng **ml-latest-small (100.836 dòng)** để chứng minh kiến trúc chạy được; **không thay** số canonical 25M ở §1/§5. Artifact thật: `validation_summary.json` (100.836 dòng, 0 dòng loại), `metrics.csv` 2.058 dòng, `metrics.json` (mean NDCG@10 ALS: LOO `0,0`, random `0,0018`, temporal `0,0028` — số smoke, không trích vào bảng canonical), `fault_injection_log.csv` (primary corrupt → sha256 mismatch → đọc replica, status OK), `request_log.csv` (OK / OK+fallback / NOT_FOUND), `checkpoint.json`, `journal.ndjson` (8 sự kiện, gồm `finished` và `r_outputs_copied`), `run_manifest.json` (17 artifact). R output thật: `R/wilcoxon_summary.csv` (3 split; n_users 365/592/28) và `R/ndcg_by_split.png`. Bản sao local: `docs/Project/Main/Big_Data/runs/bigdata_colab_sim_002/`; bản chính trên Drive.


## 5. Điều bắt buộc khi chạy Colab

1. Mount Drive; path dataset đúng là `/content/drive/MyDrive/Colab Notebooks/Big Data/movielens-25m/raw` (không có `datasets.` prefix).
2. Notebook tự detect ALS kwargs theo PySpark 3.x/4.x; LOO đã có tie-break `timestamp.desc(), movieId.asc()`.
3. Mọi artifact A7 ghi vào `project_recsys/runs/<run_id>/`; replica/node/rack là **logic giả lập bằng file**, không HDFS thật; request simulation không phải HTTP/API thật.
4. Sau R, cell cuối copy `wilcoxon_summary.csv` + `ndcg_by_split.png` vào `runs/<run_id>/R/` và refresh `run_manifest.json`.
5. Không viết "đã chạy", "fault tolerance thật", "API thật" khi mới chỉ có code/mô phỏng.

## Bổ sung kiểm tra manifest 2026-12-25

- Khi chạy full `01_Cluster_Pipeline.ipynb` (DRY-RUN replay), cell manifest phát hiện `runs/bigdata_gcp_002/run_manifest.json` lệch hash `journal.ndjson` — cùng cơ chế với `bigdata_gcp_fault_001`: manifest hash 19 dòng đầu, dòng `finished` append sau.
- Đã cập nhật hash thực `21fb794b...` cho 002 (repo + R2); 14/14 artifact khớp. Sửa `scripts/Big_Data/bigdata_gcp_pipeline.py` gọi `log_event("finished")` **trước** khi dựng `arts`/manifest để các run sau không lệch.
