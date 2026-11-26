# KẾ HOẠCH TRIỂN KHAI ĐỒ ÁN BIG DATA (BDA363) — DỰA TRÊN ĐỒ ÁN PPNCKH

> File tạm (`Normal/Others/TEMP.md`) — ghi đè được. Nguồn sự thật về số liệu vẫn là
> `docs/Project/Plans/Research/**` và `runs/<run_id>/outputs/*.json`.
> Ngày lập: 2026-11-26. Trạng thái máy: đã kiểm tra trực tiếp (mục §0).

---

## 0. TRẠNG THÁI THẬT HÔM NAY (đã verify bằng lệnh)

### 0.1 Đã có, dùng lại được ngay

| Hạng mục | Bằng chứng | Trạng thái |
|---|---|---|
| Dataset ml-25m | 25.000.095 ratings · 162.541 users · 59.047 item có rating · 678.260.987 B | OK |
| Parquet cache | `D:\recsys_data\parquet\ratings\part-00000.parquet` | OK |
| 3 split Parquet | `D:\recsys_data\splits\{random80_20, temporal_global, leave_one_out}\{train,test}` | OK |
| 14 notebook `00`–`13` | `notebooks/jupyter/*.executed.ipynb`, 10/10 gate PASS, 15/15 metric fixture PASS | OK |
| 5 model baseline FULL | `runs/20261120_012944_09_compare_and_reversal_21d0811a/outputs/comparison.json` | OK |
| Thống kê cặp | `runs/20261118_151202_12_paired_stats_9b864f59/outputs/` | OK |
| GPU cost benchmark | `reports/gpu_cost_benchmark.{json,csv}`, `benchmark_id=gpu_cost_20261125_224924`, 15/15 COMPLETED | OK |
| Hình cho báo cáo | `D:\recsys_data\reports\figures\fig1..fig7.png` + `docs/Project/Main/report/Big_Data/figures\fig1..fig9` | OK |
| winutils/hadoop.dll | `D:\recsys_data\tools\hadoop\bin\{winutils.exe 112640, hadoop.dll 85504}` | OK |
| Stack Big Data từng chạy | `results/g3_crosscheck.json` (323.737/323.737 = 100,0000%), MongoDB `recsys` 6 doc/42 field + `item_profile` 62.423 doc, R → 7 PNG + 2 CSV, Streamlit HTTP 200 | OK (2026-11-04) |

### 0.2 Đang hỏng / thiếu (chặn demo end-to-end)

| # | Vấn đề | Bằng chứng | Mức |
|---|---|---|---|
| B1 | Docker Desktop không chạy → không có cụm 5 container (namenode, datanode, resourcemanager, nodemanager, historyserver) | `docker ps` → `open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified`, exit 1 | CHẶN HDFS + MapReduce |
| B2 | MongoDB không chạy | service `Stopped`, không có `mongod`, `Test-NetConnection 127.0.0.1:27017` → False | CHẶN Mongo + Streamlit + R(mongolite) |
| B3 | `D:\R-library` không tồn tại → thiếu `jsonlite, dplyr, ggplot2, mongolite, corrplot` | `Test-Path D:\R-library` → False; R 4.6.2 chỉ có base lib | CHẶN tầng R |
| B4 | Không có `docker-compose.yml` trong repo | `Get-ChildItem -Recurse -Filter docker-compose.yml` → rỗng | Không tái lập được cụm |
| B5 | Hardcoded absolute path rải khắp script (`D:\recsys_data\...`, `C:\Users\PC\.openclaw\workspace\_poc6_out.txt`) | `grep` scripts | Không portable, dễ vỡ |
| B6 | `05_store_mongodb.py` / `06_analysis_r.R` / `07_dashboard.py` chỉ đọc `poc6_*.json` + 2 model (Popularity, ALS) | đọc source | Dashboard/R hiện số CŨ, không khớp 5 model canonical |
| B7 | `configs/experiment_protocol_v1.json` lệch thực tế: `sota: []`, `phase_1_scope: [most_popular, als]`, `project_seeds` 10 seed | đọc file | Sai thiết kế khai báo |
| B8 | Chưa có chương 4 (Kết quả & Thực nghiệm) trong LaTeX; `chuong1–3.tex` ~35 placeholder; chưa có DSRM ở chuong3 | `docs/Project/Main/report/Research_Methods/MauBaoCao_Latex_Main/` | CHẶN A2 (60%) |
| B9 | `fig8_prisma_flow.svg` chỉ có SVG, chưa render PNG | `docs/Project/Main/report/Big_Data/figures/` | Nhỏ |
| B10 | `scripts/14_perf_benchmark.py` từng fail do thiếu winutils (nay winutils đã có) | README dòng status 11 | Chưa verify lại |

---

## 1. PPNCKH vs BIG DATA — khác biệt cần thiết kế lại

| | PPNCKH (IT252STRM) | Big Data (BDA363) |
|---|---|---|
| Sản phẩm | Đề cương NC + slide bảo vệ | **Prototype chạy được** + báo cáo đồ án cuối kỳ |
| Trọng số | — | **A1 40%** (chuyên cần + phát biểu + thuyết trình, rubric R3, CLO1–4) · **A2 60%** = *Đồ án môn học cuối kỳ — Báo cáo đồ án cuối kỳ* (CLO1–4) |
| Cấu trúc hướng dẫn | 5 chương + slide | **5 buổi "Bài 1–5"**: (1) bài toán · (2) thiết kế giải pháp + khảo sát công nghệ · (3) prototype + chuẩn bị dữ liệu · (4) hiện thực giải pháp · (5) **thực nghiệm + viết báo cáo + vẽ hình** |
| Công nghệ bắt buộc | không bắt buộc | Chương 7: "xây dựng ứng dụng dữ liệu lớn trên **MR và Spark**" → phải có HDFS/MapReduce + Spark trong bài |
| Giáo trình | — | Tom White, *Hadoop: The Definitive Guide*, 4th ed., O'Reilly 2015; Miner & Shook, *MapReduce Design Patterns*, 2012 |

**Chiến lược:** không làm lại nghiên cứu. Kết quả PPNCKH (5 model × 3 split, thống kê, leakage audit) trở thành **nội dung Chương 4 — Kết quả thực nghiệm** của A2. Phần mới của Big Data là **tầng tích hợp**: HDFS → MapReduce → Spark → MongoDB → R → Streamlit, khoác lên pipeline đã có, **không đổi protocol đánh giá**.

---

## 2. KIẾN TRÚC ĐÍCH (4 tầng, dùng lại từ `01_De_tai_va_Ke_hoach.md` §6)

```
LAYER 1  HDFS + Spark       parquet -> hdfs:///recsys/ratings  -> spark.read.parquet
LAYER 2a MapReduce (Java)   /recsys/ratings_csv -> PopularityByYear -> /recsys/out/popularity_by_year
LAYER 2b Spark (canonical)  5 model x 3 split -> runs/<id>/outputs/*.json   [ĐÃ XONG, không đụng]
LAYER 3  MongoDB            audit_metrics (split, model) + item_profile
LAYER 4a R                  mongolite + jsonlite + ggplot2 -> 7 PNG + 2 CSV
LAYER 4b Streamlit          đọc MongoDB -> dashboard -> screenshot
```

Sửa lại một chỗ lệch tài liệu: `01_De_tai_va_Ke_hoach.md` §6 ghi MapReduce "bằng Python (`mrjob`/`hadoop-streaming`)" — **thực tế đã hiện thực bằng Java** (`scripts/02_PopularityByYear.java`, `scripts/03_run_mapreduce.sh`, `JOB_STATUS=SUCCESS`, 323.737 key). Kế hoạch này lấy **Java là chuẩn**; câu chữ cũ coi là stale, chỉ sửa khi rảnh.

**Luật bất biến:** tầng Big Data chỉ ĐỌC `runs/<id>/outputs/*.json` và chỉ GHI vào `results/`, `reports/`, MongoDB, `docs/.../report/Big_Data/`. Không sửa `runs/*`, không đổi seed, không đổi split, không đổi cutoff K=10.

---

## 3. THIẾT KẾ "CHẠY CHO TIỆN" — 4 việc cốt lõi

Đây là phần trả lời trực tiếp "chưa biết thiết kế ra sao để chạy cho tiện".

### 3.1 `configs/paths.py` — một chỗ duy nhất khai báo đường dẫn

Thay vì sửa 12 file mỗi lần đổi máy:

```python
# configs/paths.py
import os
from pathlib import Path

ROOT      = Path(__file__).resolve().parents[1]
DATA_ROOT = Path(os.environ.get("RECSYS_DATA", r"D:\recsys_data"))
RAW       = DATA_ROOT / "raw" / "ml-25m"
PARQUET   = DATA_ROOT / "parquet" / "ratings"
SPLITS    = DATA_ROOT / "splits"
POC       = DATA_ROOT / "poc"
REPORTS   = DATA_ROOT / "reports"
FIGURES   = REPORTS / "figures"
RUNS      = ROOT / "runs"
RESULTS   = ROOT / "results"
R_LIB     = Path(os.environ.get("RECSYS_R_LIB", r"D:\R-library"))
```

R dùng cùng biến môi trường: `Sys.getenv("RECSYS_DATA", "D:/recsys_data")`.
Việc này gỡ B5, và cho phép chạy trên máy khác chỉ bằng `$env:RECSYS_DATA="E:\data"`.

### 3.2 `docker-compose.yml` ở root — tái lập cụm 5 container (gỡ B4)

```yaml
services:
  namenode:
    image: bde2020/hadoop-namenode:2.0.0-hadoop3.2.1-java8
    container_name: namenode
    ports: ["9870:9870", "9000:9000"]
    environment: [CLUSTER_NAME=recsys, CORE_CONF_fs_defaultFS=hdfs://namenode:9000]
    volumes: ["hdfs_namenode:/hadoop/dfs/name", "./docker/hadoop.env:/hadoop.env"]
  datanode:
    image: bde2020/hadoop-datanode:2.0.0-hadoop3.2.1-java8
    container_name: datanode
    environment: [SERVICE_PRECONDITION=namenode:9870]
    volumes: ["hdfs_datanode:/hadoop/dfs/data"]
  resourcemanager:
    image: bde2020/hadoop-resourcemanager:2.0.0-hadoop3.2.1-java8
    container_name: resourcemanager
    ports: ["8088:8088"]
  nodemanager:
    image: bde2020/hadoop-nodemanager:2.0.0-hadoop3.2.1-java8
    container_name: nodemanager
  historyserver:
    image: bde2020/hadoop-historyserver:2.0.0-hadoop3.2.1-java8
    container_name: historyserver
    ports: ["8188:8188"]
volumes: {hdfs_namenode: {}, hdfs_datanode: {}}
```

Kèm `docker/hadoop.env` (CORE_CONF/HDFS_CONF/YARN_CONF/MAPRED_CONF tối thiểu, `CORE_CONF_fs_defaultFS=hdfs://namenode:9000`, `YARN_CONF_yarn_resourcemanager_hostname=resourcemanager`).
Ghi rõ trong README: đây là **cụm giả lập single-node cho môn học**, không phải cluster production.

### 3.3 `scripts/00_preflight.py` — bảng xanh/đỏ trước khi chạy

Kiểm tra và in bảng, KHÔNG ném traceback:

| Kiểm tra | Cách | Nếu đỏ |
|---|---|---|
| Python + venv | `sys.version`, `pyspark.__version__` | in hướng dẫn activate |
| Parquet + 3 split | `Path.exists()` | SKIP stage |
| winutils + hadoop.dll | `Path.exists()` | in link tải trong `MetErrors/io.md` |
| Docker engine | `subprocess docker ps` returncode | **BLOCKED** cho stage hdfs/mapreduce |
| Cụm HDFS | `docker exec namenode hdfs dfsadmin -report` | BLOCKED |
| MongoDB 27017 | `MongoClient(...).server_info()` | BLOCKED cho stage mongo/r/dashboard |
| R + `D:\R-library` | `Rscript -e 'library(jsonlite)'` | BLOCKED cho stage r |
| `runs/*/outputs/comparison.json` | `exists` | BLOCKED cho stage mongo (v2) |

Đầu ra: bảng `[OK] / [WARN] / [BLOCKED]` + exit code 0 (chỉ cảnh báo) để orchestrator đọc.

### 3.4 `scripts/run_bigdata_pipeline.py` — một lệnh, chọn stage

```
python scripts/run_bigdata_pipeline.py --stage prepare     # 00_download_and_prepare (idempotent)
python scripts/run_bigdata_pipeline.py --stage hdfs        # 01_ingest_hdfs
python scripts/run_bigdata_pipeline.py --stage mapreduce   # 03_run_mapreduce (Java)
python scripts/run_bigdata_pipeline.py --stage crosscheck  # 08_crosscheck_g3 -> results/g3_crosscheck.json
python scripts/run_bigdata_pipeline.py --stage audit       # 04_audit_spark (nếu cần)
python scripts/run_bigdata_pipeline.py --stage mongo       # 21_store_mongodb_v2 (5 model)
python scripts/run_bigdata_pipeline.py --stage r           # 06_analysis_r
python scripts/run_bigdata_pipeline.py --stage dashboard   # 07_dashboard + 15_screenshot
python scripts/run_bigdata_pipeline.py --stage benchmark   # 14_perf_benchmark
python scripts/run_bigdata_pipeline.py --stage all         # tuần tự, dừng ở stage BLOCKED
```

Hành vi: gọi `00_preflight` trước, mỗi stage in `SKIP (lý do)` thay vì crash, ghi `logs/pipeline_<ts>.log`, cuối in bảng "stage | trạng thái | artifact sinh ra".

---

## 4. NÂNG TẦNG DỮ LIỆU LÊN 5 MODEL THẬT (gỡ B6)

Vấn đề: MongoDB/dashboard/R đang hiện **2 model từ `poc6_*.json`**, không phải 5 model canonical. Báo cáo A2 phải khớp số canonical.

### 4.1 `scripts/21_store_mongodb_v2.py`
- Nguồn: `runs/<run_id>/outputs/comparison.json` + `*_summary.json` (5 model) — chọn run mới nhất có đủ 5 model, ghi `run_id` vào từng doc.
- Giữ nguyên `item_profile` (62.423 doc) như `05_store_mongodb.py`.
- Schema doc: giữ nguyên tên field cũ (`split, model, ndcg10, hit_rate10, catalog_coverage, longtail_coverage, gini_exposure, popularity_bias_ratio, temporal_violation_*_pct, ...`) + thêm `novelty10, diversity10, seconds, eval_users, run_id, protocol_id`.
- **Chỉ số unique phải dựng lại**: `(split, model)` sẽ nổ nếu đang có doc cũ trùng → `db.audit_metrics.drop_indexes()` rồi `create_index([("split",1),("model",1)], unique=True)`, và `--reset` để drop sạch dữ liệu `poc6` cũ.
- Ghi kèm `meta` collection: `{run_id, protocol_id: "project_protocol_v1", seed: 42, models: [...], built_at}` để dashboard hiện "nguồn số".

### 4.2 `07_dashboard.py` và `06_analysis_r.R`
- Đổi `MODEL_VN` thành 5 model: `Random, MostPopular, ALS_implicit, ItemKNN_cosine, SASRec_CE`.
- Thêm cảnh báo nếu `docs` thiếu `run_id` (dữ liệu cũ) → hiện banner "dữ liệu cũ, chạy stage mongo".
- Giữ `sys.stdout.reconfigure(...)` (KHÔNG dùng `io.TextIOWrapper` dưới Streamlit — crash app).

### 4.3 `configs/experiment_protocol_v1.json`
- `models.sota: ["sasrec_ce"]`, `models.classical: ["als", "itemknn"]`, `phase_1_scope` bỏ hoặc = `["most_popular","als","random","itemknn","sasrec_ce"]`.
- `controls.project_seeds: [42]` (đúng thực tế: 1 seed).
- Không xoá file — nếu cần, tạo `experiment_protocol_v2.json` và trỏ `protocol_id` mới.

---

## 5. VIỆC CÒN THIẾU CHO A2 (60%) — BÁO CÁO

### 5.1 Cấu trúc báo cáo theo đúng "Bài 1–5" của syllabus

| Buổi | Nội dung syllabus | Chương báo cáo | Nguồn có sẵn |
|---|---|---|---|
| Bài 1 | Tìm hiểu bài toán | Ch1 Đặt vấn đề | `01_De_tai_va_Ke_hoach.md` §1–2 (gap 3 phần, RQ1–RQ5, FINER) |
| Bài 2 | Thiết kế giải pháp + khảo sát công nghệ | Ch2 Cơ sở lý thuyết + Ch3 Thiết kế | `01_...md` §6 (6 tầng), `05C_Baseline_3_tang_DSRM.md`, `08_Tao_tac_SLI_va_giao_thuc_audit.md` |
| Bài 3 | Prototype + chuẩn bị dữ liệu | Ch3.5 Dữ liệu & tiền xử lý | nb02–04, `MetErrors/io.md`, split manifest |
| Bài 4 | Hiện thực giải pháp | Ch3.6 Hiện thực (DSRM 6 bước) + Ch4.1 Thiết lập | `Architecture.md`, `notebooks/jupyter/README.md`, `runs/*/manifest.json` |
| Bài 5 | Thực nghiệm + báo cáo | **Ch4 Kết quả & Đối chuẩn + Ch4.3 Ablation/Thảo luận** + KL | `comparison.json`, `stats_*.json`, `gpu_cost_benchmark.csv` |

### 5.2 Việc phải làm
1. Tạo `chuong4.tex` — 3 phần theo mẫu Bài 04 (Thiết lập thực nghiệm / Kết quả & Đối chuẩn / Ablation & Thảo luận). Bảng bắt buộc:
   - Bảng NDCG@10 × HR@10 cho 5 model × 3 split (từ `comparison.json`), ghi rõ SASRec_CE chạy GPU, **không** so runtime với CPU baseline.
   - Bảng leakage: `temporal_violation_global_pct` 100,0000 / 0,0000 / 99,9988 và per-user 98,9158 / 0,0000 / 0,0000.
   - Bảng Wilcoxon 20 cặp + CI 95% + rank-biserial r (`stats_*.json`), ghi `reversals_found = 0`, `best_model_reversals_found = 2`.
   - Bảng chi phí vận hành (RQ3): ALS 286,7 s · ItemKNN 499,7 s · Random 111,1 s · MostPopular 15,3 s (tổng 3 split, CPU); SASRec 1454,4 s (GPU, tách riêng); RSS peak từ `gpu_cost_benchmark` (ItemKNN 10.543 MB, SASRec 10.722 MB).
   - Bảng tích hợp Big Data: HDFS 167,8 MB · MapReduce 323.737 key · G3 323.737/323.737 = 100,0000% · MongoDB 6 doc + 62.423 item · R 7 PNG · Streamlit HTTP 200.
2. Thêm mục **DSRM 6 bước** vào `chuong3.tex` (nguồn: `05C`, `08`).
3. Điền ~35 placeholder trong `chuong1–3.tex` (danh sách placeholder: xem `docs/Project/Main/Notes/04.md`).
4. Render `fig8_prisma_flow.svg` → PNG (headless Chrome, cùng pattern `scripts/15_screenshot_dashboard.py`).
5. Mọi hình trong báo cáo phải trỏ tới `docs/Project/Main/report/Big_Data/figures/`.

**Tuyệt đối không**: nhắc EASE/BPR như phương pháp đã chạy (chỉ nói "không đưa vào phạm vi"), không nhắc Nemenyi, không nhắc serendipity như đã đo, không nói "reproduction" cho paper chưa tái lập đủ — dùng nhãn `method_informed_implementation`.

---

## 6. RỦI RO & PHƯƠNG ÁN B

| Rủi ro | Xác suất | Phương án B |
|---|---|---|
| Docker không khởi động được (máy không ảo hoá / không đủ RAM) | Cao | **Khai báo kèm bằng chứng đã chạy**: trình bày `results/g3_crosscheck.json` + ảnh `fig8_prisma_flow.svg` + log `JOB_STATUS=SUCCESS` như "lần chạy xác minh 2026-11-04 trên cụm 5 container". Demo trực tiếp bằng Spark local + Parquet + MongoDB + Streamlit. Nói rõ "local[4], không phải cluster". |
| MongoDB không start được (không có quyền admin) | Trung bình | `mongod --dbpath data/mongodb/db --port 27017` chạy non-admin (đã từng dùng). Nếu vẫn fail: dashboard/R đọc thẳng `runs/*/outputs/*.json` qua biến `--source json`. |
| Thiếu R package | Cao | `install.packages(c("jsonlite","dplyr","ggplot2","mongolite","corrplot"), lib="D:/R-library", repos="https://cloud.r-project.org")`. Nếu cài fail: dùng 7 PNG đã có ở `D:\recsys_data\reports\figures\` (matplotlib) và ghi trong báo cáo là "hình sinh bởi pipeline Python; R script đi kèm để tái lập". |
| `14_perf_benchmark.py` vẫn fail shuffle | Thấp (winutils đã có) | Bỏ stage benchmark khỏi demo; RQ3 đã có số canonical từ `05_Benchmark_Chi_Phi_Van_Hanh_RQ3.md`. |
| Hết thời gian trước hạn A2 | Trung bình | Thứ tự ưu tiên: **§5 báo cáo > §4 Mongo 5 model > §3.3 preflight > §3.2 compose**. Báo cáo là 60%, compose chỉ là công cụ. |

---

## 7. LỘ TRÌNH THEO 5 BUỔI + THỨ TỰ RẺ-TRƯỚC

Ước thời gian cho 1 người, máy đã có sẵn dữ liệu và kết quả nghiên cứu.

| Bước | Việc | Ước lượng | Phụ thuộc |
|---|---|---|---|
| 0 | `configs/paths.py` + refactor 12 script đọc path | 1,5 h | — |
| 1 | `scripts/00_preflight.py` + bảng xanh/đỏ | 1 h | 0 |
| 2 | `scripts/run_bigdata_pipeline.py` (khung + stage `mongo/r/dashboard`) | 2 h | 0,1 |
| 3 | `scripts/21_store_mongodb_v2.py` (5 model) + sửa dashboard/R | 3 h | 2 |
| 4 | Bật MongoDB (service hoặc `mongod` non-admin) → chạy stage `mongo` `r` `dashboard` | 1 h | 3 |
| 5 | Cài R package vào `D:\R-library` → chạy `06_analysis_r.R` | 0,5 h | 4 |
| 6 | `docker-compose.yml` + `docker/hadoop.env` + bật Docker Desktop | 2 h | — |
| 7 | Chạy stage `hdfs` → `mapreduce` → `crosscheck`, so với `results/g3_crosscheck.json` cũ | 2 h | 6 |
| 8 | Stage `benchmark` (retry `14_perf_benchmark.py`) | 0,5 h | 1 |
| 9 | Render `fig8_prisma_flow` → PNG | 0,3 h | — |
| 10 | Viết `chuong4.tex` (3 phần, 5 bảng) | 6 h | 3,4 |
| 11 | DSRM vào `chuong3.tex` + điền ~35 placeholder `chuong1–3` | 4 h | — |
| 12 | Rà số liệu toàn báo cáo đối chiếu `runs/*/outputs` | 2 h | 10,11 |
| 13 | Dựng slide A1 (rubric R3) từ báo cáo | 3 h | 10 |

**Đường tối thiểu nếu Docker chết:** bỏ bước 6–8, giữ 0–5 + 9–13. Demo vẫn đủ 4 tầng (HDFS khai báo bằng bằng chứng, Spark + Mongo + R + Streamlit chạy thật).

---

## 8. BẢNG LỆNH CHẠY (copy-paste, PowerShell)

```powershell
# 0) vào repo + venv
cd "d:\Master Exers\Big Data\Recomendation_System"
.\.venv\Scripts\Activate.ps1

# 1) preflight — phải xem bảng trước khi chạy bất cứ gì
python scripts\00_preflight.py

# 2) MongoDB (chọn 1)
Get-Service MongoDB | Start-Service            # nếu có quyền admin
# hoặc non-admin:
# mongod --dbpath data\mongodb\db --port 27017

# 3) Docker Desktop (mở GUI, đợi "Engine running")
docker compose up -d
docker ps                                      # phải thấy 5 container

# 4) pipeline theo stage (mỗi stage in SKIP/BLOCKED thay vì crash)
python scripts\run_bigdata_pipeline.py --stage hdfs
python scripts\run_bigdata_pipeline.py --stage mapreduce
python scripts\run_bigdata_pipeline.py --stage crosscheck    # so 323.737/323.737
python scripts\run_bigdata_pipeline.py --stage mongo         # 5 model
python scripts\run_bigdata_pipeline.py --stage r
python scripts\run_bigdata_pipeline.py --stage dashboard
python scripts\run_bigdata_pipeline.py --stage benchmark

# 5) R thủ công nếu cần
& "C:\Program Files\R\R-4.6.2\bin\Rscript.exe" scripts\06_analysis_r.R

# 6) kiểm tra kết quả
Get-Content results\g3_crosscheck.json | Select-Object -First 20
```

Checkpoint kỳ vọng: sau `crosscheck` phải ra `match_pct = 100,0000`; sau `mongo` phải có 15 doc `(3 split × 5 model)`; sau `dashboard` phải có `fig9_dashboard.png` mới.

---

## 9. TỰ CHẤM THEO RUBRIC A2

| CLO | Yêu cầu | Bằng chứng |
|---|---|---|
| CLO1 — biết mô hình/kỹ thuật Big Data | Ch2 trình bày HDFS, MapReduce, Spark, MongoDB, R, Streamlit + 5 model RS | `chuong2.tex` |
| CLO2 — xác định được bài toán Big Data trong ứng dụng thực | Ch1: gap 3 phần, RQ1–RQ5, 25M tương tác, 162.541 user | `chuong1.tex`, `01_De_tai...md` |
| CLO3 — áp dụng kỹ thuật hiệu quả | Ch3+Ch4: 5 model × 3 split, 10/10 gate PASS, Wilcoxon, leakage audit, chi phí vận hành | `runs/*/outputs`, `comparison.json` |
| CLO4 — trình bày/giải thích giải pháp kỹ thuật | Slide A1 + dashboard + 7 hình + bảng số | `docs/Project/Main/Presentation/`, `fig1..fig9`, `fig9_dashboard.png` |
| Bài 1–5 đủ | 5 buổi có sản phẩm riêng | §5.1 bảng ánh xạ |

---

## 10. KHÔNG ĐƯỢC LÀM

- Không sửa `runs/*/outputs/**` và `comparison.json` — đây là nguồn số của báo cáo.
- Không sửa `docs/Project/Main/Notes/03.md`, `Notes/04.md`.
- Không chạy lại multi-seed, không bật Nemenyi, không thêm EASE/BPR.
- Không so runtime SASRec (GPU) với baseline CPU.
- Không gọi `local[4]` là "cluster".
- Không claim `paper_replication` khi chỉ là `method_informed_implementation`.
- Không trộn số Track A (tái lập paper) với Track B (thí nghiệm dự án) trong cùng một bảng.

---

## 11. CÂU HỎI CẦN CHỐT (hỏi trước khi làm §5)

1. A2 chỉ cần **báo cáo + demo prototype**, hay còn **slide bảo vệ** riêng?
2. **Hạn nộp / ngày báo cáo A2**?
3. Được phép thêm `docker-compose.yml` + thư mục `docker/` ở root repo?
4. Có **quyền admin** để `Start-Service MongoDB` và cài R package vào `D:\R-library` không?
5. Giảng viên chấp nhận **MapReduce Java** (đã hiện thực) hay bắt buộc Python streaming? Syllabus chỉ ghi "MR và Spark".

