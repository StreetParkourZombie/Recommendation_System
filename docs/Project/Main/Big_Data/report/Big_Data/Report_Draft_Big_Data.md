# Báo cáo Big Data — bản nháp triển khai (2026-12-14)

> Trạng thái: đã có khung C1–C5, số canonical, TLTK và truy vết số. **Chưa chèn output A3/A4 thật** vì chưa chạy Colab. Không viết "đã chạy" khi chưa có artifact.

## C1. Tổng quan

### 1.1 Giới thiệu đề tài
Đề tài xây dựng hệ thống gợi ý phim trên tập MovieLens ml-25m theo hướng **kiến trúc dữ liệu lớn**: ingest → lưu trữ phân tán giả lập → xử lý Spark → exporting metrics → phân tích bằng R → serving mô phỏng. Trọng tâm môn Big Data là **kiến trúc và triển khai Spark/R**, không phải chỉ đo điểm gợi ý. Bài survey [1] chỉ ra ba thách thức sparsity, scalability và diversity khi đưa recommendation system lên dữ liệu lớn; đề tài đối chiếu các thách thức đó bằng pipeline thực chạy trên dữ liệu 25 triệu tương tác.

### 1.2 Nội dung / công việc
- Tái dùng dataset, baseline và protocol của project PPNCKH, không viết lại từ đầu.
- Mô phỏng kiến trúc của [2] trên Colab: HDFS/YARN → thư mục local + `master("local[*]")`; Pig/Hive/Mahout → Spark SQL/DataFrame; Flask → cell notebook đọc `metrics.json`.
- So sánh ba chiến lược chia tập: random 80/20, temporal global, leave-one-out có tie-break `movieId`.
- Dùng R sau Spark để kiểm định Wilcoxon cặp, Spearman và vẽ boxplot NDCG theo kiểu [5].
- Bổ sung mô phỏng chịu lỗi ở mức file: replica logic, checksum, fault injection, checkpoint/journal, request-path (A7).

### 1.3 Giới hạn / phạm vi
Không dựng cụm HDFS thật, không đo scalability đa node, không triển khai API production. Mọi replica/node/rack là **logic giả lập bằng file**; không gán `RF=3` hay "fault tolerance thật" cho project. Số của [2] (3 node, RF=3, RMSE≈0,94, P@10≈0,74) chỉ là số công bố của bài, không phải kết quả project.

### 1.4 Phương pháp
Pipeline gồm năm tầng: ingest (`ratings.csv`) → curated Parquet → gold (3 split) → Spark ALS/MostPopular → `metrics.csv/json` → R + serving simulation. Kiến trúc được vẽ lại bằng SVG/LaTeX của đề tài, không chụp ảnh bản quyền [1], [2]. Dataset được trích theo license GroupLens (Harper & Konstan, citation riêng).

### 1.5 Bố cục
C1 tổng quan; C2 cơ sở lý thuyết; C3 phương pháp/kiến trúc; C4 thực nghiệm; C5 kết luận; TLTK IEEE 5 bài + citation dataset; phụ lục cấu hình, lệnh chạy, manifest hash, output R và log mô phỏng.

## C2. Cơ sở lý thuyết

### 2.1 Big Data và recommendation system
[1] tổng hợp các pipeline MapReduce/Hadoop/Spark-on-HDFS/YARN và bốn đặc tính 4V. Đề tài dùng Spark và DataFrame để thay thế các bước batch của [2], trong đó ALS là thành phần bắt buộc.

### 2.2 Nghiên cứu và ứng dụng liên quan
[2] dựng hybrid ALS+TF-IDF trên cụm 3 node với Flask orchestration; code chỉ "available on request". [4] so sánh ALS-WR, RUME, decision tree và hybrid trên Hadoop/Spark với MovieLens 100k–10M; decision tree suy ở dataset lớn. [3] chỉ ra kết quả offline thay đổi đáng kể theo chiến lược split và ảnh hưởng tới xếp hạng mô hình. [5] dùng SparkR cho correlation clustering và IBCF, là nguồn trực tiếp cho việc dùng R ở bước phân tích.

### 2.3 Vấn đề của đề tài
Các bài trên hoặc dùng một split cố định ([2], [5]), hoặc chỉ báo RMSE/P/R/F1/time ([4]), hoặc xét validity của split cho sequential recommendation trên dataset khác ([3]). Chưa có bài trong tập đo đồng thời rò rỉ do split, popularity bias/độ phủ đuôi dài và chi phí xử lý trên cùng một pipeline Big Data. Đề tài lấp khoảng trống đó bằng measurements trên ml-25m, trong khi chỉ **mô phỏng** lớp hạ tầng.

## C3. Phương pháp / Phân tích

### 3.1 Pipeline dữ liệu và sơ đồ
Sơ đồ `bigdata_architecture_overview.png` gồm 6 tầng kèm control plane: ingest → schema check/quarantine → curated/replica logic → gold 3 split → Spark ALS/MostPopular → metrics + R/serving. Sơ đồ `bigdata_architecture_faults.png` mô tả replica fallback, task retry/lineage, checkpoint/journal và fault-injection log. Ghi chú bắt buộc: *"Mô phỏng kiến trúc Goyal 2026 trên Colab; không đo scalability cụm thật."*

### 3.2 Mô hình
Spark MLlib ALS (rank 10, maxIter 10, regParam 0.1, seed 42) và MostPopular tính trên train. Tham số ALS tự detect theo phiên bản PySpark (`userIdCol/itemIdCol` cho 3.x, `userCol/itemCol` cho 4.x). Không dùng TF-IDF ở lần nộp bắt buộc; đó là hạng mục Phase B1.

### 3.3 Đánh giá và kiến trúc chịu lỗi
NDCG@10 được định nghĩa rõ trong `Metrics.md`, relevance threshold `rating ≥ 4,0`, popularity tính trên train, top-10 có tie-break `movieId` để ổn định. LOO dùng `timestamp desc, movieId asc`; tie-break là tất định nhưng **không phải thứ tự thời gian thật** (1.799.454 nhóm cùng giây). A7 bổ sung validation_summary, replica_manifest, fault_injection_log, checkpoint/journal, request_log và run_manifest trong `project_recsys/runs/<run_id>/`; replica/request chỉ là mô phỏng file/hàm, không phải HDFS/API thật. R đọc `metrics.csv` và xuất `wilcoxon_summary.csv` + PNG — **đã chạy thật** ở run `bigdata_colab_sim_002`.

Smoke run trên Colab (ml-latest-small 100.836 dòng) đã tạo artifact thật trong `project_recsys/runs/bigdata_colab_sim_002/`: `metrics.csv` 2.058 dòng (3 split × 2 model), `validation_summary.json` (0 dòng loại), `fault_injection_log.csv` (primary corrupt → đọc replica, OK), `request_log.csv` (OK / OK+fallback / NOT_FOUND), `checkpoint.json`, `journal.ndjson`, `run_manifest.json` (17 artifact), và `R/wilcoxon_summary.csv` + `R/ndcg_by_split.png`. **Đây là bằng chứng kiến trúc chạy được, không phải số canonical 25M**; bảng kết quả §4.1 vẫn dùng số C/D/E-fix.


## C4. Thực nghiệm

> **Quy ước nguồn số:** báo cáo Big Data **không chạy lại ml-25m trên Colab**. Số §4.1 là số canonical đã đo ở PPNCKH (run `20261126_134605_09_compare_and_reversal_6b0b99be`), tái dùng có truy vết. Colab chỉ chạy smoke 100.836 dòng để chứng minh kiến trúc + A3/A4/A7. Không trộn hai nguồn số. Plan `Implementation.md` L15/L24 và `Synthesis_Matrix.md` §5 đã chốt nguyên tắc này.

### 4.1 Kết quả (số canonical)
- Dataset: 25.000.095 tương tác; 162.541 user; 59.047 phim; 1995-01-09 → 2019-11-21.
- Rò rỉ user-relative: random 98,9158%; temporal 0%; LOO 0%. Rò rỉ toàn cục LOO 99,9988%.
- Hệ quả đổi split: unseen item temporal 8,7595%; cold-start user 4.235.246 dòng; eval user ALS 158.626 / 6.214 / 95.977.
- NDCG@10 ALS: 0,2581 (random) / 0,1332 (temporal) / 0,0469 (LOO). Không so trực tiếp hai quần thể khác nhau.
- Bias/coverage: bias_ratio Pop 101–165×, ALS 11–12×; Gini 0,97–0,9998; longtail_coverage = 0 ở cả 3 split. Không viết "ALS đã xử lý popularity bias".

### 4.2 Chi phí / thời gian
ALS fit 35–39 s/split trên CPU; SASRec+CE >1000 s/split trên GPU. Hai nhóm thiết bị phải đứng riêng; không kết luận "GPU đắt hơn CPU bao nhiêu lần" từ bảng trộn.

### 4.3 Mô phỏng kiến trúc và chịu lỗi
Notebook 22 cell chạy trên Colab, mount Drive, ghi artifact vào `project_recsys/runs/<run_id>/`. Các tình huống mô phỏng: primary corrupt → đọc replica qua manifest; task/stuck → retry cùng input, seed cố định, artifact cũ không bị ghi đè; dòng malformed/null → quarantine. Request-path gồm OK, primary broken/fallback, missing/NOT_FOUND — tất cả ghi `request_log.csv`. Chưa có số latency P99 hay API production.

### 4.4 So sánh với bài báo
Đối chiếu xu hướng với [4] và kiến trúc với [2]; đối chiếu định nghĩa split với [3]; đối chiếu vai trò R với [5]. Số của bài luôn gắn tên bài, không trộn vào bảng project.

## C5. Kết luận

### 5.1 Kết luận
Pipeline Big Data cho gợi ý phim chạy được trên Colab với Spark ALS/MostPopular, 3 split và xuất metrics; kiến trúc [2] được mô phỏng đúng lớp nhưng không có cụm thật. Đo được hiện tượng đổi split làm NDCG ALS giảm 0,2581 → 0,0469 và tập user đánh giá co từ 158.626 xuống 95.977 — minh chứng cho cảnh báo của [3]. R đảm nhiệm kiểm định thống kê như [5].

### 5.2 Hướng mở rộng
Phase B: TF-IDF fallback từ `genres`/`tags`, re-rank MMR/ε-greedy, đo chi phí cùng thiết bị. Phase C (môn Hệ thống gợi ý): RePlay đối soát metric, Kamae Spark→Keras, Flask REST thật và convergent validity offline↔online. Không hứa cụm thật hay API thật trong báo cáo Big Data này.

## TLTK và phụ lục

- TLTK IEEE 5 bài + Harper & Konstan: `TLTK_Big_Data.tex`.
- Truy vết số + cảnh báo artifact simulation: `Provenance_and_Checks.md`.
- Output A3/A4 sẽ dán vào phụ lục sau khi chạy Colab: `metrics.csv/json`, `wilcoxon_summary.csv`, `ndcg_by_split.png`, `fault_injection_log.csv`, `replica_manifest.json`, `request_log.csv`, `run_manifest.json`.
