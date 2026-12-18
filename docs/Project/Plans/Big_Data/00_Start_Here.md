# Big Data — bắt đầu từ đâu (bản rút gọn, 2026-12-07)

Dùng lại project `Recomendation_System` đang có (MovieLens ml-25m + Spark + audit/baseline). Báo cáo môn Big Data **không viết lại từ đầu**: chỉ đổi trọng tâm từ "đo lường/đánh giá" (PPNCKH) sang "kiến trúc dữ liệu lớn + triển khai Spark/R".

Khung chương lấy từ `docs/Project/Main/Big_Data/report/Big_Data/figures/Report_Guide.png` (tham chiếu cũ; file không còn trong repo) (ảnh bảng trắng, viết tay), TLTK theo **IEEE**.

## Khung báo cáo và nội dung nên điền

| Chương (theo guide) | Nội dung đề xuất | Bài báo ăn khớp |
|---|---|---|
| C1 Tổng quan | 1.1 Giới thiệu đề tài; 1.2 Nội dung/công việc; 1.3 Giới hạn & phạm vi; 1.4 Phương pháp thực hiện (xử lý dữ liệu, xây pipeline, xây mô hình); 1.5 Bố cục | P8 (bối cảnh 4V, Big Data + RS) |
| C2 Cơ sở lý thuyết | 2.1 Giới thiệu chung; 2.2 Các vấn đề liên quan (nghiên cứu / ứng dụng); 2.3 Vấn đề của đề tài | P8 survey, P7 Spark ecosystem, P5 distributed platform, P10 related work |
| C3 Phương pháp / Phân tích | 3.1 Pipeline dữ liệu (3 bước có sơ đồ); 3.2 Mô hình; 3.3 Đánh giá | P8 Fig.5–8, P10 Fig.1, P14 pipeline/split, P3 Spark+R (P9/P13 dự phòng) |
| C4 Thực nghiệm | 4.1 Kết quả; 4.2 chi phí/thời gian; 4.3 mô phỏng kiến trúc; 4.4 so sánh | P11 (RMSE/P/R/F1 + train time), P10 (kiến trúc, mô phỏng) |
| C5 Kết luận | 5.1 Kết luận; 5.2 hướng mở rộng | P10 (production); P9 RePlay (dự phòng) |
| TLTK (IEEE) | **5 bài** [1]–[5] trong `docs/References/Papers/BigData_Architecture/README.md` + Harper & Konstan | — |
| Phụ lục | cấu hình giả lập, lệnh chạy, manifest hash, script R | — |

## Sáu bước làm tiếp

1. Đọc `docs/References/Papers/BigData_Architecture/README.md`. **Chốt 5 bài**: P8 (C2 survey), P10 (C3 kiến trúc), **P14 (C3 pipeline/split, thay P9 vì RePlay là demo 4 trang)**, P11 (C4), P3 (R + Spark). P9/P12/P13 chỉ dự phòng. Bảng đối chiếu bài ↔ project, gap và kế hoạch cải tiến: `Paper_Comparision.md` cùng thư mục. Phân tích chi tiết (bài phù hợp / kiến trúc / backlog / kiểm chứng): `docs/References/Papers/BigData_Architecture/Exploration/00_README.md`.
2. Chép Fig.1 (P10) và Fig.5–8 (P8) thành sơ đồ pipeline của riêng đề tài: ingest → HDFS → Spark (ALS/ItemKNN) → metrics → serving. Vẽ lại bằng SVG/LaTex, **không chụp ảnh bản quyền**.
3. Chạy lại smoke test có sẵn trong `docs/Project/Plans/Research/00_QUICKSTART.md` để xác nhận dataset `D:/recsys_data/raw/ml-25m/ratings.csv` (~678 MB, 25,000,095 dòng) và Spark local đọc được. Trên Colab tải ml-25m từ GroupLens.
4. Bắt buộc dùng R: Spark export `metrics.csv` rồi script `analysis.R` tính Wilcoxon cặp per-user + Spearman correlation + ggplot2; ảnh/output đưa vào phụ lục. Theo kiểu P3: Spark tính toán, R thống kê.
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
- [x] R — `analysis.R` có sẵn: Wilcoxon cặp + Spearman + ggplot2, theo P3
- [~] Hadoop/HDFS — giả lập bằng `/content/hdfs/...` trên Colab; winutils tại `D:\recsys_data\tools\hadoop\bin` chỉ dùng khi chạy local Windows
- [x] Pipeline/serving — `colab_simulated_pipeline.ipynb` (22 cell, có mount Drive + A7 cells): HDFS giả lập → Spark ALS/MostPopular → `metrics.json`; không cần Flask thật

## Đã chốt với anh (2026-12-07)

- **Số bài:** 5 — P3, P8, P10, P11, P14 (P9 RePlay bị loại vì là demonstration paper 4 trang; giữ làm công cụ tham khảo). Giảng viên không quy định; theo thói quen PPNCKH.
- **Cụm:** không yêu cầu chia. Code giả lập chạy được trên Colab + đúng kiến trúc P10 là đạt.
- **R:** bắt buộc dùng, vị trí tùy → đặt ở `analysis.R` sau khi Spark xuất metrics.

## Điểm đã kiểm chứng hôm nay

- 6 bài mới P8–P13 tải PDF thành công, magic `%PDF-`, sha256 ghi trong manifest.
- 3 repo công khai verify qua GitHub API: `monkey0head/time-to-split` (26★, MIT, 2026-12-13), `sb-ai-lab/RePlay` (416★, Apache-2.0), `ExpediaGroup/kamae` (23★, Apache-2.0).
- P10 có dataset công khai (Amazon Reviews 2023) nhưng **code chỉ "on request"** — không có repo.
- IEEE Xplore chặn tải tự động (418); dùng author copy arXiv cho P8, ghi rõ provenance.
- Artifact mới: `colab_simulated_pipeline.ipynb` + `analysis.R` trong thư mục này. Notebook đã smoke-test bằng PySpark 4.2 local trên 100.001 dòng ml-25m: 2.562 dòng metrics (3 split × 2 model). Sau lần chạy phải fix 2 lỗi thật: ALS đổi `userIdCol`→`userCol` ở Spark 4.x, và join `pop` trùng cột `rel` → AMBIGUOUS_REFERENCE. Notebook đã auto-detect version và dùng `rel.select("userId")`.
- R chưa chạy thật máy này (không có R); Colab có cell `apt-get install r-base r-cran-ggplot2` + `Rscript analysis.R`.
- Artifact triển khai mới: `docs/Project/Main/Big_Data/report/Big_Data/TLTK_Big_Data.tex` (A1), `Provenance_and_Checks.md` (A5/A6). Notebook đã bổ sung A7 (validation/quarantine, checkpoint/journal, replica logic, fault injection, request-path, run manifest) + mount Drive; **chưa chạy Colab**.
