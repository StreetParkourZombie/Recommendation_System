# Big Data — Plan triển khai báo cáo từ project PPNCKH hiện có

Trạng thái: lập plan. Chưa soạn thân báo cáo Big Data.

## 1. Mục tiêu

Chuyển trọng tâm project `Recomendation_System` từ **đo lường/đánh giá** (PPNCKH) sang **kiến trúc dữ liệu lớn + triển khai Spark/R** (Big Data), nhưng tái dùng dataset, pipeline, baseline, artifact đã có. Không viết lại project từ đầu.

Báo cáo Big Data gồm C1--C5 theo `docs/Project/Main/Big_Data/report/Big_Data/figures/Report_Guide.png` (tham chiếu cũ; file không còn trong repo), TLTK IEEE 5 bài + Harper & Konstan, phụ lục cấu hình/lệnh chạy/hash/output R.

**Điều chỉnh quan trọng:** giảng viên môn Big Data quan tâm kiến trúc, không chỉ "chạy được" hay điểm F1/NDCG. Báo cáo phải trình bày được phát hiện lỗi, retry, replica, lineage, checkpoint/journal, xử lý ngoại lệ dữ liệu và bằng chứng phục hồi. Plan này bổ sung các hạng mục đó vào A2/A3/A4 và thêm A7, kèm request-path simulation tối thiểu theo bài giảng HDFS (client → metadata → DataNode/replica).

## 2. Ranh giới và nguyên tắc cứng

- Giữ nguyên code, số liệu canonical, protocol PPNCKH. Big Data chỉ đổi góc trình bày.
- Chỉ mô phỏng kiến trúc P10 trên Colab. Không viết "cụm 3 node", `HDFS RF=3`, `fault tolerance`, `sub-linear scalability` cho project; đó là số/kết quả của P10.
- HDFS/YARN được thay bằng thư mục Google Drive đã mount (`/content/drive/MyDrive/Colab Notebooks/Big Data/...`) và chỉ copy sang `/content/hdfs/...` khi cần chạy; Pig/Hive/Mahout/Flask được thay bằng Spark SQL và cell notebook. Phải ghi câu: *"Mô phỏng kiến trúc Goyal 2026 trên Colab; không đo scalability cụm thật."*
- Khi mô phỏng replica: gọi là **replica logic trên local filesystem**, không gọi là HDFS replica thật, không gán RF=3 cho project. Bảng replica phải có cột `vai trò logic / node giả lập / rack giả lập / đường dẫn / hash` và câu "giả lập bằng file, không có DataNode thật".
- R bắt buộc. Chưa có output `analysis.R` thật trên máy local; chỉ ghi là đã chạy sau khi `Rscript analysis.R` trên Colab có file output.
- Tách artifact theo hai môn: notebook/script/analysis.R của Big Data đặt dưới `notebooks/Big_Data/colab/` và `scripts/Big_Data/`; của PPNCKH giữ dưới `notebooks/Research_Methods/` và `scripts/Research_Methods/`. Không trộn file chạy của hai môn.
- Notebook Big Data phải sinh từ script generator trong `scripts/Big_Data/`, theo mẫu `scripts/Research_Methods/generate_notebook_00.py` ... `generate_notebook_13.py` (mỗi notebook có generator riêng, source là sự thật, file `.ipynb` là output). Không sửa trực tiếp `.ipynb` rồi quên generator.
- Không chụp ảnh bản quyền từ P8/P10. Sơ đồ phải vẽ lại bằng SVG/LaTeX của đề tài.
- TLTK Big Data đúng 5 bài: **P3, P8, P10, P11, P14**. P9/P12/P13 chỉ dự phòng; P2/P4--P7 chỉ là nền.
- P14 gọi đúng là *reproducibility paper*, không gọi "full paper"; RecSys xếp theo **ICORE2026 A / CORE2023 A / CORE2021 A**, không viết "CORE2025 A", không gán SCImago Q1 cho hội nghị.
- P10 code "available on request"; không viết "open-source". P8 file là author copy arXiv; trích DOI IEEE Access bản xuất bản.
- Số project lấy từ `docs/Project/Main/Research_Methods/Metrics.md` đường **C/D/E-fix**, run canonical `20261126_134605_09_compare_and_reversal_6b0b99be`. Không trích đường A lịch sử.
- Không gộp wall-clock GPU (`SASRec + CE`) với CPU vào cùng bảng so sánh chi phí rồi kết luận "đắt hơn bao nhiêu lần".
- Không viết "ALS đã xử lý popularity bias". `longtail_coverage = 0` ở cả 3 split là số đo thật.
- Không làm ma trận nhiều seed; project đã chốt 1 seed 42.
- Không nhận đã xử lý lỗi/replica khi chưa có artifact fault-injection. Chỉ viết "thiết kế" hoặc "đã mô phỏng" tương ứng bằng chứng.
- Không commit. Báo danh sách file đã đổi để người dùng tự review.

## 3. Nguồn đối chiếu

| Nguồn                                                                                                                        | Vai trò                                                                                                                                                                                                                                        |
| ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `docs/Project/Plans/Big_Data/00_Start_Here.md`                                                                              | Khung C1--C5, sáu bước làm, checklist công nghệ, các điểm đã chốt.                                                                                                                                                                  |
| `docs/Project/Plans/Big_Data/Paper_Comparision.md`                                                                          | Ma trận 5 bài, gap, việc cần làm Phase A/B/C, ngu số.                                                                                                                                                                                     |
| `docs/Project/Plans/Big_Data/Implementation.md`                                                                             | File plan này.                                                                                                                                                                                                                                 |
| `docs/References/Papers/BigData_Architecture/README.md`                                                                     | 5 chuỗi IEEE + Harper & Konstan; map công nghệ → bài.                                                                                                                                                                                      |
| `docs/References/Papers/BigData_Architecture/Exploration/00_README.md`                                                      | Thứ tự đọc phân tích nội bộ; nguyên tắc số.                                                                                                                                                                                          |
| `Exploration/01_Paper_Fit_Assessment.md`                                                                                    | Lý do giữ P3/P8/P10/P11/P14, P9 xuống dự phòng.                                                                                                                                                                                            |
| `Exploration/02_Architecture_Extraction.md`                                                                                 | Bóc tầng P10 → Colab; sơ đồ mermaid 6 tầng; P3/P14/P11.                                                                                                                                                                                  |
| `Exploration/03_Gap_and_Contribution_Map.md`                                                                                | Known/Critical Gap/Proposed; câu cấm.                                                                                                                                                                                                         |
| `Exploration/04_Improvement_Backlog.md`                                                                                     | A1--A7, B1--B4; A2 đã `xong`, A7 là hạng mục mới `chưa`; thứ tự A2→A3→A4→A5→A6→A7.                                                                                                                                            |
| `Exploration/05_Source_Verification.md`                                                                                     | sha256 13/13 PDF, repo GitHub, Crossref, caveat nguồn.                                                                                                                                                                                         |
| `Exploration/06_Venue_Reputation_CORE_SCImago.md`                                                                           | CORE/ICORE vs SCImago; cách trình bày an toàn.                                                                                                                                                                                              |
| `Exploration/07_RePlay_Replacement.md`                                                                                      | Bằng chứng đổi P9 → P14, phương án dự phòng.                                                                                                                                                                                          |
| `docs/Project/Main/Research_Methods/Metrics.md`                                                                             | Số thật của project, run canonical, C/D/E-fix.                                                                                                                                                                                               |
| `docs/Project/Plans/Big_Data/colab_simulated_pipeline.ipynb` → `notebooks/Big_Data/colab/colab_simulated_pipeline.ipynb` | 22 cell, HDFS giả lập → Spark ALS/MostPopular → `metrics.json`. File hiện còn ở `docs/Project/Plans/Big_Data`; cần dời vào thư mục Colab và tạo generator `scripts/Big_Data/generate_notebook_colab_simulated_pipeline.py`. |
| `scripts/Research_Methods/generate_notebook_00.py` ... `generate_notebook_13.py`                                          | Mẫu generator 14 notebook PPNCKH; dùng làm chuẩn để tạo generator Big Data.                                                                                                                                                              |
| `notebooks/Research_Methods/`, `scripts/Research_Methods/`                                                                | Artifact PPNCKH; giữ nguyên trong phần riêng.                                                                                                                                                                                               |

Bố cục thư mục bắt buộc:

```text
notebooks/
├── Big_Data/
│   └── colab/                    # đích cần tạo; upload Colab từ đây
│       └── colab_simulated_pipeline.ipynb   # dời từ docs/Project/Plans/Big_Data
└── Research_Methods/              # notebook PPNCKH; không đụng khi làm Big Data

scripts/
├── Big_Data/
│   ├── generate_notebook_colab_simulated_pipeline.py
│   └── generate_bigdata_figures.py
└── Research_Methods/
    ├── generate_notebook_00.py ... generate_notebook_13.py
    └── 00_download_and_prepare.py ... 20_gpu_cost_benchmark.py
```

Quy ước sinh notebook: generator tự tạo thư mục đích, ghi JSON notebook, không đọc file `.ipynb` cũ; mỗi thay đổi cell phải sửa generator rồi chạy lại; kiểm tra output bằng `json.load` và số cell.
| `docs/Project/Plans/Big_Data/analysis.R` | Wilcoxon cặp + Spearman + ggplot2; chờ chạy thật. |
| `docs/Project/Main/Big_Data/report/Big_Data/figures/Report_Guide.png` (tham chiếu cũ; file không còn trong repo) | Khung chương báo cáo. |
| `docs/References/HUFLIT/Big Data/Master_Degree/1.Itroduction_VTHT.pdf` | Reliability, high fault tolerance, RDD chịu lỗi. |
| `docs/References/HUFLIT/Big Data/Master_Degree/2.BasicHadoop_VTHT.pdf` | NameNode/DataNode/Secondary NameNode; JobTracker retry; TaskTracker reschedule. |
| `docs/References/HUFLIT/Big Data/Master_Degree/3.MapReduce_VTHT_part1_HV.pdf` | Task stuck/crashed bị kill và chạy lại; node deterministic, không side effect; speculative copy. |
| `docs/References/HUFLIT/Big Data/Master_Degree/3.MapReduce_VTHT_part2.pdf` | Framework lo scheduling và recovery khi node fail. |
| `docs/References/HUFLIT/Big Data/Master_Degree/4.HDFS_SYSTEM ANALYSIS_VTHT.pdf` | Heartbeat, block report, journal/checkpoint, BackupNode, rack awareness, balancer. |
| `docs/References/HUFLIT/Big Data/Master_Degree/5.Spark.pdf` | Driver/Cluster Manager/Executor; SparkContext chia stage/task; fault tolerance qua lineage. |
| `docs/References/HUFLIT/Big Data/Master_Degree/5.JSoninHadoop.pdf`, `5_PigLatin.pdf` | Replicate block để chịu lỗi; Pig ghi ra HDFS và replicate. |

Bài giảng HUFLIT là căn cứ yêu cầu môn, không đưa vào TLTK IEEE của báo cáo.

## 4. Cấu trúc báo cáo và nội dung cần điền

| Chương                      | Nội dung                                                                                                                                                                              | Bài ăn khớp                                                     | Deliverable                                                                                                                                          |
| ----------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| C1 Tổng quan                 | 1.1 giới thiệu; 1.2 công việc; 1.3 giới hạn/phạm vi; 1.4 phương pháp (xử lý dữ liệu, pipeline, mô hình, chịu lỗi); 1.5 bố cục                                      | P8 §2.5; bài giảng Introduction                                 | Draft C1, có câu "mô phỏng Colab".                                                                                                               |
| C2 Cơ sở lý thuyết        | 2.1 giới thiệu chung; 2.2 nghiên cứu/ứng dụng; 2.3 vấn đề đề tài                                                                                                           | P8 Fig.5--8; P10 §1; bài giảng Hadoop/HDFS/Spark                | Draft C2; phân biệt sparse/scalable/diverse và fault tolerance.                                                                                   |
| C3 Phương pháp/Phân tích | 3.1 pipeline + sơ đồ riêng có replica/failure path; 3.1b request-path simulation (client → metadata → DataNode logic); 3.2 mô hình; 3.3 đánh giá + Spark/R + retry/lineage | P10 Fig.1, P14 split, P3 Spark+R; bài giảng MapReduce/HDFS/Spark | SVG/LaTeX sơ đồ; bảng map NameNode/DataNode/SNN; bảng replica logic; bảng lỗi; đoạn R.                                                      |
| C4 Thực nghiệm              | 4.1 kết quả; 4.2 chi phí/thời gian; 4.3 mô phỏng kiến trúc + fault injection; 4.3b demo request-path; 4.3c Drive persistence + checkpoint/resume; 4.4 so sánh                 | P11 số đối chiếu; P10 kiến trúc                              | Bảng số C/D/E-fix; output notebook/R; log fault injection; `request_log.csv`; run manifest trên Drive.                                          |
| C5 Kết luận                 | 5.1 kết luận; 5.2 hướng mở rộng                                                                                                                                                  | P10 production; P9 dự phòng                                      | Draft C5; không hứa cụm thật/API thật.                                                                                                          |
| TLTK                          | 5 bài [1]--[5] + Harper & Konstan                                                                                                                                                     | `README.md` §2                                                  | Dán 5 chuỗi IEEE [1]--[5] + citation Harper riêng; không đánh số [6].                                                                         |
| Phụ lục                     | cấu hình giả lập, lệnh chạy, manifest hash, script/output R, fault-injection log, request log,Drive tree                                                                         | `05_Source_Verification.md`, bài giảng HUFLIT                  | `wilcoxon_summary.csv`, `ndcg_by_split.png`, `fault_injection_log.csv`, `replica_manifest.json`, `request_log.csv`, `run_manifest.json`. |

## 5. Sơ đồ kiến trúc riêng (A2)

Vẽ lại, không chụp ảnh. Luồng tối thiểu phải có **đường điều khiển/lỗi**, không chỉ luồng dữ liệu:

```mermaid
flowchart LR
  A[GroupLens ratings.csv ml-25m] --> B[Ingest /content/hdfs/raw]
  B --> C[Validate schema null duplicate range]
  C --> D[Curated Parquet primary plus replica logic]
  D --> E[Gold 3 split random temporal LOO]
  E --> F[Spark SQL ALS MostPopular]
  F --> G[metrics.csv metrics.json]
  G --> H[R analysis.R Wilcoxon Spearman ggplot2]
  G --> I[Serving simulation cell doc metrics.json]

  D --> D1[Replica manifest path sha256]
  D1 --> D2[If primary missing corrupt read replica log fallback]
  F --> F1[Driver stage task lineage retry]
  F1 --> F2[Stuck task kill relaunch same input]
  A2[Fault injection cell] --> D2
  A2 --> F2
  A2 --> J[fault_injection_log.csv]
```

Ghi chú bắt buộc dưới sơ đồ: mô phỏng P10 trên Colab; HDFS/YARN, Pig/Hive/Mahout, Flask được thay bằng đường dẫn local, Spark SQL và cell notebook; replica/node/rack là **logic giả lập**, không phải DataNode/NameNode thật; không đo scalability cụm thật.

Map P10 → Colab:

| Lớp P10                    | Thay trong project                             | Phần chịu lỗi phải trình bày                                      |
| --------------------------- | ---------------------------------------------- | ----------------------------------------------------------------------- |
| HDFS raw/curated/gold, RF=3 | `/content/hdfs/{raw,curated,gold}` + Parquet | primary/replica logic + `replica_manifest.json`; không RF=3 thật    |
| YARN + cluster 3 node       | `SparkSession.builder.master("local[*]")`    | driver → stage → task; retry task; lineage                            |
| Pig/Hive/Mahout             | Spark SQL/DataFrame                            | schema validation, quarantine row lỗi                                  |
| Spark MLlib ALS + TF-IDF    | `pyspark.ml.recommendation.ALS`              | tham số theo phiên bản Spark; TF-IDF chỉ Phase B1                   |
| Flask REST + monitoring     | cell notebook đọc `metrics.json`           | nếu file metrics thiếu/corrupt thì báo lỗi rõ, không in 200 giả |

## 5b. Bố trí kho lưu trữ trên Google Drive và checkpoint

Drive là nguồn bền; `/content/hdfs/...` chỉ là working copy tốc độ cao, có thể mất khi runtime restart. Dataset có sẵn ở `My Drive/Colab Notebooks/Big Data/movielens-25m/raw` với các tệp từ `D:\recsys_data\raw\ml-25m`; không upload lại nếu đã có.

```text
My Drive/Colab Notebooks/Big Data/
├── imovielens-25m/
│   └── raw/                         # có sẵn; ratings.csv, movies.csv, tags.csv, ...
├── project_recsys/
│   ├── 00_source_manifest.json      # hash kích thước dataset, ngày copy
│   ├── raw/                         # optional: bản sao raw nếu cần freeze
│   ├── curated/                     # parquet sau schema check
│   ├── gold/
│   │   ├── random/
│   │   ├── temporal_global/
│   │   └── leave_one_out/
│   ├── runs/
│   │   └── <run_id>/
│   │       ├── config.json          # seed, split, model, spark version, notebook git hash
│   │       ├── run_manifest.json    # path + sha256 + bytes của mọi artifact
│   │       ├── metrics.csv / metrics.json
│   │       ├── validation_summary.json
│   │       ├── fault_injection_log.csv
│   │       ├── request_log.csv
│   │       ├── replica_manifest.json
│   │       ├── checkpoint.json      # state logic của pipeline, không phải HDFS NN image thật
│   │       ├── journal.ndjson       # append-only events
│   │       └── R/
│   │           ├── wilcoxon_summary.csv
│   │           └── ndcg_by_split.png
│   ├── lib/                         # script .py phụ trợ nếu tách khỏi notebook
│   └── reports/                     # bảng tổng hợp cuối cùng, copy artifact ở runs/
```

Quy ước mount:

```python
from google.colab import drive
drive.mount('/content/drive')
DRIVE = Path('/content/drive/MyDrive/Colab Notebooks/Big Data/project_recsys')
WORK = Path('/content/hdfs')  # raw/curated/gold scratch
```

Nguyên tắc ghi:

- Mọi file sinh ra trong `runs/<run_id>/` là immutable. Chạy lại → run id mới; không ghi đè run cũ.
- `run_manifest.json` được ghi cuối cùng; nếu thiếu thì run đó coi là chưa hoàn tất.
- `journal.ndjson` ghi append-only: `start`, `read_dataset`, `split_done`, `metrics_done`, `fault_injected`, `request_served`, `checkpoint_written`, `finished`.
- `checkpoint.json` lưu state tối thiểu để resume: `run_id`, `stage`, `input_sha256`, `split`, `model`, `last_success_step`, `artifact_paths`.
- Resume logic: đọc `checkpoint.json`; nếu `stage=metrics_done` thì bỏ qua bước tính lại, chỉ re-export; nếu artifact thiếu/hash lệch thì dừng, không tự sửa số.
- Replica logic trên Drive: `replica_manifest.json` ghi primary + replica path + sha256; fault injection đổi tên/corrupt bản primary trong **run mới**, không đụng dataset gốc `movielens-25m/raw`.
- Checkpoint/journal ở đây là mô phỏng cơ chế NameNode theo bài giảng, không phải checkpoint HDFS thật; secondary NameNode không được gọi là failover tự động.
- Dùng `resume_from=<run_id>` trong notebook để nối tiếp sau runtime restart; nếu Drive chưa mount thì dừng với thông báo rõ.

## 6. Yêu cầu kiến trúc theo bài giảng HUFLIT

| Khái niệm bài giảng                                                                                                          | Nguồn                                                          | Cách thể hiện trong báo cáo/project                                                                                                                                                        |
| -------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Reliability: vẫn chạy khi vài máy hỏng; Hadoop xử lý lỗi node                                                            | `1.Itroduction_VTHT.pdf`                                      | C2/C3: phân biệt thiết kế chịu lỗi của Hadoop với mô phỏng Colab của project.                                                                                                        |
| NameNode quản trị namespace, block IDs, trạng thái live/dead DataNode                                                        | `2.BasicHadoop_VTHT.pdf`                                      | Sơ đồ có control plane; bảng trạng thái replica logic.                                                                                                                                   |
| DataNode lưu block; block được replicate để chịu lỗi                                                                     | `2.BasicHadoop_VTHT.pdf`                                      | `replica_manifest.json` với 3 bản logic, nêu rõ không phải HDFS thật.                                                                                                                  |
| Secondary NameNode giám sát trạng thái cụm                                                                                  | `2.BasicHadoop_VTHT.pdf`                                      | C3: giải thích SNN không phải failover tự động; dự án mô phỏng checkpoint/journal ở mức file.                                                                                      |
| JobTracker retry task tới giới hạn; TaskTracker mất liên lạc thì task được xếp lại                                   | `2.BasicHadoop_VTHT.pdf`                                      | Bảng retry policy: lỗi thoáng qua → retry có giới hạn; lỗi dữ liệu → không retry mù quáng.                                                                                        |
| Task không báo progress/crash thì bị kill và chạy lại với input cũ; node phải deterministic, không side effect        | `3.MapReduce_VTHT_part1_HV.pdf`                               | C3.3 + A7: ghi seed 42, input bất biến, cell chạy lại không ghi đè artifact cũ.                                                                                                         |
| Task cuối chạy chậm có thể khởi tạo bản thứ hai; bản xong trước thắng, bản kia bị kill                            | `3.MapReduce_VTHT_part1_HV.pdf`                               | C3: mô tả speculative execution như cơ chế của bài giảng; không nói project đã đo nếu chưa bật.                                                                                 |
| Framework lo scheduling và recovery khi node fail                                                                               | `3.MapReduce_VTHT_part2.pdf`                                  | C2: đối chiếu MapReduce với Spark; Spark dùng lineage thay vì chỉ dựng lại job.                                                                                                        |
| Heartbeat + block report (block id, generation stamp, length)                                                                    | `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf`                             | Phụ lục: mô phỏng "heartbeat log" và block-report tương đương bằng manifest hash/kích thước.                                                                                      |
| DataNode chết → NameNode lệnh replicate block sang node khác                                                                 | `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf`                             | A7 fault injection: xóa/corrupt bản primary, loader đọc replica, ghi log.                                                                                                                   |
| NameNode chết → journal + checkpoint; restart replay journal; CheckpointNode gộp checkpoint; BackupNode giữ image đồng bộ | `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf`                             | C3: bảng khôi phục metadata; mô phỏng `checkpoint.json` + `journal.ndjson` trong notebook.                                                                                             |
| Rack awareness: không quá 1 replica/DataNode, không quá 2 replica/rack nếu đủ rack                                        | `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf`                             | `replica_manifest.json`: node A/rack-1, node B/rack-1, node C/rack-2; nhấn mạnh là logic.                                                                                                  |
| Snapshot để giảm hư hại khi upgrade                                                                                         | `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf`                             | Phụ lục: ghi run id + snapshot artifact trước khi đổi notebook/protocol.                                                                                                                  |
| Spark Driver/Cluster Manager/Executor/Worker; SparkContext chia stage/task                                                       | `5.Spark.pdf`                                                 | C3.2: sơ đồ điều khiển Spark bên cạnh luồng dữ liệu.                                                                                                                                 |
| RDD lineage chịu lỗi                                                                                                           | `5.Spark.pdf`                                                 | C3.3: giải thích tại sao retry task không cần copy dataset; đối chiếu với checkpoint của HDFS.                                                                                        |
| HDFS replicate block; Pig ghi HDFS và replicate                                                                                 | `5.JSoninHadoop.pdf`, `5_PigLatin.pdf`                      | C2/C3: trích dẫn cơ chế, không nhận làm của project.                                                                                                                                    |
| Client gửi request → NameNode trả metadata/block location → client đọc block trực tiếp từ DataNode                      | `2.BasicHadoop_VTHT.pdf`, `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf` | C3.1b/C4.3b: mô phỏng bằng cell notebook. `replica_manifest.json` đóng vai trò metadata logic; thư mục local đóng vai trò DataNode logic. Không gọi là NameNode/DataNode thật. |
| Secondary NameNode giám sát/checkpoint, không phải failover tự động                                                       | `2.BasicHadoop_VTHT.pdf`, `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf` | C3.1: map sang `checkpoint.json` + `journal.ndjson`; nói rõ đây là mô phỏng trạng thái, không khôi phục master thật.                                                           |

## 7. Ma trận lỗi và xử lý (bắt buộc trong C3/C4)

| Lỗi                                                     | Phát hiện                             | Xử lý                                                                                         | Bằng chứng                                | Trạng thái                          |
| -------------------------------------------------------- | --------------------------------------- | ----------------------------------------------------------------------------------------------- | ------------------------------------------- | ------------------------------------- |
| Thiếu/corrupt `ratings.csv`                           | kiểm tra tồn tại + sha256 ở ingest  | dừng sớm, báo tên tệp/hash kỳ vọng; không retry mù                                     | `manifest.json`                           | cần thêm cell kiểm tra             |
| Dòng malformed/null `userId,movieId,rating,timestamp` | schema check Spark                      | quarantine vào `/content/hdfs/quarantine/`, đếm số dòng loại                            | `validation_summary.json`                 | cần thêm                            |
| Trùng khóa hoặc timestamp tie ở LOO                  | đếm nhóm tie/time                    | notebook Big Data đã có secondary sort `movieId asc`, khớp PPNCKH `src/audit/splits.py` | bảng giới hạn C3/C4; artifact cần thêm | ✅ khớp canonical sau secondary sort |
| ALS sai tham số theo Spark 4.x                          | exception khi tạo estimator            | auto-detect version, dùng `userCol` thay `userIdCol`                                       | ghi chú trong `00_Start_Here.md`         | đã fix trong notebook               |
| Join trùng cột `rel` → `AMBIGUOUS_REFERENCE`      | exception AnalysisException             | select rõ `rel.select("userId")`                                                             | ghi chú trong `00_Start_Here.md`         | đã fix trong notebook               |
| Replica primary mất/corrupt                             | so hash với `replica_manifest.json`  | đọc replica tiếp theo, ghi fallback                                                          | `fault_injection_log.csv`                 | cần thêm A7                         |
| Task chậm/stuck/crash                                   | không báo progress hoặc executor die | kill + relaunch cùng input; seed cố định; artifact cũ không bị ghi đè                  | log retry mô phỏng                        | cần mô tả + A7                     |
| Metadata/checkpoint hỏng                                | journal không replay được           | dừng, báo checkpoint cuối hợp lệ; không tự sửa số                                      | `checkpoint.json`, `journal.ndjson`     | cần thêm mô phỏng                 |
| R chưa cài hoặc `Rscript` lỗi                      | `command not found`/nonzero exit      | ghi rõ chưa có output; cài `r-base r-cran-ggplot2` trên Colab                            | log Colab                                   | chưa chạy thật                     |
| Ghi output dở (`metrics.csv` thiếu hàng)            | đếm 3 split × 2 model                | ghi lại run id khác, không dùng file dở                                                    | `metrics.csv` row count                   | cần thêm kiểm tra                  |
| Metric khác implementation                              | đối soát định nghĩa NDCG/Hit      | báo lệch nếu cross-check; không dùng số mới chưa đo                                    | bảng đối chiếu                          | Phase C/môn sau                      |

Quy tắc retry: chỉ retry lỗi thoáng qua (I/O tạm, task die, executor loss). Không retry lỗi dữ liệu, lỗi schema, lỗi tham số ALS, lỗi metric không khớp. Mỗi retry phải có `attempt`, `error_type`, `action`, `artifact_before`, `artifact_after`.

## 7b. Request-path simulation tối thiểu (A7d)

Mục tiêu: chứng minh pipeline có đường đi từ request đến dữ liệu, không chỉ chạy batch. Đây là phần **mô phỏng trong notebook**, không phải API production. Giữ trong A7; không tạo gap hay đóng góp mới; không đổi Known/Critical Gap/Proposed.

Map bài giảng → project:

| Bài giảng                   | Vai trò trong project                                                | Giới hạn bắt buộc                                                                                 |
| ----------------------------- | --------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Client gửi request           | cell notebook gọi hàm `get_metrics()`                             | Không gọi HTTP thật, không Flask; nếu in `GET /metrics -> 200 OK` thì ghi rõ là mô phỏng. |
| NameNode/metadata             | `replica_manifest.json`: path logic → danh sách bản logic        | Không có NameNode daemon; không `RF=3` thật.                                                    |
| DataNode/block                | thư mục local `/content/hdfs/raw/curated/gold` + file Parquet/CSV | Không DataNode thật; không heartbeat thật.                                                        |
| Secondary NameNode/checkpoint | `checkpoint.json` + `journal.ndjson`                              | Không failover tự động.                                                                           |
| Replica fallback              | nếu primary corrupt thì đọc replica theo manifest                 | Ghi `fault_injection_log.csv`; không đổi số canonical.                                          |

Kịch bản bắt buộc:

1. `GET /metrics`: trả nội dung `metrics.json` dạng JSON + `status=OK`; ghi một dòng `request_log.csv`.
2. `GET /metrics?broken=primary`: đọc replica theo manifest, trả JSON + `fallback=true`; ghi log fallback.
3. `GET /metrics?missing=all`: trả lỗi rõ `NOT_FOUND`, không in 200 giả; ghi log lỗi.
4. Mỗi dòng `request_log.csv`: `request`, `route`, `source`, `status`, `fallback`, `timestamp`.

Câu cấm bổ sung: "HDFS client thật", "NameNode trực tiếp đọc block", "API production", "latency P99 đã đo". Xem thêm §9.

## 8. Số liệu được phép dùng

Từ `Metrics.md` đường C/D/E-fix và artifact đã kiểm chứng:

- Dataset: `25.000.095` tương tác, `162.541` người dùng, `59.047` phim; khoảng `1995-01-09` đến `2019-11-21`.
- Split: random / temporal / LOO; seed `42`; `local[4]`; 1 seed.
- Rò rỉ: `temporal_violation_user = 98,9158%` (random); `0%` (LOO theo định nghĩa tương đối); toàn cục `99,9988%` (LOO).
- Hệ quả đổi split: `unseen_item_pct = 8,7595%` (temporal); cold-start user `4.235.246` dòng; eval user `158.626 / 6.214 / 95.977`.
- NDCG@10 ALS: `0,2581 / 0,1332 / 0,0469` theo random / temporal / LOO.
- Tỷ lệ mẫu: `25,5 / 1,65 / 15,4`, ngưỡng `1,2`.
- Bias/coverage: `bias_ratio` Pop `101--165×`, ALS `11--12×`; Gini `0,97--0,9998`; `longtail_coverage = 0` ở cả 3 split.
- Kiểm định: Friedman `p≈0`; Nemenyi chỉ Random khác có nghĩa với ba mô hình kia.
- Chi phí: ALS fit `35--39 s/split` (CPU); `SASRec + CE >1000 s/split` (GPU, tách riêng).

Số của bài chỉ trích từ PDF đã lưu trong manifest: P10 `RMSE ≈ 0,94`, `P@10 ≈ 0,74`, cụm 3 node, RF=3; P3 `19%`/`35,3%` nhanh hơn, `~25%` tốt hơn; P11 trend RMSE/P/R/F1/time. Đây là số của bài, không ghi vào bảng kết quả project.

## 9. Số liệu và câu cấm

Không dùng `0,2584`, `0,0474`, `0,1364`, `158.688`, `6.219`, `96.003`, `0,0163`, `0,0188`, `0,0067`, `3+ seed`, `96,1%`. Dùng `158.626 / 6.214 / 95.977` thay cho tỷ lệ co tập.

Không viết:

- "cụm 3 node", "HDFS RF=3", "fault tolerance", "sub-linear scalability" cho project. Nếu mô tả cơ chế bài giảng, phải nói đó là của Hadoop/P10.
- "replica thật", "đã chạy speculative execution", "đã khôi phục NameNode" khi chỉ có mô phỏng cell notebook.
- "R đã chạy/output có sẵn" trước khi có file output thật.
- "ALS đã xử lý popularity bias".
- "GPU đắt hơn CPU 5×" từ bảng trộn thiết bị.
- "P10 open-source", "P14 full paper", "CORE2025 A", "RecSys SCImago Q1".
- "RePlay là TLTK Big Data".
- "HDFS client thật", "API production", "latency P99 đã đo" cho request-path simulation.

## 10. Phase A — bắt buộc để nộp Big Data

Thứ tự: A1 → A2 → A3 → A4 → A5 → A6 → A7.

| ID | Việc                                                                                       | Deliverable                                                                                                                                                                                           | Tiêu chí xong                                                                                                                                                                                                                                                                                                                        |
| -- | ------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A1 | Dán 5 chuỗi IEEE [1]--[5] + citation Harper & Konstan từ `README.md` §2 vào TLTK     | mục TLTK                                                                                                                                                                                             | Đúng [1]--[5] + citation riêng, không đánh số [6]; P9/P12/P13 không xuất hiện; P2/P4--P7 không xuất hiện.                                                                                                                                                                                                                 |
| A2 | Vẽ sơ đồ kiến trúc riêng có luồng dữ liệu + control plane + replica/failure path | HTML/SVG/PNG trong `docs/Project/Main/Big_Data/report/Big_Data/figures/`                                                                                                                            | 6 tầng; có câu "mô phỏng Colab"; có node retry/replica/fault injection; không ảnh bản quyền.                                                                                                                                                                                                                                 |
| A3 | Chạy `notebooks/Big_Data/colab/colab_simulated_pipeline.ipynb` Run all                   | `metrics.csv`, `metrics.json`, `run_manifest.json`, `checkpoint.json`, `journal.ndjson` trong `runs/<run_id>/`                                                                            | 3 split × 2 model; không lỗi ALS `userIdCol`/`userCol`, không `AMBIGUOUS_REFERENCE`; phải mount Drive trước, working copy `/content/hdfs`, artifact bền ghi Drive; kiểm tra LOO có secondary sort `movieId asc`.                                                                                                   |
| A4 | Chạy R thật trên Colab                                                                   | `wilcoxon_summary.csv`, `ndcg_by_split.png` trong phụ lục                                                                                                                                       | Có lệnh cài R và `Rscript analysis.R`; output thật, không phải đoạn mẫu.                                                                                                                                                                                                                                                   |
| A5 | Rà soát câu chữ theo §9 và `03_Gap_and_Contribution_Map.md` §4                     | checklist trong plan/báo cáo                                                                                                                                                                        | Không còn câu cấm; mọi nhận định về project có số hoặc artifact.                                                                                                                                                                                                                                                           |
| A6 | Truy vết số                                                                               | bảng nguồn số trong phụ lục + `run_manifest.json`                                                                                                                                              | Mỗi số có run id/manifest; không trích đường A; P10/P11 số được ghi là của bài.                                                                                                                                                                                                                                         |
| A7 | Bổ sung mô phỏng chịu lỗi/replica/exception + request-path simulation                  | `replica_manifest.json`, `fault_injection_log.csv`, `validation_summary.json`, `checkpoint.json`, `journal.ndjson`, `request_log.csv`, đoạn C3/C4 tương ứng trong `runs/<run_id>/` | Có ít nhất 3 tình huống lỗi: replicate logic fallback, task retry/stuck, dữ liệu malformed/quarantine; có 3 request: OK, primary broken fallback, missing/all error. Mọi tình huống có detection → action → artifact. Mọi request có `request_log.csv`. Không gọi là HDFS/API thật; không đụng dataset gốc. |

## 11. Phase B — cải tiến nếu còn thời gian

| ID | Việc                                                                              | Deliverable                                                | Tiêu chí xong                                                                   |
| -- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------- | --------------------------------------------------------------------------------- |
| B1 | TF-IDF fallback từ `genres`/`tags` cho item chưa có factor (P10 §4.1, P12) | cell/notebook mới                                         | Chạy cùng 3 split; báo là model mới; không ghi đè số canonical.          |
| B2 | Re-rank đa dạng MMR/ε-greedy (P8 diversity, P10 novelty)                        | bảng coverage mới                                        | Đo lại `longtail_coverage`; kèm Wilcoxon; không nói "đã xử lý bias".   |
| B3 | Đo chi phí cùng thiết bị                                                      | `reports/gpu_cost_benchmark.json` hoặc bảng CPU riêng | 5 model cùng GPU hoặc cùng CPU; không trộn; không so trực tiếp hai nhóm. |

B4 (`ColdUserRandomSplitter`/`NewUsersSplitter`) để môn Hệ thống gợi ý, không làm trong Big Data lần này.

## 12. Phase C — chỉ sang môn Hệ thống gợi ý

C1 RePlay đối soát metric; C2 Kamae Spark→Keras; C3 Flask REST + monitoring thật, đo latency riêng; C4 NLP từ `movies.csv`/`tags.csv` + Optuna; C5 convergent validity offline↔online. Không mở Phase C trong báo cáo Big Data này.

## 13. Quy trình kiểm tra

1. Kiểm tra input: `ratings.csv` tại `D:/recsys_data/raw/ml-25m/ratings.csv` đọc được; Spark local chạy; chạy `python scripts/Big_Data/generate_notebook_colab_simulated_pipeline.py` rồi mở `notebooks/Big_Data/colab/colab_simulated_pipeline.ipynb`; smoke-test 100.001 dòng đã từng đạt 2.562 dòng metrics.
2. Sau A3: kiểm tra `metrics.csv` có 3 split × 2 model; nếu lỗi kwargs hoặc cột `rel` trùng, dùng bản fix đã ghi trong `00_Start_Here.md`.
3. Sau A4: kiểm tra file output R tồn tại và được dán vào phụ lục.
4. Sau A7: mở `fault_injection_log.csv` và `request_log.csv` trong run mới; kiểm tra cột lỗi/phát hiện/hành động/artifact trước-sau và cột request/route/source/status/fallback; kiểm tra pipeline vẫn ra `metrics.csv` hợp lệ sau fallback; kiểm tra `run_manifest.json` có mọi artifact.
5. Grep báo cáo: không còn chuỗi cấm ở §9; không còn `Nội dung của phần này`, instruction text.
6. Kiểm tra TLTK: đúng [1]--[5] + citation Harper & Konstan riêng theo `README.md` §2, không có [6].
7. Kiểm tra sơ đồ: vẽ lại; có câu mô phỏng; có replica/retry/failure path; không ảnh chụp bản quyền.
8. Kiểm tra từng số: run id/manifest hoặc PDF manifest; nếu là số của bài thì ghi tên bài ngay cạnh.
9. `git diff --check` cho các file đã sửa; báo `DIFF`.

## 14. Tiêu chí nghiệm thu

- C1--C5 đủ nội dung theo `Report_Guide.png` (tham chiếu cũ; file không còn trong repo); TLTK IEEE 5 bài [1]--[5] + Harper citation riêng; phụ lục có output R, lệnh chạy, hash, fault-injection log.
- Có sơ đồ kiến trúc riêng 6 tầng, kèm control plane, replica logic, retry/lineage và câu giới hạn Colab.
- Spark + R đều có artifact thật: `metrics.csv/json` từ notebook Big Data, `wilcoxon_summary.csv` + PNG từ R; generator notebook Big Data nằm riêng trong `scripts/Big_Data/`, generator PPNCKH giữ nguyên trong `scripts/Research_Methods/`.
- Có tối thiểu 3 tình huống lỗi được mô phỏng và ghi artifact; có 3 request được ghi log; không viết "đã chịu lỗi" hay "API thật" khi mới chỉ thiết kế/mô phỏng.
- Số project chỉ C/D/E-fix; không dính đường A; không câu cấm §9.
- Không nhận số scalability/fault tolerance của P10/P11/P3 làm của project.
- P14 đúng nhóm reproducibility, RecSys đúng ICORE2026 A; P9/P12/P13 ở dự phòng.
- Có Drive tree đúng §5b; dataset gốc không bị ghi đè; mỗi run có `run_manifest.json`, `checkpoint.json`, `journal.ndjson`; resume chạy được sau restart.
- `git diff --check` sạch; không commit.

## 15. Lệnh kiểm tra nhanh

```powershell
Set-Location 'd:\Master Exers\Big Data\Recomendation_System'
Select-String -Path 'docs/Project/Main/Big_Data/report/Big_Data/**/*.tex' -Pattern '0,2584|0,0474|96,1%|cụm 3 node|RF=3|open-source|CORE2025 A|RePlay' -Recurse
git diff --check -- 'docs/Project/Plans/Big_Data/Implementation.md'
"DIFF=$LASTEXITCODE"
```

## 16. Sơ đồ đã tạo theo diagram-design

- `docs/Project/Main/Big_Data/report/Big_Data/figures/bigdata_architecture_overview.html/.svg/.png`: luồng dữ liệu 6 tầng từ GroupLens → R/serving simulation.
- `docs/Project/Main/Big_Data/report/Big_Data/figures/bigdata_architecture_faults.html/.svg/.png`: replica logic, schema check/quarantine, lineage retry, checkpoint/journal, fault-injection log.
- Cả hai dùng diagram-design skill; preset `slide-16x9`, phong cách default; self_check và verify_geometry đều `0 finding`.
- Khi chèn vào LaTeX/báo cáo, dùng PNG; giữ HTML làm nguồn chỉnh sửa.
- Nguồn sinh: `scripts/Big_Data/generate_bigdata_figures.py`; chạy `python scripts/Big_Data/generate_bigdata_figures.py` để tạo lại HTML → SVG/PNG và tự chạy self_check/verify_geometry.
