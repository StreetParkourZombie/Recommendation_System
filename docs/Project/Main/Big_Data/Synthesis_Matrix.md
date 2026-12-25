# 🧪 SYNTHESIS MATRIX — BIG DATA ARCHITECTURE

> **Trạng thái đã đối chiếu (2026-12-21):** Ma trận định vị 5 bài TLTK; đã propagate manifest/README/TLTK/Exploration. Không phải tuyên bố ưu tiên phát minh.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be`; smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

> Số project canonical lấy từ `docs/Project/Main/Research_Methods/Metrics.md`. Số bài là số công bố, khác dataset/protocol, chỉ dùng để định vị. Web search không thay Scopus/WoS.

## 1. Ma trận bài báo ↔ project

| Mã | Vai trò | Kiến trúc / phương pháp | Bằng chứng công bố | Project hiện có | Không được nhận |
|---|---|---|---|---|---|
| **[1] Xia 2024**, IEEE Access, `10.1109/ACCESS.2024.3517492` | nền tảng survey | MapReduce, Hadoop, Spark-on-HDFS/YARN, sparsity/scalability/diversity | không có số mới; liệt kê 4V | 3 split × 5 baseline, leakage/bias/cost | không nói project đo scalability cụm thật chỉ vì survey nhắc scalability |
| **[2] Goyal 2026**, Discover Computing, `10.1007/s10791-026-10544-9` | xương sống P10 | Flask → Pig/Hive → Spark MLlib ALS + TF-IDF + Mahout; 3 node, RF=3 | RMSE/P@10; sub-linear speedup; fault tolerance; code on request | Spark SQL + ALS, HDFS RF=3 trên 3 worker VM; trace A7 | không nhận TF-IDF review trên MovieLens, không copy RMSE/P@10 vào bảng NDCG |
| **[3] Kanavos 2018**, BDCC, `10.3390/bdcc2020011` | thiết kế phân tán | §5 distributed architecture, MapReduce + Spark, TF-IDF/cosine | OA, 19 trang, PDF verified | sequence diagram 3.3, port sang GCP | không có MovieLens/public code; không gọi là cải tiến thuật toán |
| **[4] Chafiki 2024**, MMC, `10.23939/mmc2024.03.785` | đối chiếu Hadoop/Spark | 3 máy master/slave; ALS-WR, RUME, hybrid | RMSE/Precision/Recall/time; RAM pressure ML-10M | MovieLens 25M canonical NDCG | không copy số P11 vào bảng project |
| **[5] Dahdouh 2019**, J. Big Data, `10.1186/s40537-019-0169-4` | R + monitoring | Spark/Hadoop, Spark UI/YARN/Ganglia, Spark vs Weka vs R | OA CC BY; FP-growth 3.000 transactions | Spark tính toán → R Wilcoxon/Spearman/PNG | e-learning/FP-growth, không MovieLens; không nhận tốc độ 5--25 worker |

Citation riêng: Harper & Konstan cho MovieLens; R Core Team/ggplot2 cho R layer. Không đánh số hai mục này vào 5 `\bibitem` TLTK.

## 2. Khoảng trống architecture-first

1. P10 có cụm thật nhưng stack Pig/Hive/Mahout nặng, code on request, chưa port MovieLens, chưa có gói artifact truy vết.
2. Project đề xuất bản rút gọn: Spark SQL + ALS/MostPopular + HDFS RF=3 + lớp A7 (`journal`, `checkpoint`, `replica_manifest`, `fault log`, `request log`, `run_manifest`) + sequence diagram.
3. Pilot mô phỏng Colab chứng minh chạy được; GCP pilot chứng minh triển khai thật nhưng **không thay số canonical**.

## 3. Trạng thái bằng chứng

| Hạng mục | Trạng thái |
|---|---|
| C1/C2 PDF + hash | verified |
| Manifest/README/TLTK/Exploration 00--07 | đã propagate bộ 5 bài |
| Notebook smoke 22 cell | RUN_ID 002, chạy thật |
| GCP pilot + fault test | `bigdata_gcp_001/002` DONE; `bigdata_gcp_fault_001` full 25M A/B OK, C not run no HA; cluster deleted |
| ALS pilot | anomaly gần 0; chưa đưa vào bảng so sánh |

> Không viết `CORE 2024 A` / `CORE 2025 A`. CORE/ICORE xếp theo chuỗi hội nghị.
