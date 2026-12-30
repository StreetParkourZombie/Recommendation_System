# Báo cáo Big Data — bản nháp triển khai (2026-12-14)

> Trạng thái: đã có khung C1–C5, số canonical, TLTK và truy vết số. **Chưa chèn output A3/A4 thật** vì chưa chạy Colab. Không viết "đã chạy" khi chưa có artifact.

## C1. Tổng quan

### 1.1 Giới thiệu đề tài
Đề tài xây dựng hệ thống gợi ý phim trên tập MovieLens ml-25m theo hướng **kiến trúc dữ liệu lớn**: ingest → lưu trữ phân tán giả lập → xử lý Spark → exporting metrics → phân tích bằng R → serving mô phỏng. Trọng tâm môn Big Data là **kiến trúc và triển khai Spark/R**, không phải chỉ đo điểm gợi ý. Bài survey [1] chỉ ra ba thách thức sparsity, scalability và diversity khi đưa recommendation system lên dữ liệu lớn; đề tài đối chiếu các thách thức đó bằng pipeline thực chạy trên dữ liệu 25 triệu tương tác.

### 1.2 Nội dung / công việc
- Tái dùng dataset, baseline và protocol của project PPNCKH, không viết lại từ đầu.
- Mô phỏng kiến trúc của [2] trên Colab (baseline A2): HDFS/YARN → thư mục local + `master("local[*]")`; Pig/Hive/Mahout → Spark SQL/DataFrame; Flask → cell notebook đọc `metrics.json`. Ngoài ra đã dựng pilot Dataproc thật (`bigdata_gcp_001`, `bigdata_gcp_002`) để chứng minh triển khai.
- So sánh ba chiến lược chia tập: random 80/20, temporal global, leave-one-out có tie-break `movieId`.
- Dùng R sau Spark để kiểm định Wilcoxon cặp, Spearman và vẽ boxplot NDCG theo kiểu [5].
- Bổ sung lớp truy vết/chịu lỗi A7: `validation_summary`, `checkpoint`, `journal`, `replica_manifest`, `fault_injection_log`, `request_log`, `run_manifest`; trên pilot GCP có thêm bằng chứng HDFS RF=3 từ `hdfs dfsadmin -report` và `hdfs fsck`.

### 1.3 Giới hạn / phạm vi
Đã dựng pilot Dataproc 1 master + 3 worker VM với HDFS RF=3, đã inject **DataNode daemon** và **NodeManager** trên full 25M (`bigdata_gcp_fault_001`: A/B OK), nhưng **chưa inject NameNode/master**, không đo scalability hay speedup, không triển khai API production. `replica_manifest.json` và `fault_injection_log.csv` là kiểm tra artifact-level; `node_logic/rack_logic` trong manifest là nhãn logic, không phải topology rack thật. Không có NameNode HA. Số của [2] (3 node, RF=3, RMSE≈0,94, P@10≈0,74) chỉ là số công bố của bài.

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
Spark MLlib ALS (rank 10, maxIter 10, regParam 0.1, seed 42) và MostPopular tính trên train. Spark 3.5.3 và 4.x dùng `userCol="userId", itemCol="movieId"`; bản Colab cũ ghi sai `userIdCol` cho 3.x đã được sửa trong script GCP. Không dùng TF-IDF ở lần nộp bắt buộc; đó là hạng mục Phase B1. Notebook smoke chỉ chạy **ALS + MostPopular** để chứng minh luồng dữ liệu và lớp chịu lỗi chạy được; bảng kết quả §4.1 dùng **5 baseline có sẵn** từ PPNCKH, không cần thêm thuật toán mới.

### 3.3 Sequence Diagram — luồng dữ liệu và luồng lỗi

```mermaid
sequenceDiagram
    participant U as User/Notebook
    participant R as R2/Drive raw
    participant H as HDFS local/R2 artifact
    participant S as Spark Driver/Executors
    participant A as R analysis
    participant M as run_manifest

    U->>R: ratings.csv + movies.csv/tags.csv
    U->>H: copy raw -> curated (schema check)
    H-->>U: validation_summary.json
    U->>S: split random/temporal/LOO (timestamp desc, movieId asc)
    S->>S: ALS + MostPopular top-10
    S-->>H: metrics.csv / metrics.json
    U->>A: read metrics.csv
    A-->>H: wilcoxon_summary.csv + ndcg_by_split.png
    U->>M: artifact hash + run id
    Note over H,S: fault: corrupt/kill 1 replica/executor -> retry/fallback -> fault_injection_log.csv
```

GCP pilot dùng cùng sequence này, đổi `HDFS local` thành `HDFS 3 worker DataNode, RF=3`; bằng chứng `runs/bigdata_gcp_002/hdfs_report.txt` (3 DataNode, 0 under-replicated, `Live_repl=3`). Xem `docs/Project/Plans/Big_Data/Cluster_Implementation.md` và `Run_Guide.md`.

### 3.4 Đánh giá và kiến trúc chịu lỗi
NDCG@10 được định nghĩa rõ trong `Metrics.md`, relevance threshold `rating ≥ 4,0`, popularity tính trên train, top-10 có tie-break `movieId` để ổn định. LOO dùng `timestamp desc, movieId asc`; tie-break là tất định nhưng **không phải thứ tự thời gian thật** (1.799.454 nhóm cùng giây). A7 bổ sung validation_summary, replica_manifest, fault_injection_log, checkpoint/journal, request_log và run_manifest trong `project_recsys/runs/<run_id>/`; replica/request chỉ là mô phỏng file/hàm, không phải HDFS/API thật. R đọc `metrics.csv` và xuất `wilcoxon_summary.csv` + PNG — **đã chạy thật** ở `bigdata_colab_sim_002` và `bigdata_gcp_001/002` (GCP dùng R 4.2.2 base graphics).

Smoke run trên Colab (ml-latest-small 100.836 dòng) đã tạo artifact thật trong `project_recsys/runs/bigdata_colab_sim_002/`: `metrics.csv` 2.058 dòng (3 split × 2 model), `validation_summary.json` (0 dòng loại), `fault_injection_log.csv` (primary corrupt → đọc replica, OK), `request_log.csv` (OK / OK+fallback / NOT_FOUND), `checkpoint.json`, `journal.ndjson`, `run_manifest.json` (17 artifact), và `R/wilcoxon_summary.csv` + `R/ndcg_by_split.png`. **Đây là bằng chứng kiến trúc chạy được, không phải số canonical 25M**; bảng kết quả §4.1 vẫn dùng số C/D/E-fix. Pilot GCP `bigdata_gcp_002` chứng minh triển khai Dataproc/HDFS RF=3/R/export artifact nhưng ALS ndcg anomaly gần 0; không dùng số pilot để kết luận chất lượng mô hình.


## C4. Thực nghiệm

> **Quy ước nguồn số:** báo cáo Big Data **không chạy lại ml-25m trên Colab**. Số §4.1 là số canonical đã đo ở PPNCKH (run `20261126_134605_09_compare_and_reversal_6b0b99be`), tái dùng có truy vết. Colab chỉ chạy smoke 100.836 dòng để chứng minh kiến trúc + A3/A4/A7. Không trộn hai nguồn số. Plan `Implementation.md` L15/L24 và `Synthesis_Matrix.md` §5 đã chốt nguyên tắc này.

### 4.1 Kết quả (số canonical)
- Dataset: 25.000.095 tương tác; 162.541 user; 59.047 phim; 1995-01-09 → 2019-11-21.
- Rò rỉ user-relative: random 98,9158%; temporal 0%; LOO 0%. Rò rỉ toàn cục LOO 99,9988%.
- Hệ quả đổi split: unseen item temporal 8,7595%; cold-start user 4.235.246 dòng; eval user ALS 158.626 / 6.214 / 95.977.
- **5 baseline đã có từ PPNCKH** (không tìm thêm thuật toán):

| Model | `random80_20` | `temporal_global` | `leave_one_out` |
|---|---:|---:|---:|
| Random | 0,0003 | 0,0009 | 0,0001 |
| MostPopular | 0,0852 | 0,0455 | 0,0183 |
| ALS (implicit) | 0,2581 | 0,1332 | 0,0469 |
| ItemKNN (cosine, `min_co=2`) | 0,2679 | 0,1409 | 0,0461 |
| SASRec+CE (sửa target) | 0,1570 | 0,1596 | 0,0904 |

- SASRec dùng **subset user** (`val_fraction_users = 0,1`) và GPU RTX 4050; 4 baseline kia CPU Spark `local[4]`. Không so chi phí chéo phần cứng. Nguồn `Metrics.md` §4.7/§4.10b, run `20261126_134605_09_compare_and_reversal_6b0b99be` và `20261126_122314_13_sasrec_ce_9ff61016`. Không so trực tiếp hai quần thể user khác nhau.
- Độ đo trình bày: NDCG@10, MRR@10, Hit/Recall@10, novelty/diversity@10, `catalog_coverage`, `bias_ratio`, `fit/total_seconds`. So ≥3 model dùng Friedman + Nemenyi; so cặp dùng Wilcoxon (`wilcoxon_summary.csv` thật từ run smoke).
- Bias/coverage: bias_ratio Pop 101–165×, ALS 11–12×; Gini 0,97–0,9998; longtail_coverage = 0 ở cả 3 split. Không viết "ALS đã xử lý popularity bias".

### 4.2 Chi phí / thời gian
ALS fit 35–39 s/split trên CPU; SASRec+CE >1000 s/split trên GPU. Hai nhóm thiết bị phải đứng riêng; không kết luận "GPU đắt hơn CPU bao nhiêu lần" từ bảng trộn.

### 4.3 Mô phỏng kiến trúc và chịu lỗi
Notebook 22 cell chạy trên Colab, mount Drive, ghi artifact vào `project_recsys/runs/<run_id>/`; script GCP `bigdata_gcp_pipeline.py` chạy cùng logic trên Dataproc. Các tình huống mô phỏng đã chạy: primary corrupt → đọc replica qua manifest; task/stuck → retry cùng input, seed cố định, artifact cũ không bị ghi đè; dòng malformed/null → quarantine. Request-path gồm OK, primary broken/fallback, missing/NOT_FOUND — tất cả ghi `request_log.csv`. Chưa có số latency P99, API production, hay fault injection kill DataNode/NameNode thật. Chưa đánh giá khôi phục sau chết master/NameNode; không có NameNode HA.

### 4.4 So sánh với bài báo
Đối chiếu xu hướng với [4] và kiến trúc với [2]; đối chiếu định nghĩa split với [3]; đối chiếu vai trò R với [5]. Số của bài luôn gắn tên bài, không trộn vào bảng project.

## C5. Kết luận

### 5.1 Kết luận
Pipeline Big Data cho gợi ý phim chạy được trên Colab với Spark ALS/MostPopular, 3 split và xuất metrics; kiến trúc [2] được mô phỏng đúng lớp trên Colab và có pilot Dataproc 3 worker/HDFS RF=3 để chứng minh triển khai; chưa có fault injection node/master thật hay speedup đo được. Đo được hiện tượng đổi split làm NDCG ALS giảm 0,2581 → 0,0469 và tập user đánh giá co từ 158.626 xuống 95.977 — minh chứng cho cảnh báo của [3]. R đảm nhiệm kiểm định thống kê như [5].

### 5.2 Hướng mở rộng
Phase B: TF-IDF fallback từ `genres`/`tags`, re-rank MMR/ε-greedy, đo chi phí cùng thiết bị. Phase C (môn Hệ thống gợi ý): RePlay đối soát metric, Kamae Spark→Keras, Flask REST thật và convergent validity offline↔online. Không hứa cụm thật hay API thật trong báo cáo Big Data này.

## TLTK và phụ lục

- TLTK IEEE 5 bài + Harper & Konstan: `TLTK_Big_Data.tex`.
- Truy vết số + cảnh báo artifact simulation: `Provenance_and_Checks.md`.
- Output A3/A4 sẽ dán vào phụ lục sau khi chạy Colab: `metrics.csv/json`, `wilcoxon_summary.csv`, `ndcg_by_split.png`, `fault_injection_log.csv`, `replica_manifest.json`, `request_log.csv`, `run_manifest.json`.
![Bằng chứng fault tolerance full 25M](../../runs/bigdata_gcp_fault_001/figures/fault_tolerance_timeline.png)

> Hình trên được vẽ từ artifact thật trong `runs/bigdata_gcp_fault_001/`, không phải ảnh chụp UI. Bảng SHA256: [fault_tolerance_evidence.md](../../runs/bigdata_gcp_fault_001/fault_tolerance_evidence.md).

## Bằng chứng UI thật từ LIVE notebook 01 (`bigdata_gcp_003`, 2026-12-25)

Chạy full `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` LIVE (`DRY_RUN=False`, `CONFIRM_CLUSTER=True`, `BIGDATA_LIVE_STREAM=1`): **8/8 cell OK**, cluster `asia-southeast1-c`, Spark `application_1798194564146_0001` (`17:34:03 → 18:02:33`), 86 completed jobs / 155 completed stages, validation 25.000.095 dòng / 0 reject, manifest **14/14 khớp**. **9 ảnh UI thật** tại `runs/bigdata_gcp_003/screenshots/` (NameNode 3 Live Nodes / 0 under-rep, Spark History, YARN RM, GCP cluster detail, JupyterLab, Billing) + `screenshots/_redaction_check.md`. Không đổi canonical; ALS pilot anomaly không đưa vào §4.1.
