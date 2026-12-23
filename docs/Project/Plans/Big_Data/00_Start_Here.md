# Big Data — bắt đầu từ đâu (bản rút gọn, 2026-12-07)

Dùng lại project `Recomendation_System` đang có (MovieLens ml-25m + Spark + audit/baseline). Báo cáo môn Big Data **không viết lại từ đầu**: chỉ đổi trọng tâm từ "đo lường/đánh giá" (PPNCKH) sang "kiến trúc dữ liệu lớn + triển khai Spark/R".

Khung chương lấy từ `docs/Project/Main/Big_Data/report/Big_Data/figures/Report_Guide.png` (tham chiếu cũ; file không còn trong repo) (ảnh bảng trắng, viết tay), TLTK theo **IEEE**.

## Khung báo cáo và nội dung nên điền

| Chương (theo guide) | Nội dung đề xuất | Bài báo ăn khớp |
|---|---|---|
| C1 Tổng quan | 1.1 Giới thiệu đề tài; 1.2 Nội dung/công việc; 1.3 Giới hạn & phạm vi; 1.4 Phương pháp thực hiện (xử lý dữ liệu, xây pipeline, xây mô hình); 1.5 Bố cục | P8 (bối cảnh 4V, Big Data + RS) |
| C2 Cơ sở lý thuyết | 2.1 Giới thiệu chung; 2.2 Các vấn đề liên quan (nghiên cứu / ứng dụng); 2.3 Vấn đề của đề tài | P8 survey, P7 Spark ecosystem, P5 distributed platform, P10 related work |
| C3 Phương pháp / Phân tích | 3.1 Pipeline; 3.2 Mô hình; 3.3 Sequence Diagram; 3.4 Đánh giá | P8 Fig.5–8, P10 Fig.1, C2 distributed architecture, C1 monitoring/R (P14/P9 dự phòng) |
| C4 Thực nghiệm | 4.1 Kết quả; 4.2 chi phí/thời gian; 4.3 mô phỏng kiến trúc; 4.4 so sánh | P11 (RMSE/P/R/F1 + train time), P10 (kiến trúc, mô phỏng) |
| C5 Kết luận | 5.1 Kết luận; 5.2 hướng mở rộng | P10 production; GCP pilot theo `Cluster_Implementation.md`; P9/P14 dự phòng |
| TLTK (IEEE) | **5 bài** [1] Xia, [2] Goyal, [3] Kanavos, [4] Chafiki, [5] Dahdouh trong `docs/References/Papers/BigData_Architecture/README.md` + Harper & Konstan + R Core/ggplot2 (riêng) | — |
| Phụ lục | cấu hình giả lập, lệnh chạy, manifest hash, script R | — |

## Sáu bước làm tiếp

1. Đọc `docs/References/Papers/BigData_Architecture/README.md`. **Chốt 5 bài (2026-12-19, architecture-first)**: P8 (survey), P10 (cụm baseline), C2 Kanavos (thiết kế phân tán), P11 (Hadoop/Spark), C1 Dahdouh (Spark/Hadoop + monitoring + R). P3/P14 xuống dự phòng. Chi tiết: `Architecture_RefCandidate_Assessment.md`; plan cluster: `Cluster_Implementation.md`.
2. Chép Fig.1 (P10) và Fig.5–8 (P8) thành sơ đồ pipeline của riêng đề tài: ingest → HDFS → Spark (ALS/ItemKNN) → metrics → serving. Vẽ lại bằng SVG/LaTex, **không chụp ảnh bản quyền**.
3. Chạy lại smoke test có sẵn trong `docs/Project/Plans/Research/00_QUICKSTART.md` để xác nhận dataset `D:/recsys_data/raw/ml-25m/ratings.csv` (~678 MB, 25,000,095 dòng) và Spark local đọc được. Trên Colab tải ml-25m từ GroupLens.
4. Bắt buộc dùng R: Spark export `metrics.csv` rồi `analysis.R` tính Wilcoxon cặp per-user + Spearman + ggplot2; output thật đã có ở run `bigdata_colab_sim_002`. Theo kiểu C1: Spark/Hadoop tính toán, R phân tích.
5. **Giả lập kiến trúc P10 trên Colab** — giảng viên không yêu cầu chia cụm:

   | Lớp P10 | Thay bằng Colab |
   |---|---|
   | HDFS raw / curated / gold | `/content/hdfs/{raw,curated,gold}/`, file Parquet |
   | YARN + Spark cluster | `SparkSession.builder.master("local[*]")` |
   | Pig / Hive / Mahout batch | Spark SQL + DataFrame thay thế (ghi rõ "thay thế") |
   | Spark MLlib ALS + TF-IDF | `pyspark.ml.recommendation.ALS` |
   | Flask REST + monitoring | cell notebook đọc `metrics.json` |

   Ghi thẳng trong C3/C4: *"mô phỏng kiến trúc trên Colab, không đo scalability cụm thật"*. Không bịa số multi-node.
6. Viết C1→C5 theo bảng trên, TLTK dán đúng 5 chuỗi IEEE trong README, phụ lục chứa manifest hash + lệnh chạy.

## Checklist công nghệ (theo yêu cầu giảng viên)

- [x] Spark — PySpark MLlib ALS có sẵn tại `src/audit/als_rec.py`
- [x] R — `analysis.R` có sẵn và **đã chạy thật trên Colab** (run `002`): Wilcoxon cặp + Spearman + ggplot2, theo C1
- [~] Hadoop/HDFS — giả lập bằng `/content/hdfs/...` trên Colab; winutils tại `D:\recsys_data\tools\hadoop\bin` chỉ dùng khi chạy local Windows
- [x] Pipeline/serving — `colab_simulated_pipeline.ipynb` (22 cell, có mount Drive + A7 cells): HDFS giả lập → Spark ALS/MostPopular → `metrics.json`; không cần Flask thật

## Đã chốt với anh (2026-12-07)

- **Số bài:** 5 — P8, P10, C2 Kanavos, P11, C1 Dahdouh (cập nhật 2026-12-19). P3/P14/P9/P12/P13 dự phòng. Giảng viên không quy định số bài; 5 bài để đúng thói quen PPNCKH.
- **Cụm:** không yêu cầu chia. Code giả lập chạy được trên Colab + đúng kiến trúc P10 là đạt.
- **R:** bắt buộc dùng, vị trí tùy → đặt ở `analysis.R` sau khi Spark xuất metrics.

## Điểm đã kiểm chứng hôm nay

- 6 bài mới P8–P13 tải PDF thành công, magic `%PDF-`, sha256 ghi trong manifest.
- Repo cũ đã verify: `monkey0head/time-to-split` (26★, MIT, 2026-12-13), `sb-ai-lab/RePlay` (416★, Apache-2.0), `ExpediaGroup/kamae` (23★, Apache-2.0) — đều dự phòng. C1/C2 **không có public code**; không bịa link.
- P10 có dataset công khai (Amazon Reviews 2023) nhưng **code chỉ "on request"** — không có repo.
- IEEE Xplore chặn tải tự động (418); dùng author copy arXiv cho P8, ghi rõ provenance.
- Artifact mới: `colab_simulated_pipeline.ipynb` + `analysis.R` trong thư mục này. Notebook đã smoke-test bằng PySpark 4.2 local trên 100.001 dòng ml-25m: 2.562 dòng metrics (3 split × 2 model). Sau lần chạy phải fix 2 lỗi thật: ALS đổi `userIdCol`→`userCol` ở Spark 4.x, và join `pop` trùng cột `rel` → AMBIGUOUS_REFERENCE. Notebook đã auto-detect version và dùng `rel.select("userId")`.
- R đã chạy thật trên Colab (`bigdata_colab_sim_002`); local vẫn không có Rscript, không ghi là chạy local.
- Artifact triển khai mới: `TLTK_Big_Data.tex` (A1, đã đổi [3]/[5]), `Provenance_and_Checks.md` (A5/A6), `Cluster_Implementation.md` (GCP pilot). Notebook 22 cell + smoke run `bigdata_colab_sim_002` có artifact thật; sequence diagram ở mục 3.3.
