# Tên đề tài Big Data — phương án (2026-12-20)

## 1. Quy tắc đang dùng

Không có mẫu từ cô Big Data. Anh đã chốt dùng quy tắc 3 thành phần của môn PPNCKH (`raw_03_Phuong Phap Luan Thiet Ke NC.txt`, slide 91–149):

- **Mục tiêu (Goal) + dựa trên/bằng + Giải pháp (Method) + trong/trên + Bối cảnh (Domain)**.
- Tiếng Anh: `Objective using Method for Domain`.
- 15–22 từ, cụm danh từ, **không dấu chấm cuối**, không `Python 3.11`/`PyTorch`, tránh từ cảm tính.
- Tránh: `Nghiên cứu về...`, `Tìm hiểu...`, `Xây dựng hệ thống...` (rule chỉ rõ đồ án đại học mới dùng "xây dựng hệ thống"; đề tài này là nghiên cứu/đánh đổi kiến trúc).

Tham chiếu thực tế — tên PPNCKH (slide 1 của `PPNCKH_DeCuong_15slides_Self-Adjustion.pptx`):
> **Phân tích rò rỉ, thiên lệch phổ biến trong hệ thống gợi ý bằng kiểm toán chiến lược chia tập trên Spark**

Cấu trúc đó: `Phân tích ...` (goal) + `trong hệ thống gợi ý` (domain) + `bằng kiểm toán ...` (method) + `trên Spark` (platform).

## 1b. "Tái lập" trong tiêu đề A nghĩa là gì?

Không phải "chạy lại để được đúng số NDCG của PPNCKH", cũng không phải "tự biến Colab thành cụm HDFS thật".

Theo `raw_01_Tổng quan PPNCKH.txt` slide 24: **tính tái lập = người khác chạy lại mã nguồn, dữ liệu và thu được kết quả tương tự**. Áp vào đề tài này, "tái lập" là khả năng dựng lại được **cuộc chạy kiến trúc**:

- Cùng dataset: `00_source_manifest.json` trên R2 (`raw`) ghi bytes + sha256 của 7 file ml-25m.
- Cùng protocol: 3 split `random/temporal/LOO`, seed 42, tie-break `timestamp desc, movieId asc`, ALS rank 10/maxIter 10/reg 0.1.
- Cùng mã: notebook 22 cell + `analysis.R` standalone (đã so khớp byte-for-byte).
- Cùng artifact: `run_manifest.json`, `journal.ndjson`, `validation_summary.json`, `replica_manifest.json`, `fault_injection_log.csv`, `request_log.csv`, output R.
- Cùng môi trường: image Spark/Dataproc + `pyspark>=3.5,<5` ghi trong plan.

Nói gọn trong báo cáo: *"Đánh giá tính tái lập ở mức triển khai — artifact, cấu hình và protocol được đóng gói để người khác dựng lại được pipeline; không khẳng định đã có người ngoài chạy lại độc lập."*

Nếu anh thấy "tái lập" vẫn trừu tượng, thay bằng **"truy vết"** (traceability) — nhưng em vẫn khuyên giữ "tái lập" vì đúng 1 trong 9 đặc điểm NCKH của thầy Thái.

## 2. Phương án đề xuất

### A — Khuyên dùng (architecture-first, an toàn nếu pilot GCP chưa chạy)

**Tiếng Việt**
> **Đánh giá tính tái lập và khả năng chịu lỗi của kiến trúc hệ gợi ý bằng mô phỏng phân tán trên Spark-HDFS**

**Tiếng Anh**
> **Reproducibility and Fault-Tolerance Evaluation of Recommendation System Architecture using Distributed Simulation on Spark-HDFS for MovieLens 25M**

Khớp 3 thành phần:
- Goal: `Đánh giá tính tái lập và khả năng chịu lỗi`.
- Domain: `kiến trúc hệ gợi ý` / `MovieLens 25M`.
- Method: `bằng mô phỏng phân tán trên Spark-HDFS`.

Lý do chọn: đúng trục kiến trúc, không hứa hẹn cluster thật khi chưa chạy, vẫn ôm được Colab smoke `002` + pilot GCP nếu có sau này.

### B — Dùng khi pilot GCP chạy thật và có artifact

**Tiếng Việt**
> **Kiểm chứng kiến trúc gợi ý phân tán dựa trên Spark-HDFS bằng pilot cụm ba DataNode trên dữ liệu MovieLens 25 triệu tương tác**

**Tiếng Anh**
> **Validation of Distributed Spark-HDFS Recommendation Architecture using a Three-DataNode Cloud Pilot for 25-Million-Interaction MovieLens**

Rủi ro: nếu không có `hdfs dfsadmin -report` + fault log thật thì tiêu đề bị "vượt bằng chứng". Chỉ chọn sau khi pilot xong.

### C — Trung tính nhất, ít "research" nhất

**Tiếng Việt**
> **Phân tích kiến trúc dữ liệu lớn cho hệ gợi ý dựa trên Hadoop-Spark và mô phỏng triển khai trên MovieLens**

**Tiếng Anh**
> **Big Data Architecture Analysis for Recommendation Systems using Hadoop-Spark and Simulated Deployment on MovieLens**

Lý do không khuyên: chỉ "phân tích" dễ bị coi là thiếu đóng góp/đánh đổi kiến trúc.

## 2b. Cập nhật 2026-12-20 — bỏ "tái lập", đẩy "tính mới"

Anh lo cô thắc mắc chữ **tái lập**. Em đồng ý: bỏ được, nhưng thay bằng một **đóng góp kiến trúc** rõ ràng, không chỉ đổi từ. Dùng động từ Bloom bậc cao `Đề xuất`/`Thiết kế` (raw_03 slide 218) và giữ 3 thành phần.

### A2 — Khuyên dùng thay A

**Tiếng Việt**
> **Thiết kế kiến trúc chịu lỗi có truy vết cho hệ gợi ý bằng mô phỏng Spark-HDFS trên MovieLens**

**Tiếng Anh**
> **Traceable Fault-Tolerant Architecture Design for Recommendation Systems using Spark-HDFS Simulation on MovieLens 25M**

- Goal: `Thiết kế kiến trúc chịu lỗi có truy vết` → tính mới nằm ở **thiết kế**, không phải ở đo lường lại model.
- Method: `bằng mô phỏng Spark-HDFS`.
- Domain: `hệ gợi ý / MovieLens 25M`.
- 18 từ tiếng Việt, không dấu chấm, không tên phiên bản. "Truy vết" thay "tái lập" nên cô khó bắt bẻ hơn, nhưng artifact vẫn là bằng chứng.

### A3 — Dùng nếu pilot GCP có artifact thật

> **Đề xuất kiến trúc chịu lỗi cho hệ gợi ý dựa trên cụm Spark-HDFS ba DataNode trên MovieLens**
>
> **Fault-Tolerant Recommendation Architecture using a Three-DataNode Spark-HDFS Cluster on MovieLens**

Chỉ dùng sau khi có `hdfs dfsadmin -report` + fault log. Nếu chưa có, quay về A2.

### Câu nói tính mới (dán Chương 1.2/2.3)

> *"P10 dựng cụm thật nhưng stack Pig–Hive–Mahout nặng và code chỉ available on request; C1/C2 mới dừng ở monitoring/thiết kế phân tán. Đề tài đề xuất bản rút gọn Spark SQL thay Pig/Hive/Mahout, bổ sung lớp artifact truy vết (manifest–journal–fault log) và kiểm chứng được trên mô phỏng/pilot cụm — đóng góp ở kiến trúc và triển khai, không phải ở độ chính xác model."*

## 3. Cách dùng

- Chọn **A2** làm tên chính (A cũ đã bị thay do bỏ chữ 'tái lập'). A3 chỉ khi có artifact cụm thật. Giữ B/C trong phần "hướng mở rộng" hoặc làm tên dự phòng.
- Khi đã có pilot GCP thật, có thể nâng A lên B bằng cách đổi cụm "mô phỏng phân tán" → "pilot cụm ba DataNode" **kèm artifact**; không đổi trước khi có bằng chứng.
- Cập nhật `Report_Draft_Big_Data.md`, `00_Start_Here.md`, `Cluster_Implementation.md` sau khi anh chốt. Hiện em **chưa tự đổi tên đề tài** vào file báo cáo.
