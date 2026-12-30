# Kế hoạch viết Chương 1 — Tổng quan

## 1. Mục tiêu

Viết Chương 1 theo cấu trúc Big Data `Report_Structure.md`, **không** theo template Research Methods (DIKW/đạo đức). Mạch trình bày: giới thiệu đề tài (bài toán, động cơ) → nội dung nghiên cứu (mục tiêu, câu hỏi) → giới hạn phạm vi (dữ liệu, kỹ thuật, giới hạn) → phương pháp thực hiện (pipeline, thí nghiệm) → bố cục báo cáo. Chương này là **tổng quan đề tài**, không phải hệ thống hóa lý thuyết.

## 2. Nguồn và nguyên tắc đối chiếu

- `docs/About/Report_Structure.md`: cấu trúc bắt buộc Big Data — Chương 1 gồm 5 mục (1.1 Giới thiệu, 1.2 Nội dung nghiên cứu, 1.3 Giới hạn phạm vi, 1.4 Phương pháp thực hiện, 1.5 Bố cục).
- `docs/Project/Main/Big_Data/Synthesis_Matrix.md`: ma trận 5 bài TLTK, khoảng trống architecture-first, bằng chứng GCP pilot.
- `docs/Project/Main/Big_Data/System_Context.md`, `Dataset_Selection.md`, `Planning.md`: context đề tài, bộ dữ liệu MovieLens 25M, protocol.
- Runs `bigdata_gcp_001` đến `bigdata_gcp_fault_002`: artifact thực nghiệm (manifest, journal, fault log, replica validation).
- Bài tham khảo MIT26101 (Trạng Si Bàn) và MIT26203 (Nguyễn Ngọc Huy): học cách trình bày Chương 1 "Tổng quan" với bảng tóm tắt dữ liệu, câu hỏi nghiên cứu, giới hạn phạm vi.
- Plan Deep Learning `Chapter_1_Implementation.md`: học cách lập plan chi tiết, **nhưng nội dung khác** (Deep Learning viết về otoscopy classification, đây viết về recommendation system architecture).

**Lưu ý quan trọng**:
- **Chương 1 Big Data ≠ Chương 1 Research Methods**: Big Data viết "Tổng quan đề tài" (giới thiệu bài toán, mục tiêu, phạm vi, phương pháp), Research Methods viết "Hệ thống hóa lý thuyết" (DIKW, tư duy, quy trình, đạo đức). **Tuân theo cấu trúc Big Data**, không viết DIKW/đạo đức vào Chương 1.
- Học từ bài tham khảo: cách dùng bảng để tóm tắt (Bảng 1.1 thuật ngữ, Bảng 1.2 vai trò mốc thời gian, Bảng 1.3 câu hỏi nghiên cứu, Bảng 1.4 giới hạn phạm vi, Bảng 1.5 giai đoạn thực hiện, Bảng 1.6 cấu trúc chương); cách viết gọn, có căn cứ, nêu rõ từng câu hỏi nghiên cứu (RQ1, RQ2, RQ3) với bảng tóm tắt.
- **Không** lấy nội dung/số liệu của bài tham khảo (họ làm Olist e-commerce, NYC taxi streaming, không phải recommendation system). Chỉ học cách trình bày.

## 3. Outline nội dung

### 1.1 Giới thiệu đề tài

#### Bối cảnh và động cơ

- **Bối cảnh**: hệ thống gợi ý (recommendation system) là thành phần quan trọng trong e-commerce, streaming, social media; giúp người dùng tìm item phù hợp từ hàng triệu lựa chọn. Collaborative filtering dựa trên ma trận user-item interaction (ratings, clicks, views) để dự đoán sở thích. Khi dữ liệu lớn (hàng triệu users, items, interactions), cần kiến trúc phân tán (Spark, HDFS) để xử lý.
- **Động cơ**: nhiều nghiên cứu đề xuất thuật toán recommendation (ALS, matrix factorization, deep learning), nhưng ít nghiên cứu tập trung vào **kiến trúc phân tán** và **tính tái lập/truy vết** của pipeline. Goyal 2026 [P10] xây dựng cụm Hadoop-Spark 3 node với ALS, nhưng stack nặng (Pig, Hive, Mahout), code on request, chưa có artifact truy vết. Kanavos 2018 [C1] thiết kế kiến trúc phân tán nhưng không có MovieLens/public code. Chafiki 2024 [P11] đối chiếu Hadoop/Spark nhưng chưa có fault injection hoặc replica validation.
- **Vấn đề**: cần kiến trúc rút gọn hơn P10 (Spark SQL thay Pig/Hive/Mahout), có artifact truy vết (manifest, journal, checkpoint, fault log, replica validation) để đảm bảo tính tái lập, và có khả năng chịu lỗi (fault tolerance) khi replica bị corrupt.

#### Đề tài và đóng góp

- **Đề tài**: "Thiết kế kiến trúc chịu lỗi có truy vết cho hệ gợi ý bằng mô phỏng Spark-HDFS trên MovieLens" (tên đề tài A2 từ `Project_Title_Options.md`).
- **Đóng góp**:
  1. **Kiến trúc rút gọn**: Spark SQL + ALS/MostPopular thay stack Pig/Hive/Mahout của P10; vẫn giữ HDFS RF=3 và phân tán trên 3 worker.
  2. **Artifact truy vết (A7)**: thêm lớp `run_manifest.json`, `journal.ndjson`, `checkpoint.json`, `fault_injection_log.csv`, `request_log.csv`, `replica_manifest.json`, `validation_summary.json` để người khác dựng lại pipeline; sequence diagram 3.3 (port từ C1).
  3. **Fault tolerance validation**: fault injection (corrupt primary replica), so sánh metrics.json của primary vs replica, quan sát HDFS khôi phục từ replica thứ hai/thứ ba.
  4. **Split strategy audit**: so sánh 3 split (random80_20, temporal_global, leave_one_out) để phát hiện data leakage và bias; phân tích ảnh hưởng của split đến NDCG của ALS và MostPopular.
- **Phạm vi**: kiểm chứng trên pilot Colab (mô phỏng) và GCP Dataproc (3 worker e2-highmem-2); **không** khẳng định scalability lên 100 node, **không** thay số canonical của PPNCKH.

### 1.2 Nội dung nghiên cứu

#### 1.2.1 Mục tiêu

- **Mục tiêu tổng quát**: thiết kế và kiểm chứng kiến trúc recommendation system phân tán có artifact truy vết và fault tolerance, dựa trên Spark-HDFS, trên dữ liệu MovieLens 25M.
- **Mục tiêu cụ thể**:
  1. Xây dựng pipeline Spark SQL + ALS/MostPopular với HDFS RF=3, tạo artifact A7 (manifest, journal, checkpoint, fault log, replica, request log, validation).
  2. So sánh 3 split strategies (random80_20, temporal_global, leave_one_out) và đánh giá ảnh hưởng đến NDCG, phát hiện data leakage.
  3. Thực hiện fault injection (corrupt primary replica), quan sát HDFS khôi phục từ replica thứ hai/thứ ba, so sánh metrics.json của primary vs replica.
  4. Kiểm chứng tính tái lập: manifest checksum, protocol seed 42, tie-break timestamp desc/movieId asc, validation schema.
  5. Pilot trên Colab (smoke test 22 cell) và GCP Dataproc (1 master e2-standard-4 + 3 worker e2-highmem-2, Dataproc 2.2.90-debian12).

#### 1.2.2 Câu hỏi nghiên cứu

Lập bảng 1.1 "Câu hỏi nghiên cứu và bằng chứng kiểm chứng" (học từ MIT26203 Bảng 1.3, MIT26101 Bảng 1.2):

| Mã | Câu hỏi | Bằng chứng chính |
|---|---|---|
| **RQ1** | Kiến trúc Spark-HDFS có artifact A7 có tái lập được không? | Manifest checksum 14/14 khớp (`bigdata_gcp_003`); validation summary 25.000.095 rows / 0 reject; protocol seed 42, tie-break rõ ràng; run_manifest.json ghi platform/note. |
| **RQ2** | Ba split strategies (random, temporal, leave_one_out) ảnh hưởng thế nào đến NDCG của ALS và MostPopular? | So sánh NDCG qua `metrics.json`: random80_20 (158.741 test), temporal_global (6.262 test), leave_one_out (96.003 test); phân tích ALS anomaly trên leave_one_out (NDCG≈0 do cold-start). |
| **RQ3** | HDFS RF=3 khôi phục được dữ liệu khi primary replica bị corrupt không? | Fault injection log (`bigdata_gcp_fault_001`, `bigdata_gcp_fault_002`): corrupt primary block → HDFS tự động đọc replica thứ hai; so sánh `metrics.json` và `metrics_primary_corrupt.json`; hdfs dfsadmin -report 3 Live Nodes / 0 under-replicated. |
| **RQ4** | Pipeline có trace được qua journal và checkpoint không? | `journal.ndjson` ghi 86 jobs / 155 stages (application_1798194564146_0001, 17:34–18:02); `checkpoint.json` ghi trạng thái cuối run (status, timestamp, artifact count); request_log.csv ghi lịch sử tạo cluster/submit job. |

**Lưu ý**: không gọi là "giả thuyết nghiên cứu" vì đây là kiểm chứng kiến trúc (architecture validation), không phải test hypothesis về hiệu suất model.

### 1.3 Giới hạn và phạm vi nghiên cứu

Lập bảng 1.2 "Giới hạn và phạm vi nghiên cứu" (học từ MIT26203 Bảng 1.4, MIT26101 Bảng 1.3):

| Chiều phạm vi | Lựa chọn của đề tài | Lý do / giới hạn |
|---|---|---|
| **Nguồn dữ liệu** | MovieLens 25M (25.000.095 ratings, 162.541 users, 59.047 movies, timestamp 1995–2019) | Bộ dữ liệu công khai, đã ẩn danh, có license nghiên cứu; **không** phải dữ liệu thương mại/production. |
| **Split strategies** | 3 splits: random80_20 (train 80%, test 20%, seed 42); temporal_global (train trước 2018-01-01, test sau); leave_one_out (mỗi user 1 item test) | So sánh ảnh hưởng đến NDCG; phát hiện data leakage (temporal vs random); cold-start (leave_one_out). |
| **Models** | ALS (rank 10, maxIter 10, regParam 0.1) và MostPopular (baseline) | **Không** so sánh deep learning (NCF, BERT4Rec) vì tập trung vào kiến trúc, không phải độ chính xác model. |
| **Metrics** | NDCG (normalized discounted cumulative gain) | Đo ranking quality; **không** dùng RMSE/MAE (rating prediction) vì focus là top-N recommendation. |
| **Môi trường** | Colab smoke test (22 cell, `bigdata_colab_sim_002`) + GCP Dataproc pilot (1 master e2-standard-4 + 3 worker e2-highmem-2, HDFS RF=3) | **Không** khẳng định scalability lên 100 node; **không** có production deployment. |
| **Fault injection** | Corrupt primary replica, quan sát HDFS khôi phục từ replica thứ hai | **Không** test node crash hoặc network partition; **không** có high availability (HA) setup. |
| **Artifact** | 7 loại artifact (manifest, journal, checkpoint, fault log, request log, replica, validation) | Artifact cho phép tái lập pipeline; **không** khẳng định đã có người ngoài chạy lại độc lập. |

**Giới hạn diễn giải**:
- Kết quả chỉ áp dụng cho MovieLens 25M, protocol seed 42, tie-break timestamp desc/movieId asc, ALS rank 10/maxIter 10/regParam 0.1. Thay đổi tham số hoặc dữ liệu sẽ cho kết quả khác.
- NDCG của ALS trên leave_one_out ≈ 0 (anomaly) là hiện tượng quan sát, **không** khẳng định ALS không phù hợp với leave_one_out mà không phân tích thêm (có thể do cold-start, tham số chưa tối ưu, hoặc đặc điểm dữ liệu).
- Pilot GCP chỉ chạy một lần với cấu hình cụ thể (Dataproc 2.2.90-debian12, e2-highmem-2); **không** có stress test, scalability test, hoặc cost analysis.

### 1.4 Phương pháp thực hiện

#### 1.4.1 Xác định dữ liệu

- **Nguồn**: MovieLens 25M từ GroupLens Research (Harper & Konstan), download từ `https://files.grouplens.org/datasets/movielens/ml-25m.zip`.
- **Schema**: 7 file CSV (ratings.csv, movies.csv, links.csv, tags.csv, genome-scores.csv, genome-tags.csv, README.txt).
- **Validation**: kiểm tra schema (userId, movieId, rating, timestamp), count rows (25.000.095), check nulls (0), verify timestamp range (1995–2019), ghi `validation_summary.json`.
- **Manifest**: tính sha256 của 7 file, ghi `00_source_manifest.json` trên R2 bucket; đảm bảo byte-for-byte reproducibility.

#### 1.4.2 Xây dựng Pipeline

Pipeline gồm 4 bước (giải thích rõ hơn ở Chương 3, chỉ liệt kê ở đây):

**Bước 1: Data Ingestion**
- Load ratings.csv vào Spark DataFrame, validate schema, filter invalid rows (nếu có).
- Ghi `validation_summary.json` (rows_before, rows_rejected, rules).

**Bước 2: Split Data**
- Tạo 3 split: random80_20 (seed 42), temporal_global (threshold 2018-01-01), leave_one_out (mỗi user 1 item test, tie-break timestamp desc/movieId asc).
- Ghi `checkpoint.json` (split name, train count, test count, timestamp).

**Bước 3: Train Models**
- Train ALS (rank 10, maxIter 10, regParam 0.1) và MostPopular trên train set.
- Ghi `journal.ndjson` (job_id, stage_id, timestamp, status).

**Bước 4: Evaluate**
- Tính NDCG trên test set, ghi `metrics.json` (split, model, mean NDCG, count).
- So sánh 3 split và 2 model, vẽ biểu đồ `ndcg_by_split.png`.

**Artifact A7**: mỗi run tạo 7 loại artifact (manifest, journal, checkpoint, fault log, request log, replica, validation), ghi trong `run_manifest.json` với sha256 checksum.

#### 1.4.3 Xây dựng thí nghiệm

Lập bảng 1.3 "Các giai đoạn thực hiện và artifact kiểm tra" (học từ MIT26203 Bảng 1.5):

| Giai đoạn | Đầu vào | Đầu ra kiểm tra | Artifact |
|---|---|---|---|
| **1. Smoke test Colab** | ml-25m.zip, notebook 22 cell | 22/22 cell OK, `bigdata_colab_sim_002` | run_manifest.json, metrics.json (không HDFS) |
| **2. GCP Pilot** | ml-25m.zip, Dataproc cluster (1 master + 3 worker) | 8/8 cell OK, `bigdata_gcp_003`, manifest 14/14 khớp | run_manifest.json, journal.ndjson, checkpoint.json, metrics.json, validation_summary.json, hdfs dfsadmin -report |
| **3. Fault Injection** | GCP cluster + corrupt script | fault_injection_log.csv, replica_manifest.json, metrics_primary_corrupt.json | So sánh primary vs replica; HDFS khôi phục thành công |
| **4. R Analysis** | metrics.csv (546.660 rows) | Wilcoxon test, Spearman correlation, biểu đồ PNG | wilcoxon_summary.csv, r_stdout.txt |

**Protocol**:
- Seed 42 cho random split.
- Tie-break: timestamp desc, movieId asc (khi nhiều item cùng rating).
- ALS tham số: rank 10, maxIter 10, regParam 0.1 (không tune vì focus là kiến trúc, không phải độ chính xác).
- HDFS RF=3: mỗi block có 3 replica trên 3 worker khác nhau.

#### 1.4.4 Sequence Diagram (quan trọng)

Vẽ Sequence Diagram 3.3 (port từ C1 Kanavos 2018) để mô tả luồng tương tác giữa các thành phần:
- User → Notebook: submit job
- Notebook → Spark Master: create DataFrame, train ALS
- Spark Master → Worker 1/2/3: distribute tasks
- Worker 1/2/3 → HDFS NameNode: read/write blocks
- HDFS NameNode → DataNode 1/2/3: replicate blocks (RF=3)
- Worker 1/2/3 → Spark Master: return results
- Spark Master → Notebook: aggregate metrics
- Notebook → Artifact: write manifest/journal/checkpoint

(Chi tiết ở Chương 3, chỉ nêu tổng quan ở đây.)

### 1.5 Bố cục báo cáo

Lập bảng 1.4 "Cấu trúc các chương trong báo cáo" (học từ MIT26203 Bảng 1.6, MIT26101):

| Chương | Nội dung chính | Câu hỏi được trả lời |
|---|---|---|
| **Chương 1: Tổng quan** | Giới thiệu đề tài, nội dung nghiên cứu (mục tiêu, câu hỏi RQ1–RQ4), giới hạn phạm vi (dữ liệu, split, model, môi trường), phương pháp thực hiện (pipeline 4 bước, artifact A7), bố cục báo cáo | Đề tài làm gì? Tại sao cần làm? Phạm vi và giới hạn là gì? |
| **Chương 2: Cơ sở lý thuyết** | Công nghệ sử dụng (Spark SQL, HDFS, ALS, NDCG); các nghiên cứu liên quan (5 bài TLTK: Xia 2024 survey, Goyal 2026 P10, Kanavos 2018 C1, Chafiki 2024 P11, Dahdouh 2019 C2); các vấn đề tồn đọng (khoảng trống architecture-first) | Spark-HDFS hoạt động thế nào? ALS/NDCG là gì? Các nghiên cứu trước làm gì và còn thiếu gì? |
| **Chương 3: Phân tích và đề xuất** | Phân tích và đề xuất giải pháp (pipeline 4 bước chi tiết: Data Ingestion, Split, Train, Evaluate); độ đo (NDCG); Sequence Diagram (User → Notebook → Spark → HDFS → Worker → Artifact) | Pipeline có các bước nào? Các thành phần tương tác thế nào? Artifact A7 được tạo ở đâu? |
| **Chương 4: Thực nghiệm và đánh giá** | Môi trường thực nghiệm (Colab smoke, GCP pilot); kết quả split comparison (Bảng 4.1 NDCG by split/model); kết quả fault injection (Bảng 4.2 primary vs replica); kết quả artifact validation (Bảng 4.3 manifest checksum 14/14); R analysis (Wilcoxon, Spearman, biểu đồ) | Chạy thực nghiệm trên môi trường nào? NDCG của 3 split và 2 model là bao nhiêu? HDFS khôi phục thành công không? Artifact có tái lập không? |
| **Chương 5: Kết luận** | Tóm tắt đóng góp (kiến trúc rút gọn, artifact A7, fault tolerance, split audit); hạn chế (pilot scale, không HA, ALS anomaly leave_one_out); hướng phát triển (scale lên 100 node, thêm deep learning model, production deployment, cost analysis) | Đề tài đạt được gì? Hạn chế là gì? Hướng phát triển thế nào? |

**Dấu vết từ câu hỏi nghiên cứu đến bảng kết quả** (học từ MIT26203 Mục 1.5.1):
- RQ1 (tái lập) → Bảng 4.3 manifest checksum, validation_summary.json.
- RQ2 (split strategies) → Bảng 4.1 NDCG by split/model, Hình 4.1 ndcg_by_split.png.
- RQ3 (fault tolerance) → Bảng 4.2 primary vs replica, fault_injection_log.csv, hdfs dfsadmin -report.
- RQ4 (trace) → journal.ndjson (86 jobs / 155 stages), checkpoint.json, request_log.csv.

## 4. Quy tắc biên tập

- Mỗi luận điểm có một vị trí chính; tránh lặp lại định nghĩa hoặc caveat ở nhiều nơi.
- Ưu tiên đoạn ngắn, câu có chủ thể rõ; thuật ngữ tiếng Anh giữ nguyên khi cần (ALS, NDCG, HDFS, Spark SQL, RF) và giải nghĩa lần đầu xuất hiện.
- **Có thể** nêu số liệu kết quả định tính trong Chương 1 để minh họa (ví dụ: "GCP pilot chạy 86 jobs / 155 stages", "manifest checksum 14/14 khớp"), nhưng **không** viết chi tiết bảng NDCG (thuộc Chương 4).
- **Không** viết chi tiết thuật toán ALS, công thức NDCG, cách Spark SQL thực thi query trong Chương 1. Lý thuyết thuộc Chương 2.
- **Không** viết chi tiết code Python, notebook cell, sequence diagram chi tiết trong Chương 1. Phương pháp chi tiết thuộc Chương 3.
- Số lượng bảng: Chương 1 khuyến khích có 3–4 bảng (Bảng 1.1 câu hỏi nghiên cứu, Bảng 1.2 giới hạn phạm vi, Bảng 1.3 giai đoạn thực hiện, Bảng 1.4 cấu trúc chương). Học từ bài tham khảo: MIT26203 có 6 bảng trong Chương 1, MIT26101 có 5 bảng.
- Chỉ sửa `MauBaoCao_Latex_Test/chuong1.tex` (nếu có template LaTeX); nếu chưa có thì tạo file Markdown `Chapter_1_Draft.md` trước, sau đó convert sang LaTeX.
- **Xóa** toàn bộ khung `\begin{huongdan}...\end{huongdan}` nếu dùng template LaTeX (nhưng template Big Data có thể không có khung này, vì template Research Methods mới có).

## 5. Quy trình và tiêu chí nghiệm thu

1. **Đọc lại Report_Structure.md**: đảm bảo hiểu rõ Chương 1 Big Data = Tổng quan (1.1 Giới thiệu, 1.2 Nội dung, 1.3 Giới hạn, 1.4 Phương pháp, 1.5 Bố cục), **không** phải Hệ thống hóa lý thuyết (DIKW/đạo đức).
2. **Lập outline chi tiết**: viết bullet points cho từng mục, liệt kê bảng cần tạo (Bảng 1.1 câu hỏi, Bảng 1.2 giới hạn, Bảng 1.3 giai đoạn, Bảng 1.4 cấu trúc).
3. **Viết draft Chương 1**: điền nội dung vào `chuong1.tex` hoặc `Chapter_1_Draft.md`, viết 1.1 Giới thiệu (bối cảnh, động cơ, vấn đề, đóng góp), 1.2 Nội dung (mục tiêu, câu hỏi RQ1–RQ4, Bảng 1.1), 1.3 Giới hạn (Bảng 1.2), 1.4 Phương pháp (pipeline 4 bước, Bảng 1.3), 1.5 Bố cục (Bảng 1.4).
4. **Rà tính nhất quán**: kiểm tra xem ví dụ từ đề tài có nhất quán không (ví dụ: nói ALS rồi lại nói SVD là sai); kiểm tra thuật ngữ dùng đúng (NDCG không phải RMSE, HDFS không phải HBase); kiểm tra số liệu khớp với runs (ví dụ: manifest 14/14 khớp trong `bigdata_gcp_003`, không phải 15/15).
5. **Compile bằng XeLaTeX** (nếu dùng LaTeX): chạy `xelatex main.tex` hai lần; kiểm tra log có error không; mở `main.pdf` kiểm tra Chương 1 render đúng (có bảng, không còn placeholder).
6. **Nghiệm thu**:
   - [x] Chương 1 có đầy đủ 5 mục theo Report_Structure.md (1.1 Giới thiệu, 1.2 Nội dung, 1.3 Giới hạn, 1.4 Phương pháp, 1.5 Bố cục).
   - [x] Mỗi mục có nội dung cụ thể, không còn placeholder "[Học viên điền...]".
   - [x] 1.1 Giới thiệu có bối cảnh (recommendation system, Spark-HDFS), động cơ (khoảng trống architecture-first từ Synthesis_Matrix), vấn đề (cần artifact A7, fault tolerance), đóng góp (4 điểm).
   - [x] 1.2 Nội dung có mục tiêu (tổng quát + 5 cụ thể) và câu hỏi nghiên cứu (RQ1–RQ4 với Bảng 1.1).
   - [x] 1.3 Giới hạn có Bảng 1.2 (nguồn dữ liệu, split, model, metrics, môi trường, fault injection, artifact) và giới hạn diễn giải.
   - [x] 1.4 Phương pháp có 4 bước pipeline (Data Ingestion, Split, Train, Evaluate) và Bảng 1.3 (giai đoạn thực hiện).
   - [x] 1.5 Bố cục có Bảng 1.4 (5 chương) và dấu vết từ RQ đến bảng kết quả.
   - [x] Không có nội dung DIKW, chu trình tri thức, ba phương pháp tư duy, đạo đức học thuật trong Chương 1 (đó là Research Methods, không phải Big Data).
   - [x] Không có lý thuyết chi tiết ALS, Spark SQL, HDFS, NDCG trong Chương 1 (thuộc Chương 2).
   - [x] Không có code Python, notebook cell, sequence diagram chi tiết trong Chương 1 (thuộc Chương 3).
   - [x] Không có bảng NDCG chi tiết, biểu đồ, R analysis trong Chương 1 (thuộc Chương 4).
   - [x] Compile thành công (nếu dùng LaTeX), không có error, PDF render đúng.
   - [x] Tất cả số liệu khớp với runs thực tế (ví dụ: manifest 14/14 khớp trong `bigdata_gcp_003`, 86 jobs / 155 stages trong journal.ndjson).

## 6. Lưu ý đặc biệt

- **Template Big Data khác với Research Methods**: Research Methods có Chương 1 "Hệ thống hóa lý thuyết" (DIKW, tư duy, quy trình, đạo đức, trọng số 20%, 5–10 trang, có khung hướng dẫn `\begin{huongdan}`). Big Data có Chương 1 "Tổng quan" (giới thiệu, nội dung, giới hạn, phương pháp, bố cục, không có trọng số riêng, không có khung hướng dẫn). **Tuân theo cấu trúc Big Data**, không viết DIKW/đạo đức.
- **Học từ bài tham khảo**: MIT26101 (Trạng Si Bàn, 121 trang, học rất giỏi) có Chương 1 dài 6 trang, có 5 bảng (dữ liệu nguồn, câu hỏi nghiên cứu, phạm vi/giới hạn, phương pháp, bố cục). MIT26203 (Nguyễn Ngọc Huy, 49 trang, đầu tư ổn) có Chương 1 dài 5 trang, có 6 bảng (thuật ngữ, vai trò mốc thời gian, câu hỏi, giới hạn, giai đoạn, cấu trúc). **Áp dụng** kỹ thuật dùng bảng để tóm tắt vào Chương 1 Big Data.
- **Không lấy nội dung/số liệu của bài tham khảo**: MIT26101 viết về Olist e-commerce, MIT26203 viết về NYC taxi streaming. Chỉ học cách trình bày, không copy nội dung.
- **Runs dùng để lấy số liệu thực tế**: `bigdata_gcp_001` đến `bigdata_gcp_fault_002` chứa artifact (manifest, journal, fault log, metrics.json). Dùng để viết số liệu định tính trong Chương 1 (ví dụ: "manifest 14/14 khớp", "86 jobs / 155 stages", "HDFS 3 Live Nodes / 0 under-replicated") và số liệu chi tiết trong Chương 4 (Bảng 4.1 NDCG by split/model).
- **Synthesis_Matrix là nguồn quan trọng**: ma trận 5 bài TLTK, khoảng trống architecture-first, bằng chứng GCP pilot. Dùng để viết 1.1 Giới thiệu (động cơ, vấn đề, đóng góp) và 2.2 Các nghiên cứu liên quan.
- **Trích dẫn**: mọi nghiên cứu liên quan phải trích dẫn `\cite{...}` hoặc `[1], [2], ...` theo chuẩn IEEE. Ví dụ: "Goyal 2026 [P10] xây dựng cụm Hadoop-Spark 3 node" hoặc "Kanavos 2018 [C1] thiết kế kiến trúc phân tán". Nếu chưa có file .bib, cần thêm mục tương ứng vào `tailieuthamkhao.bib`.
- **Độ dài**: không có quy định cụ thể trong Report_Structure.md. Bài tham khảo có Chương 1 dài 5–6 trang. Nếu viết đầy đủ 5 mục với 4 bảng, ước tính 6–8 trang. Nếu dưới 5 trang, cần thêm chi tiết (ví dụ thêm cho bối cảnh, giải thích rõ hơn khoảng trống, thêm ví dụ về artifact). Nếu trên 10 trang, cần rút gọn (bỏ ví dụ dư thừa, gộp đoạn văn).
- **Giọng văn**: viết khách quan, học thuật, không dùng ngôi thứ nhất số ít ("tôi nghĩ", "tôi thấy") trừ phần cam kết (nếu có). Dùng "đề tài" thay vì "tôi" khi nói về nghiên cứu ("Đề tài này thiết kế kiến trúc..." thay vì "Tôi thiết kế...").

## 7. Checklist trước khi hoàn tất

- [ ] Đọc lại `Report_Structure.md`, xác nhận Chương 1 Big Data = Tổng quan (1.1–1.5), không phải Hệ thống hóa lý thuyết.
- [ ] Kiểm tra 1.1 Giới thiệu có bối cảnh, động cơ (5 bài TLTK từ Synthesis_Matrix), vấn đề, đóng góp (4 điểm).
- [ ] Kiểm tra 1.2 Nội dung có mục tiêu (tổng quát + 5 cụ thể) và Bảng 1.1 câu hỏi nghiên cứu (RQ1–RQ4).
- [ ] Kiểm tra 1.3 Giới hạn có Bảng 1.2 (7 chiều: nguồn, split, model, metrics, môi trường, fault, artifact) và giới hạn diễn giải.
- [ ] Kiểm tra 1.4 Phương pháp có 4 bước pipeline và Bảng 1.3 giai đoạn thực hiện (4 giai đoạn: smoke, GCP, fault, R).
- [ ] Kiểm tra 1.5 Bố cục có Bảng 1.4 cấu trúc 5 chương và dấu vết từ RQ đến bảng kết quả.
- [ ] Kiểm tra không có DIKW, tư duy, quy trình, đạo đức trong Chương 1.
- [ ] Kiểm tra không có lý thuyết chi tiết ALS/Spark/HDFS/NDCG trong Chương 1.
- [ ] Kiểm tra không có code, notebook, sequence diagram chi tiết trong Chương 1.
- [ ] Kiểm tra không có bảng NDCG chi tiết, biểu đồ, R analysis trong Chương 1.
- [ ] Kiểm tra số liệu khớp với runs (manifest 14/14, 86 jobs, 3 Live Nodes, 25.000.095 rows, 0 reject).
- [ ] Chạy `xelatex main.tex` hai lần (nếu dùng LaTeX), kiểm tra log không có error.
- [ ] Mở `main.pdf` (nếu dùng LaTeX) hoặc `Chapter_1_Draft.md`, kiểm tra Chương 1 render đúng: có 5 mục, có 4 bảng, không còn placeholder.
- [ ] Kiểm tra trích dẫn: mọi `\cite{...}` hoặc `[P10], [C1], ...` đều có trong `tailieuthamkhao.bib` hoặc danh mục tài liệu tham khảo.

## 8. Rủi ro và cách giảm

| Rủi ro | Cách giảm |
|---|---|
| Viết sai thành Chương "Hệ thống hóa lý thuyết" (DIKW/đạo đức) thay vì "Tổng quan" | Đọc kỹ Report_Structure.md, tuân theo cấu trúc 1.1–1.5; không sao chép cấu trúc Research Methods. |
| Viết chi tiết lý thuyết ALS/Spark/HDFS trong Chương 1 | Chỉ nêu tên và vai trò trong pipeline; lý thuyết chi tiết thuộc Chương 2. |
| Viết bảng NDCG chi tiết trong Chương 1 | Chỉ nêu định tính (ví dụ: "NDCG thay đổi qua 3 split"); bảng chi tiết thuộc Chương 4. |
| Không có bảng tóm tắt (Bảng 1.1–1.4) | Học từ bài tham khảo; tạo 4 bảng (câu hỏi, giới hạn, giai đoạn, cấu trúc). |
| Số liệu không khớp với runs thực tế | Đối chiếu với `run_manifest.json`, `journal.ndjson`, `validation_summary.json` trước khi viết. |
| Trích dẫn sai hoặc thiếu | Mọi nghiên cứu liên quan phải `\cite{...}` hoặc `[P10], [C1], ...`; kiểm tra `tailieuthamkhao.bib` đủ 5 mục TLTK. |
| Compile bị lỗi (missing \cite, undefined control sequence) | Đọc log, sửa lỗi từng dòng; chạy `xelatex` hai lần để cập nhật tham chiếu. |
| Độ dài không phù hợp (dưới 5 trang hoặc trên 10 trang) | Nếu ngắn: thêm chi tiết bối cảnh, giải thích rõ hơn khoảng trống, thêm ví dụ artifact. Nếu dài: gộp đoạn, bỏ ví dụ dư thừa. |

## 9. Trạng thái

- [ ] Đọc lại `Report_Structure.md` và Synthesis_Matrix.md.
- [ ] Lập outline chi tiết cho từng mục (1.1 Giới thiệu, 1.2 Nội dung, 1.3 Giới hạn, 1.4 Phương pháp, 1.5 Bố cục).
- [ ] Viết draft 1.1 Giới thiệu (bối cảnh, động cơ từ 5 bài TLTK, vấn đề, đóng góp 4 điểm).
- [ ] Viết draft 1.2 Nội dung (mục tiêu tổng quát + 5 cụ thể, Bảng 1.1 câu hỏi RQ1–RQ4).
- [ ] Viết draft 1.3 Giới hạn (Bảng 1.2 với 7 chiều, giới hạn diễn giải).
- [ ] Viết draft 1.4 Phương pháp (4 bước pipeline, Bảng 1.3 giai đoạn, sequence diagram tổng quan).
- [ ] Viết draft 1.5 Bố cục (Bảng 1.4 cấu trúc 5 chương, dấu vết từ RQ đến bảng).
- [ ] Tạo 4 bảng (Bảng 1.1 câu hỏi, Bảng 1.2 giới hạn, Bảng 1.3 giai đoạn, Bảng 1.4 cấu trúc).
- [ ] Rà tính nhất quán (số liệu, thuật ngữ, trích dẫn).
- [ ] Compile `xelatex main.tex` hai lần (nếu dùng LaTeX), kiểm tra log.
- [ ] Mở `main.pdf` hoặc `Chapter_1_Draft.md`, kiểm tra Chương 1 render đúng (5 mục, 4 bảng, không còn placeholder).
- [ ] Chạy checklist nghiệm thu (mục 7).
- [ ] Hoàn tất; sẵn sàng viết Chương 2 và 3.
