# KẾ HOẠCH TRIỂN KHAI ĐỒ ÁN BIG DATA (BDA363) — DỰA TRÊN ĐỒ ÁN PPNCKH

> File tạm (`Normal/Others/TEMP.md`) — ghi đè được. Nguồn sự thật về số liệu vẫn là
> `docs/Project/Plans/Research/**` và `runs/<run_id>/outputs/*.json`.
> Ngày lập: 2026-11-26 · Cập nhật 2026-11-29: **chuyển môi trường thực thi sang Google Colab** (giảng viên yêu cầu).
> Trạng thái máy local: đã kiểm tra trực tiếp (mục §0).

---

## 0. TRẠNG THÁI THẬT

### 0.1 Đã có, dùng lại được ngay

| Hạng mục | Bằng chứng | Trạng thái |
|---|---|---|
| Dataset ml-25m | 25.000.095 ratings · 162.541 users · 59.047 item có rating · 678.260.987 B | OK |
| Parquet cache | `D:\recsys_data\parquet\ratings\part-00000.parquet` | OK (local) |
| 3 split Parquet | `D:\recsys_data\splits\{random80_20, temporal_global, leave_one_out}\{train,test}` | OK (local) |
| 14 notebook `00`–`13` | `notebooks/jupyter/*.executed.ipynb`, 10/10 gate PASS, 15/15 metric fixture PASS | OK (Jupyter local) |
| 5 model baseline FULL | `runs/20261120_012944_09_compare_and_reversal_21d0811a/outputs/comparison.json` | OK |
| Thống kê cặp | `runs/20261118_151202_12_paired_stats_9b864f59/outputs/` | OK |
| GPU cost benchmark | `reports/gpu_cost_benchmark.{json,csv}`, `benchmark_id=gpu_cost_20261125_224924`, 15/15 COMPLETED, RTX 4050 Laptop | OK (hardware khác Colab) |
| Hình cho báo cáo | `D:\recsys_data\reports\figures\fig1..fig7.png` + `docs/Project/Main/report/Big_Data/figures\fig1..fig9` | OK |
| Stack Big Data từng chạy | `results/g3_crosscheck.json` (323.737/323.737 = 100,0000%), MongoDB `recsys` 6 doc/42 field + `item_profile` 62.423 doc, R → 7 PNG + 2 CSV, Streamlit HTTP 200 | OK (2026-11-04, cụm Docker local) |

### 0.2 Đang hỏng / thiếu trên máy local (không còn là blocker chính vì chuyển Colab)

| # | Vấn đề | Bằng chứng | Mức sau khi chuyển Colab |
|---|---|---|---|
| B1 | Docker Desktop không chạy | `docker ps` → `open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified`, exit 1 | **Hết blocker** — Colab không có Docker, đổi sang Hadoop pseudo-distributed (§3.3) |
| B2 | MongoDB không chạy | service `Stopped`, không `mongod`, `Test-NetConnection 127.0.0.1:27017` → False | **Hết blocker** — Colab chạy `mongod` dạng process |
| B3 | `D:\R-library` không tồn tại | `Test-Path D:\R-library` → False | **Hết blocker** — đổi sang `/content/Rlib` |
| B4 | Không có `docker-compose.yml` | không tồn tại | **Huỷ bỏ** — không dùng Docker nữa |
| B5 | Hardcoded absolute path (`D:\recsys_data\...`, `C:\Users\PC\.openclaw\...)` | `grep scripts` | **Cao** — chặn cả Colab lẫn local, phải sửa (§3.1) |
| B6 | `05_store_mongodb.py` / `06_analysis_r.R` / `07_dashboard.py` chỉ đọc `poc6_*.json` + 2 model | đọc source | Cao — dashboard/R phải hiện 5 model canonical (§4) |
| B7 | `configs/experiment_protocol_v1.json` lệch thực tế (`sota: []`, 10 seed, `phase_1_scope` 2 model) | đọc file | Trung bình (§4.3) |
| B8 | Chưa có chương 4 (Kết quả & Thực nghiệm); `chuong1–3.tex` ~35 placeholder; chưa có DSRM | `MauBaoCao_Latex_Main/` | **Cao — chặn A2 60%** (§5) |
| B9 | `fig8_prisma_flow.svg` chỉ có SVG | `report/Big_Data/figures/` | Nhỏ |
| B10 | Notebook `00`–`13` gắn cứng Windows (`winutils`, `D:/recsys_data`, `spark.local.dir`) | grep notebook | **Cao** — không chạy được trên Colab nguyên trạng (§3.2) |

### 0.3 CHUYỂN SANG COLAB — hệ quả thiết kế (mới 2026-11-29)

Giảng viên yêu cầu chạy trên Google Colab ⇒ **Colab là môi trường chính thức**, máy Windows chỉ còn là nơi dev + lưu trữ. Các thay đổi bắt buộc:

| Hạng mục | Local (cũ) | Colab (mới) | Ghi chú |
|---|---|---|---|
| Cụm Hadoop | Docker 5 container `bde2020/hadoop-*:2.0.0-hadoop3.2.1-java8` | **Hadoop 3.2.1 tarball, pseudo-distributed** (`localhost:9000`, 1 datanode, YARN 1 nodemanager) | Colab không hỗ trợ Docker lồng nhau |
| winutils / hadoop.dll | bắt buộc trên Windows | **không cần** (Linux) | bỏ khỏi mọi notebook Colab |
| Đường dẫn dữ liệu | `D:\recsys_data` | `/content/recsys_data` (+ Drive archive) | qua `RECSYS_DATA` (§3.1) |
| R library | `D:\R-library` | `/content/Rlib` | qua `RECSYS_R_LIB` |
| MongoDB | Windows service | `mongod --dbpath /content/mongo/db` | process, không service |
| Spark | 4.2.0 + Java (local venv) | **kiểm tra `java -version` trước**: Java 11 → `pyspark==3.5.3`; Java 17 → `pyspark==4.x` | Spark version phải ghi vào manifest |
| GPU | RTX 4050 Laptop 6 GB | **T4 16 GB / L4 / A100** | **số GPU không so sánh được với `gpu_cost_20261125_224924`** |
| Kiểm chứng dashboard | HTTP 200 + CDP screenshot | Streamlit + `cloudflared` tunnel + iframe/selenium | §3.4 |
| Vòng đời | vĩnh viễn | VM xoá sau ~12 h (idle 90 phút) | mọi output phải đẩy lên Drive (§3.5) |

**Nguyên tắc bất biến giữ nguyên:** Colab chỉ là *nơi chạy lại* pipeline. Không đổi split, không đổi seed 42, không đổi K=10, không đổi relevance ≥ 4.0. Mọi số canonical vẫn lấy từ `runs/*/outputs` (chạy trên local); nếu chạy lại trên Colab thì ghi **nhãn môi trường riêng** và không trộn vào bảng canonical.

---

## 1. PPNCKH vs BIG DATA — khác biệt cần thiết kế lại

| | PPNCKH (IT252STRM) | Big Data (BDA363) |
|---|---|---|
| Sản phẩm | Đề cương NC + slide bảo vệ | **Prototype chạy được trên Colab** + báo cáo đồ án cuối kỳ |
| Trọng số | — | **A1 40%** (chuyên cần + phát biểu + thuyết trình, rubric R3, CLO1–4) · **A2 60%** = *Đồ án môn học cuối kỳ — Báo cáo đồ án cuối kỳ* (CLO1–4) |
| Cấu trúc hướng dẫn | 5 chương + slide | **5 buổi "Bài 1–5"**: (1) bài toán · (2) thiết kế + khảo sát công nghệ · (3) prototype + chuẩn bị dữ liệu · (4) hiện thực giải pháp · (5) **thực nghiệm + báo cáo + vẽ hình** |
| Công nghệ bắt buộc | không bắt buộc | Chương 7: "xây dựng ứng dụng dữ liệu lớn trên **MR và Spark**" |
| Môi trường | tự chọn | **Google Colab** (bắt buộc) |
| Giáo trình | — | Tom White, *Hadoop: The Definitive Guide*, 4th ed., 2015; Miner & Shook, *MapReduce Design Patterns*, 2012 |

**Chiến lược:** không làm lại nghiên cứu. Kết quả PPNCKH (5 model × 3 split, thống kê, leakage audit) = **Chương 4** của A2. Phần mới của Big Data = **tầng tích hợp chạy trên Colab**: HDFS → MapReduce Java → Spark → MongoDB → R → Streamlit, khoác lên pipeline đã có, **không đổi protocol đánh giá**.

---

## 2. KIẾN TRÚC ĐÍCH (4 tầng, chạy trong 1 phiên Colab)

```
[Google Drive]  runs/*/outputs (canonical, từ local)  +  ml-25m.zip
      |  mount + rsync
      v
/content/recsys_data/{raw,parquet,splits}      (disk local của VM, nhanh)
      |
LAYER 1  HDFS pseudo-distributed  hdfs://localhost:9000/recsys/ratings/part-00000.parquet
LAYER 2a MapReduce (Java)         /recsys/ratings_csv -> PopularityByYear -> /recsys/out/popularity_by_year
LAYER 2b Spark (canonical 5 model, đọc runs/ từ Drive)  [KHÔNG tính lại trừ khi cần demo]
LAYER 3  MongoDB /content/mongo   audit_metrics (split, model) + item_profile
LAYER 4a R  /content/Rlib         jsonlite+ggplot2 (+mongolite optional) -> 7 PNG + 2 CSV
LAYER 4b Streamlit + cloudflared  localhost:8501 -> URL công khai -> screenshot
      |
      v
[Google Drive]  /MyDrive/recsys/{runs_light, reports, results, figures}   (lưu vĩnh viễn)
```

Sửa lệch tài liệu: `01_De_tai_va_Ke_hoach.md` §6 ghi MapReduce "bằng Python (`mrjob`/`hadoop-streaming`)" — **thực tế hiện thực bằng Java** (`scripts/02_PopularityByYear.java`, `03_run_mapreduce.sh`, `JOB_STATUS=SUCCESS`, 323.737 key). Plan lấy **Java làm chuẩn**.

**Luật bất biến:** tầng Big Data chỉ ĐỌC `runs/<id>/outputs/*.json`, chỉ GHI vào `results/`, `reports/`, MongoDB, `docs/.../report/Big_Data/`, Drive archive.

---

## 3. THIẾT KẾ "CHẠY CHO TIỆN" TRÊN COLAB

### 3.1 `configs/paths.py` — một chỗ khai path, tự nhận môi trường

```python
# configs/paths.py
import os, sys
from pathlib import Path

ON_COLAB = "google.colab" in sys.modules or Path("/content").exists()

ROOT      = Path(__file__).resolve().parents[1]
DATA_ROOT = Path(os.environ.get("RECSYS_DATA", "/content/recsys_data" if ON_COLAB else r"D:\recsys_data"))
RAW       = DATA_ROOT / "raw" / "ml-25m"
PARQUET   = DATA_ROOT / "parquet" / "ratings"
SPLITS    = DATA_ROOT / "splits"
POC       = DATA_ROOT / "poc"
REPORTS   = DATA_ROOT / "reports"
FIGURES   = REPORTS / "figures"
SPARK_TMP = DATA_ROOT / "spark_tmp"     # BẮT BUỘC trên /content, KHÔNG đặt trên Drive

RUNS      = Path(os.environ.get("RECSYS_RUNS", str(ROOT / "runs")))
RESULTS   = ROOT / "results"
R_LIB     = Path(os.environ.get("RECSYS_R_LIB", "/content/Rlib" if ON_COLAB else r"D:\R-library"))
DRIVE     = Path("/content/drive/MyDrive/recsys")
```

R dùng cùng biến: `Sys.getenv("RECSYS_DATA", "/content/recsys_data")`, `Sys.getenv("RECSYS_R_LIB", "/content/Rlib")`.
Gỡ B5 + B10: không còn `D:\` / `winutils` / `.openclaw` trong code chạy Colab. Refactor 12 script (`00,01,04,05,06,07,08,09,11,12,13,14`) + 14 notebook sang `from configs.paths import *`.

### 3.2 Bộ notebook Colab `notebooks/colab/` (mới — không sửa `notebooks/jupyter/`)

Giữ `notebooks/jupyter/` nguyên trạng làm **bằng chứng lịch sử chạy trên Windows** (đã 10/10 gate PASS). Bộ Colab là bản chạy lại cho môn Big Data, mỗi file = 1 buổi demo, mở độc lập được, cell đầu tự bootstrap:

| Notebook | Nội dung | Sản phẩm | Thời gian |
|---|---|---|---|
| `BD00_bootstrap.ipynb` | mount Drive · check `java -version`, RAM, disk · `pip install pyspark` đúng bản · rsync `runs_light` từ Drive | `env_manifest.json` | 3–5 phút |
| `BD01_data_parquet.ipynb` | tải `ml-25m.zip` (hoặc copy từ Drive) → `00_download_and_prepare.py` → parquet + 3 split | `parquet/`, `splits/`, manifest | 5–8 phút |
| `BD02_hdfs_pseudo.ipynb` | cài Hadoop 3.2.1 tarball, format namenode, `start-dfs.sh` + `start-yarn.sh`, `hdfs dfs -put` | `hdfs dfs -ls /recsys/ratings` | 6–8 phút |
| `BD03_mapreduce_java.ipynb` | `javac` + `hadoop jar PopularityByYear` trên YARN, đếm key | `JOB_STATUS=SUCCESS`, 323.737 key | 3–6 phút |
| `BD04_crosscheck_g3.ipynb` | Spark đọc output HDFS, đối chiếu `g3_crosscheck.json` | `results/g3_crosscheck.json` | 2 phút |
| `BD05_spark_showcase.ipynb` | đọc 5 model từ `runs/*/outputs` + (tuỳ chọn) chạy lại 1 model trên Colab có nhãn `colab_*` | bảng 5 model | 2 phút (hoặc 10–20 phút nếu chạy lại) |
| `BD06_mongodb.ipynb` | cài `mongod` tarball, start, nạp `item_profile` + 15 doc 5 model | `recsys.audit_metrics` | 4–6 phút |
| `BD07_r_analysis.ipynb` | `apt install r-base-dev`, cài R package vào `/content/Rlib`, chạy `06_analysis_r.R` | 7 PNG + 2 CSV | 8–12 phút |
| `BD08_dashboard.ipynb` | `streamlit run` + `cloudflared tunnel`, chụp hình | URL công khai + `fig9_dashboard.png` | 4–6 phút |
| `BD09_benchmark.ipynb` | `14_perf_benchmark.py` trên Colab CPU, nhãn `colab_cpu_*` | `reports/perf_colab_*.json` | 10–20 phút |

Quy ước mỗi notebook: cell 1 = `# @title Bootstrap (chạy trước)` chứa mount + pip + `os.environ`, cell cuối = `# @title Xuất artifact lên Drive`. Không notebook nào phụ thuộc state của notebook khác (Colab dễ mất session).

### 3.3 Cell cài đặt chuẩn (Hadoop pseudo-distributed + Java)

```python
# BD02 cell 1 — chọn Java theo bản Spark sẽ dùng
!apt-get -qq install -y openjdk-11-jdk-headless > /dev/null
import subprocess; print(subprocess.run(["java","-version"],capture_output=True,text=True).stderr)
```
```python
%%bash
set -e
HADOOP_VER=3.2.1
cd /content
[ -d hadoop-$HADOOP_VER ] || { wget -q https://archive.apache.org/dist/hadoop/common/hadoop-$HADOOP_VER/hadoop-$HADOOP_VER.tar.gz; tar -xzf hadoop-$HADOOP_VER.tar.gz; }
export HADOOP_HOME=/content/hadoop-$HADOOP_VER
export HADOOP_CONF_DIR=$HADOOP_HOME/etc/hadoop
cat > $HADOOP_CONF_DIR/core-site.xml <<'X'
<configuration><property><name>fs.defaultFS</name><value>hdfs://localhost:9000</value></property>
<property><name>hadoop.tmp.dir</name><value>/content/hdfs/tmp</value></property></configuration>
X
cat > $HADOOP_CONF_DIR/hdfs-site.xml <<'X'
<configuration>
<property><name>dfs.replication</name><value>1</value></property>
<property><name>dfs.namenode.name.dir</name><value>/content/hdfs/name</value></property>
<property><name>dfs.datanode.data.dir</name><value>/content/hdfs/data</value></property></configuration>
X
cat > $HADOOP_CONF_DIR/mapred-site.xml <<'X'
<configuration><property><name>mapreduce.framework.name</name><value>yarn</value></property>
<property><name>yarn.app.mapreduce.am.env</name><value>HADOOP_MAPRED_HOME=/content/hadoop-3.2.1</value></property>
<property><name>mapreduce.map.env</name><value>HADOOP_MAPRED_HOME=/content/hadoop-3.2.1</value></property>
<property><name>mapreduce.reduce.env</name><value>HADOOP_MAPRED_HOME=/content/hadoop-3.2.1</value></property></configuration>
X
cat > $HADOOP_CONF_DIR/yarn-site.xml <<'X'
<configuration>
<property><name>yarn.nodemanager.aux-services</name><value>mapreduce_shuffle</value></property>
<property><name>yarn.nodemanager.resource.memory-mb</name><value>4096</value></property>
<property><name>yarn.scheduler.maximum-allocation-mb</name><value>4096</value></property>
<property><name>yarn.nodemanager.resource.cpu-vcores</name><value>2</value></property></configuration>
X
echo 'export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64' >> $HADOOP_CONF_DIR/hadoop-env.sh
echo 'export HDFS_NAMENODE_USER=root HDFS_DATANODE_USER=root HDFS_SECONDARYNAMENODE_USER=root YARN_RESOURCEMANAGER_USER=root YARN_NODEMANAGER_USER=root' >> $HADOOP_CONF_DIR/hadoop-env.sh
rm -rf /content/hdfs; mkdir -p /content/hdfs/{name,data,tmp}
$HADOOP_HOME/bin/hdfs namenode -format -force -nonInteractive
$HADOOP_HOME/sbin/start-dfs.sh; $HADOOP_HOME/sbin/start-yarn.sh
sleep 5; $HADOOP_HOME/bin/hdfs dfsadmin -report | head -20
```

**Bẫy phải nhớ (Colab):**
- `/content/hdfs` **không được** đặt trên Drive → Drive là FUSE, HDFS lock hỏng, job treo.
- VM reset ⇒ format lại namenode + `start-dfs.sh` lại (đưa vào cell idempotent như trên).
- Java 17 + Hadoop 3.2.1 lỗi reflection → hoặc hạ Java 11, hoặc `export HADOOP_OPTS="--add-opens java.base/java.lang=ALL-UNNAMED ..."`. Chốt: **Java 11 + Hadoop 3.2.1 + pyspark 3.5.3** nếu không cần Spark 4; đổi sang Java 17 + pyspark 4.x + Hadoop 3.4.1 nếu muốn khớp local.
- `hdfs dfs -put` file 167,8 MB parquet: vài giây; nhưng `docker cp` **không tồn tại** trên Colab → `01_ingest_hdfs.py` phải có nhánh `--mode local` gọi `hdfs dfs -put` trực tiếp (bỏ 3 dòng `docker cp`/`docker exec`).
- `03_run_mapreduce.sh` hiện `docker exec namenode bash ...` → chạy trực tiếp `bash scripts/03_run_mapreduce.sh` trên Colab; sửa `HADOOP_HOME=/content/hadoop-3.2.1`, bỏ nhánh `docker cp`.
- MapReduce dùng UTC, Spark mặc định local (UTC+7) → giữ `spark.sql.session.timeZone=UTC`, nếu không G3 lệch 7,65%.

### 3.4 Các tầng còn lại trên Colab

| Tầng | Cell chính | Lưu ý riêng của Colab |
|---|---|---|
| MongoDB | `wget https://fastdl.mongodb.org/linux/mongodb-linux-x86_64-ubuntu2204-7.0.14.tgz` → `tar` → `mongod --dbpath /content/mongo/db --fork --logpath /content/mongo/mongod.log` | không có service/quyền admin; `pkill mongod` trước khi chạy lại |
| R | `apt-get install -y r-base-dev libssl-dev libcurl4-openssl-dev libsasl2-dev` → `install.packages(..., lib="/content/Rlib")` | `mongolite` cài hay fail (SSL/SASL) ⇒ **thiết kế B: R chỉ đọc JSON export**; `06_analysis_r.R` bỏ `library(mongolite)` khỏi đường bắt buộc, đọc `reports/audit_export.json` do `pymongo` xuất ra. Bắt buộc vì Colab dễ vỡ chuỗi phụ thuộc |
| Streamlit | `pip -q install streamlit` → `nohup streamlit run scripts/07_dashboard.py --server.port 8501 --server.headless true &` → `cloudflared tunnel --url http://localhost:8501` | không mở được localhost trong Colab; lấy URL `*.trycloudflare.com` in ra để đưa vào báo cáo |
| Screenshot | `google.colab.output.serve_kernel_port_as_iframe(8501)` (bằng chứng) hoặc `apt install chromium-driver` + selenium → `scripts/15_screenshot_dashboard.py --url http://localhost:8501` | nếu fail, dùng `fig9_dashboard.png` đã có (152.694 B) và ghi rõ "chụp từ lần chạy 2026-11-04" |
| Spark | `pip install pyspark==3.5.3` (Java 11) hoặc `4.2.0` (Java 17) | RAM free 12,7 GB → `local[2]`, `driver.memory=8g`, `spark.local.dir=/content/recsys_data/spark_tmp`. ItemKNN k=100 trên 162.541 user **có thể OOM** → xem §6 |

### 3.5 Vòng đời session — bắt buộc có cell "lưu/khôi phục"

```python
# cuối mỗi notebook
from pathlib import Path; import shutil
dst = Path("/content/drive/MyDrive/recsys")
for d in ["results", "reports"]:
    shutil.copytree(d, dst/d, dirs_exist_ok=True)
```
```python
# đầu mỗi notebook
!mkdir -p /content/runs && rsync -a /content/drive/MyDrive/recsys/runs_light/ /content/runs/
```
`runs_light` = chỉ `outputs/`, `manifest.json`, `figures/` (bỏ `checkpoints/`) — `runs/` đầy đủ ~100 thư mục, nặng, Drive FUSE sẽ chậm.

### 3.6 `scripts/00_preflight.py` → `scripts/bd_preflight.py` (chạy được cả 2 nơi)

In bảng `[OK]/[WARN]/[BLOCKED]`, không traceback:

| Kiểm tra | Cách | Colab |
|---|---|---|
| Python/Spark | `pyspark.__version__` | pip cài đúng bản |
| Java | `java -version`, `JAVA_HOME` | phải khớp bản Spark |
| Parquet + 3 split | `Path.exists()` | build ở BD01 |
| Chế độ HDFS | `hdfs dfsadmin -report` (hoặc `docker ps` nếu local) | pseudo-dist |
| MongoDB 27017 | `MongoClient(...).server_info()` | `mongod` process |
| R + Rlib | `Rscript -e 'library(jsonlite)'` | `/content/Rlib` |
| RAM/disk | `psutil`, `shutil.disk_usage` | cảnh báo nếu RAM < 12 GB với ItemKNN |
| `runs/*/outputs/comparison.json` | exists | rsync từ Drive |

### 3.7 `scripts/run_bigdata_pipeline.py` — vẫn giữ, nhưng chỉ để chạy local/CLI

Trên Colab thì "orchestrator" là thứ tự notebook BD00→BD09 (dễ chấm, dễ screenshot). Script vẫn hữu ích cho local + cho `!python` trong 1 cell:

```
python scripts/run_bigdata_pipeline.py --stage {prepare,hdfs,mapreduce,crosscheck,mongo,r,dashboard,benchmark,all}
```
Hành vi: gọi preflight trước, stage thiếu điều kiện in `SKIP (lý do)`, log `logs/pipeline_<ts>.log`, cuối in bảng "stage | trạng thái | artifact".

---

## 4. NÂNG TẦNG DỮ LIỆU LÊN 5 MODEL THẬT (gỡ B6)

Vấn đề: MongoDB/dashboard/R đang hiện **2 model từ `poc6_*.json`**, không khớp số canonical 5 model.

### 4.1 `scripts/21_store_mongodb_v2.py`
- Nguồn: `runs/<run_id>/outputs/comparison.json` + `*_summary.json`; chọn run mới nhất đủ 5 model; ghi `run_id` vào từng doc.
- Giữ `item_profile` (62.423 doc) như `05_store_mongodb.py`.
- Giữ tên field cũ (`split, model, ndcg10, hit_rate10, catalog_coverage, longtail_coverage, gini_exposure, popularity_bias_ratio, temporal_violation_*_pct`) + thêm `novelty10, diversity10, seconds, eval_users, run_id, protocol_id, env` (`env = "local_windows" | "colab"`).
- **Index unique phải dựng lại**: drop `(split, model)` rồi `create_index([("split",1),("model",1)], unique=True)`; `--reset` để xoá doc `poc6` cũ.
- Thêm collection `meta`: `{run_id, protocol_id, seed: 42, models: [...], env, built_at}` → dashboard hiện được "nguồn số".

### 4.2 `07_dashboard.py` + `06_analysis_r.R`
- `MODEL_VN` = 5 model: `Random, MostPopular, ALS_implicit, ItemKNN_cosine, SASRec_CE`.
- Nếu `docs` thiếu `run_id` → banner "dữ liệu cũ, chạy stage mongo".
- R: đọc `reports/audit_export.json` (do `21_...v2.py` xuất) là **đường chính**; `mongolite` chỉ là tuỳ chọn.
- Giữ `sys.stdout.reconfigure(...)`; **không** dùng `io.TextIOWrapper` dưới Streamlit (crash app).

### 4.3 `configs/experiment_protocol_v1.json`
- `models.sota: ["sasrec_ce"]`, `models.classical: ["als","itemknn"]`, `phase_1_scope` = 5 model.
- `controls.project_seeds: [42]`.
- Thêm `environments: [{id: "local_windows", spark: "4.2.0", java: "", gpu: "RTX 4050 Laptop"}, {id: "colab_t4", spark: "", gpu: "NVIDIA T4"}]` — khai báo để không trộn số.
- Không xoá file cũ; nếu cần thì `experiment_protocol_v2.json` + `protocol_id` mới.

---

## 5. VIỆC CÒN THIẾU CHO A2 (60%) — BÁO CÁO

### 5.1 Ánh xạ "Bài 1–5" → chương báo cáo

| Buổi | Nội dung syllabus | Chương | Nguồn có sẵn |
|---|---|---|---|
| Bài 1 | Tìm hiểu bài toán | Ch1 Đặt vấn đề | `01_De_tai_va_Ke_hoach.md` §1–2 (gap 3 phần, RQ1–RQ5, FINER) |
| Bài 2 | Thiết kế + khảo sát công nghệ | Ch2 Cơ sở lý thuyết + Ch3 Thiết kế | `01_...md` §6, `05C_Baseline_3_tang_DSRM.md`, `08_Tao_tac_SLI...md` |
| Bài 3 | Prototype + chuẩn bị dữ liệu | Ch3.5 Dữ liệu & tiền xử lý | nb02–04, `MetErrors/io.md`, split manifest |
| Bài 4 | Hiện thực giải pháp | Ch3.6 Hiện thực (DSRM 6 bước) + Ch4.1 Thiết lập | `Architecture.md`, notebook `BD00–BD09`, `runs/*/manifest.json` |
| Bài 5 | Thực nghiệm + báo cáo | **Ch4 Kết quả & Đối chuẩn + Ch4.3 Thảo luận** + KL | `comparison.json`, `stats_*.json`, `gpu_cost_benchmark.csv`, `perf_colab_*.json` |

### 5.2 Việc phải làm
1. `chuong4.tex` — 3 phần (Thiết lập / Kết quả & Đối chuẩn / Ablation & Thảo luận). Bảng bắt buộc:
   - NDCG@10 × HR@10 cho 5 model × 3 split (`comparison.json`); SASRec_CE chạy GPU, **không** so runtime với CPU baseline.
   - Leakage: `temporal_violation_global_pct` 100,0000 / 0,0000 / 99,9988; per-user 98,9158 / 0,0000 / 0,0000.
   - Wilcoxon 20 cặp + CI 95% + rank-biserial r; `reversals_found = 0`, `best_model_reversals_found = 2`.
   - Chi phí vận hành (RQ3): ALS 286,7 s · ItemKNN 499,7 s · Random 111,1 s · MostPopular 15,3 s (tổng 3 split, CPU local); SASRec 1454,4 s (GPU, tách); RSS peak ItemKNN 10.543 MB / SASRec 10.722 MB.
   - **Bảng mới — tầng Big Data trên Colab**: HDFS 167,8 MB · MapReduce 323.737 key · G3 100,0000% · MongoDB 15 doc + 62.423 item · R 7 PNG · Streamlit URL + screenshot · thời gian từng notebook BD00–BD09. Bảng này phải ghi `env = colab`, tách khỏi bảng canonical local.
2. DSRM 6 bước vào `chuong3.tex` (nguồn `05C`, `08`).
3. Điền ~35 placeholder trong `chuong1–3.tex` (danh sách: `docs/Project/Main/Notes/04.md`).
4. **Phụ lục mới: "Hướng dẫn tái lập trên Google Colab"** — link/`File > Save a copy` cho BD00–BD09, thứ tự chạy, thời gian, các bẫy (§3.3). Đây là phần giảng viên sẽ chấm trực tiếp.
5. Render `fig8_prisma_flow.svg` → PNG (Chromium/selenium trong BD08, hoặc local).
6. Mọi hình trỏ tới `docs/Project/Main/report/Big_Data/figures/`.

**Tuyệt đối không**: nói EASE/BPR đã chạy (chỉ "không đưa vào phạm vi"), không Nemenyi, không serendipity như đã đo, không `paper_replication` khi chỉ là `method_informed_implementation`.

---

## 6. RỦI RO & PHƯƠNG ÁN B (Colab-first)

| Rủi ro | Xác suất | Phương án B |
|---|---|---|
| Colab free chỉ 12,7 GB RAM, 2 vCPU → ItemKNN k=100 / Spark FULL 162.541 user OOM | **Cao** | Không chạy lại model nặng trên Colab. BD05 chỉ **đọc** `runs/*/outputs` từ Drive. Nếu buộc chạy lại: Colab Pro (51 GB) hoặc subsample 20.000 user và ghi nhãn `colab_subsample` — **không** trộn vào bảng canonical |
| Session reset / timeout 12 h / idle 90 phút giữa lúc chạy | Cao | Mỗi notebook ngắn (< 15 phút), tự bootstrap, tự đẩy artifact lên Drive (§3.5). Không bao giờ để HDFS/spark_tmp trên Drive |
| Java/Spark/Hadoop lệch bản → `NoSuchMethodError`, `IllegalAccessError` | Trung bình | Chốt bộ 3: Java 11 + Hadoop 3.2.1 + pyspark 3.5.3. Hoặc Java 17 + Hadoop 3.4.1 + pyspark 4.x. Ghi `spark.version`/`java.version` vào `env_manifest.json` |
| `cloudflared` tunnel bị chặn / URL hết hạn | Trung bình | `google.colab.output.serve_kernel_port_as_iframe(8501)` làm bằng chứng chính; `fig9_dashboard.png` cũ làm fallback; hoặc `localtunnel`/`ngrok` token |
| `mongolite` cài fail trên Ubuntu Colab (SSL/SASL) | Cao | R đọc `reports/audit_export.json` (JSON export từ `21_...v2.py`) — bỏ phụ thuộc mongolite |
| `r-base-dev` apt fail hoặc cài package > 10 phút | Trung bình | Dùng 7 PNG đã có ở `D:\recsys_data\reports\figures\` và ghi "hình sinh bởi pipeline Python; script R kèm để tái lập" |
| Drive FUSE chậm/không mount | Trung bình | Tải `ml-25m.zip` trực tiếp từ grouplens mỗi phiên (250 MB, ~1 phút); `runs_light` đóng gói `.zip` nhỏ |
| MapReduce trên Colab 2 vCPU chạy lâu (>10 phút) | Trung bình | Giảm `mapreduce.input.fileinputformat.split.maxsize`, hoặc chạy `LocalJobRunner` (`mapreduce.framework.name=local`) và ghi rõ "local mode, không phải YARN" — nhưng **ưu tiên YARN** vì syllabus cần MR+HDFS thật; nếu chuyển local phải khai báo |
| Không có GPU Colab (hết quota free) | Cao | Không cần GPU cho demo Big Data; SASRec giữ số từ `gpu_cost_20261125_224924` (RTX 4050) với nhãn hardware rõ ràng |

---

## 7. LỘ TRÌNH (Colab-first, rẻ-trước)

| Bước | Việc | Ước lượng | Phụ thuộc |
|---|---|---|---|
| 0 | `configs/paths.py` + refactor 12 script + ngắt `D:\`/`winutils`/`docker cp` | 2 h | — |
| 1 | `scripts/bd_preflight.py` (2 môi trường) | 1 h | 0 |
| 2 | Đóng gói `runs_light` + upload Drive + `ml-25m.zip` lên Drive | 1 h | — |
| 3 | `BD00_bootstrap` + `BD01_data_parquet` chạy sạch trên Colab | 2 h | 0,2 |
| 4 | `BD02_hdfs_pseudo` + `BD03_mapreduce_java` + `BD04_crosscheck` | 3 h | 3 |
| 5 | `21_store_mongodb_v2.py` + `BD06_mongodb` + export JSON | 3 h | 0 |
| 6 | `BD07_r_analysis` (R + `/content/Rlib`) | 1,5 h | 5 |
| 7 | `BD08_dashboard` (streamlit + cloudflared + screenshot) | 1,5 h | 5 |
| 8 | `BD05_spark_showcase` + `BD09_benchmark` (nhãn colab) | 2 h | 2 |
| 9 | Render `fig8_prisma_flow` → PNG | 0,3 h | 7 |
| 10 | `chuong4.tex` (5 bảng canonical + 1 bảng Colab) | 6 h | 5–8 |
| 11 | DSRM vào `chuong3.tex` + điền ~35 placeholder | 4 h | — |
| 12 | Phụ lục "Tái lập trên Colab" + kiểm số liệu toàn báo cáo | 3 h | 10,11 |
| 13 | Slide A1 (rubric R3) từ báo cáo | 3 h | 10 |

**Tổng ≈ 34 h.** Thứ tự ưu tiên nếu thiếu giờ: **10–12 (báo cáo, 60%) > 5 (Mongo 5 model) > 3–4 (HDFS/MR trên Colab) > 7 > 6 > 8 > 13**.
**Đường tối thiểu:** chỉ BD00–BD04 + BD06 + BD08 = vẫn đủ "MR + Spark + HDFS + MongoDB + dashboard" trên Colab; R và benchmark khai báo kèm artifact.

---

## 8. CELL/LỆNH CHẠY (copy-paste vào Colab)

```python
# --- Cell 0: bootstrap mọi notebook ---
from google.colab import drive; drive.mount('/content/drive')
!mkdir -p /content/recsys_data && rsync -a /content/drive/MyDrive/recsys/runs_light/ /content/runs/
!pip -q install pyspark==3.5.3 pyarrow pandas pymongo streamlit
!java -version
```

```python
# --- Cell 1: dữ liệu ---
!cd /content && unzip -q -o /content/drive/MyDrive/recsys/ml-25m.zip -d /content/recsys_data/raw/
!python scripts/00_download_and_prepare.py           # đọc RECSYS_DATA=/content/recsys_data
```

```python
# --- Cell 2: HDFS + MapReduce (nội dung §3.3) ---
!bash scripts/03_run_mapreduce.sh                     # bản Colab: HADOOP_HOME=/content/hadoop-3.2.1
!source /content/hadoop-3.2.1/etc/hadoop/hadoop-env.sh && hdfs dfs -cat /recsys/out/popularity_by_year/part-r-00000 | wc -l
```

```python
# --- Cell 3: crosscheck ---
!python scripts/08_crosscheck_g3.py                   # phải ra 323737/323737 = 100.0000%
```

```python
# --- Cell 4: MongoDB 5 model ---
!wget -q https://fastdl.mongodb.org/linux/mongodb-linux-x86_64-ubuntu2204-7.0.14.tgz -O /tmp/m.tgz
!mkdir -p /content/mongo/db && tar -xzf /tmp/m.tgz -C /content/mongo --strip-components=1
!pkill mongod || true
!nohup /content/mongo/bin/mongod --dbpath /content/mongo/db --port 27017 --bind_ip 127.0.0.1 > /content/mongo/mongod.log 2>&1 &
!sleep 4 && python scripts/21_store_mongodb_v2.py --reset
```

```python
# --- Cell 5: R ---
!apt-get -qq install -y r-base-dev libssl-dev libcurl4-openssl-dev libsasl2-dev > /dev/null
!mkdir -p /content/Rlib
!Rscript -e 'install.packages(c("jsonlite","dplyr","ggplot2","corrplot"), lib="/content/Rlib", repos="https://cloud.r-project.org")'
!Rscript scripts/06_analysis_r.R
```

```python
# --- Cell 6: dashboard + URL công khai ---
!pip -q install streamlit
!nohup streamlit run scripts/07_dashboard.py --server.port 8501 --server.headless true --server.address 0.0.0.0 > /content/st.log 2>&1 &
!wget -q https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -O /usr/local/bin/cloudflared && chmod +x /usr/local/bin/cloudflared
!nohup cloudflared tunnel --url http://localhost:8501 > /content/cf.log 2>&1 & sleep 12
!grep -o 'https://[a-z0-9-]*\.trycloudflare\.com' /content/cf.log | head -1
```

```python
# --- Cell 7: lưu lên Drive (cuối phiên) ---
import shutil
from pathlib import Path
dst = Path("/content/drive/MyDrive/recsys")
for d in ["results", "reports"]: shutil.copytree(d, dst/d, dirs_exist_ok=True)
```

Checkpoint: `crosscheck` → `match_pct = 100,0000`; `21_store_mongodb_v2` → 15 doc (3 split × 5 model); dashboard → URL `*.trycloudflare.com` trả HTTP 200 + `fig9_dashboard.png` mới.

---

## 9. TỰ CHẤM THEO RUBRIC A2

| CLO | Yêu cầu | Bằng chứng |
|---|---|---|
| CLO1 — biết mô hình/kỹ thuật Big Data | Ch2: HDFS, MapReduce, Spark, MongoDB, R, Streamlit + 5 model RS | `chuong2.tex` |
| CLO2 — xác định bài toán Big Data thực | Ch1: gap 3 phần, RQ1–RQ5, 25M tương tác, 162.541 user | `chuong1.tex`, `01_De_tai...md` |
| CLO3 — áp dụng kỹ thuật hiệu quả | Ch3+Ch4: 5 model × 3 split, 10/10 gate PASS, Wilcoxon, leakage, chi phí | `runs/*/outputs`, `comparison.json`, `perf_colab_*.json` |
| CLO4 — trình bày/giải thích giải pháp | Slide A1 + dashboard URL + 9 hình + bảng số + **notebook Colab chạy lại được** | `Presentation/`, `fig1..fig9`, `BD00–BD09` |
| Bài 1–5 đủ | 5 buổi có sản phẩm riêng | §5.1 |

---

## 10. KHÔNG ĐƯỢC LÀM

- Không sửa `runs/*/outputs/**`, `comparison.json` — nguồn số của báo cáo.
- Không sửa `docs/Project/Main/Notes/03.md`, `Notes/04.md`.
- Không sửa/ghi đè `notebooks/jupyter/` — nó là bằng chứng chạy Windows; bản Colab nằm ở `notebooks/colab/`.
- Không chạy lại multi-seed, không Nemenyi, không thêm EASE/BPR.
- Không so runtime SASRec (GPU) với baseline CPU; **không trộn số RTX 4050 với số Colab T4** — phải gắn nhãn `env`.
- Không gọi `local[2]` trên Colab là "cluster"; pseudo-distributed phải gọi đúng là "pseudo-distributed single-node".
- Không đặt `/content/hdfs`, `spark.local.dir`, `mongod --dbpath` trên Drive.
- Không claim `paper_replication` khi chỉ là `method_informed_implementation`.
- Không trộn Track A (tái lập paper) với Track B (thí nghiệm dự án) trong cùng một bảng.

---

## 11. CÂU HỎI CẦN CHỐT

1. Colab **free** hay **Pro/Pro+**? (free 12,7 GB RAM ⇒ không chạy lại ItemKNN/SASRec, chỉ đọc canonical từ Drive)
2. A2 cần **báo cáo + demo prototype**, hay còn **slide bảo vệ** riêng?
3. **Hạn nộp / ngày báo cáo A2**?
4. Giảng viên chấm bằng **link Colab notebook** hay **file `.ipynb` nộp kèm** hay **demo trực tiếp**? (quyết định có cần xuất HTML/PDF của notebook)
5. Giảng viên chấp nhận **Hadoop pseudo-distributed** (không có cluster thật trên Colab) và **MapReduce Java** chứ?
6. Được phép thêm `notebooks/colab/` + `configs/paths.py` vào repo (không đụng code nghiên cứu) chứ?
