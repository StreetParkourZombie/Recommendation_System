# Big Data — Synthesis Matrix cho project PPNCKH

> Trạng thái: cập nhật 2026-12-14. File này thay bản cũ được copy từ project khác.
> Mục đích: đối chiếu nhanh bài báo / bài giảng ↔ project ↔ plan triển khai, để update `docs/Project/Plans/Big_Data/Implementation.md` và báo cáo Big Data.
> Nguyên tắc số: số project dùng đường **C/D/E-fix** từ `docs/Project/Main/Research_Methods/Metrics.md`, không dùng đường A lịch sử. Số bài là số công bố, khác dataset/protocol, chỉ dùng để định vị.
> Phạm vi TLTK Big Data: **P3, P8, P10, P11, P14 + Harper & Konstan**. P9/P12/P13 là dự phòng; P2/P4--P7 chỉ là nền. Bài giảng HUFLIT là yêu cầu môn, không đưa TLTK.

## 1. Ma trận bài báo ↔ project

| Mã / nguồn | Vai trò Big Data | Kiến trúc / phương pháp trong bài | Bằng chứng công bố | Project hiện có | Khoảng trống / không được nhận | Việc trong plan | Trạng thái |
|---|---|---|---|---|---|---|---|
| **P8** Xia 2024, IEEE Access, `10.1109/ACCESS.2024.3517492` | C1/C2 nền tảng; Fig.5--8 | Survey; MapReduce, Hadoop ecosystem, Spark-on-HDFS/YARN, Spark-based RS; §2.5 nêu sparsity/scalability/diversity | Không có số thực nghiệm mới; liệt kê 4V + kiến trúc; dataset MovieLens/Amazon/Netflix/Last.fm/Yelp | 3 split × 5 model trên ml-25m; đo leakage, unseen item, bias/coverage, chi phí | Survey không đo leakage/thiên lệch/chi phí trên cùng pipeline; project không được nói là "đo scalability cụm thật" | A1 trích IEEE; C1/C2 dùng 3 thách thức; A2 vẽ lại Fig.5--8 thành sơ đồ riêng | Chuỗi IEEE có sẵn; chưa dán vào báo cáo |
| **P10** Goyal 2026, Discover Computing, `10.1007/s10791-026-10544-9` | C3 xương sống kiến trúc | Flask → orchestration → HDFS/Pig/Hive → Spark MLlib ALS + TF-IDF + Mahout; cụm 3 node, RF=3; 1 split cố định | RMSE ≈ `0,94`, Precision@10 ≈ `0,74`; sub-linear training time, multi-node speedup, fault tolerance khi giết node; code **available on request** | Notebook Colab 22 cell: `/content/hdfs/{raw,curated,gold}` → Spark SQL/ALS → `metrics.json`; 3 split; seed 42 | Không viết "cụm 3 node", `RF=3`, fault tolerance cho project; P10 có 1 split, không đo leakage/bias; code không public | A2 map P10→Colab; A3 chạy notebook; A7 mô phỏng replica/fallback nhưng ghi rõ logic; C4 ghi "mô phỏng, không đo scalability cụm thật" | Notebook có sẵn; chạy Colab/A7 chưa xong |
| **P14** Gusak 2025, RecSys '25, `10.1145/3705328.3748164` | C3 split + reproducibility | LOO vs global temporal split; target selection; validation subset; SASRec/BERT4Rec/GRU4Rec; 8 dataset | Abstract: outcomes thay đổi theo split, ảnh hưởng rank và deployment; repo `monkey0head/time-to-split` MIT/26★ (2026-12-13) | `random`, `temporal_global`, `leave_one_out`; notebook Big Data đã tie-break `movieId asc`, khớp PPNCKH; đo SLI rò rỉ | P14 là *reproducibility paper*, không gọi "full paper"; không nhận target selection/validation của P14 là project đã làm; project không phải sequential-only | C3/C4 đối chiếu định nghĩa split; C5 hướng mở rộng; không trích số PPNCKH sang Big Data | PDF + repo verified; đã thay P9 từ 2026-12-13 |
| **P11** Chafiki 2024, MMC, `10.23939/mmc2024.03.785` | C4 đối chiếu Hadoop/Spark | 3 máy master/slave; HDFS/YARN/Spark; ALS-WR, RUME, decision tree, memory CF, AutoRec, KMeans-CF, hybrid Decision tree + ALS-WR | RMSE/Precision/Recall/F1/training time; decision tree sụt ở dataset lớn; hybrid tốn thời gian hơn; RAM pressure ở ML-10M | MovieLens 25M; NDCG@10 ALS `0,2581 / 0,1332 / 0,0469`; đo thêm leakage/unseen/Gini/coverage | Không copy số P11 vào bảng kết quả project; P11 không đo split/bias; project không có cụm 3 máy thật | C4 dùng P11 làm đối chiếu xu hướng; B3 đo chi phí cùng thiết bị trước khi so | PDF verified; báo cáo chưa viết |
| **P3** Pandove 2021, J. Grid Comput., `10.1007/s10723-021-09585-9` | Neo R bắt buộc | SparkR; correlation clustering + IBCF; 5--25 worker node; 4-fold CV, split 80/20 | LGBACC nhanh hơn RBACC `19%`, hơn single-link `35,3%`; prediction ~`25%` tốt hơn RBACC | Spark tính toán → R phân tích (`analysis.R`: Wilcoxon cặp + Spearman + ggplot2) | P3 dùng R trong clustering; project dùng R ở kiểm định; không nhận 5--25 worker; không copy số tốc độ | A4 chạy R thật trên Colab; C3 giải thích khác vị trí của R; phụ lục đưa output | `analysis.R` có sẵn; output thật chưa có |
| **Harper & Konstan** 2015, ACM TIST, `10.1145/2827872` | Dataset citation | MovieLens datasets | ml-25m: `25.000.095` tương tác, `162.541` user, `59.047` phim, `1995-01-09`--`2019-11-21` | Dùng ml-25m làm nguồn duy nhất | Không thêm Amazon Reviews/All_Beauty vào bối cảnh Big Data lần này | A1 đưa vào TLTK như citation riêng, không đánh số [6]; C1/C3 ghi license GroupLens | Chuỗi IEEE có sẵn |

## 2. Ma trận yêu cầu kiến trúc theo bài giảng HUFLIT

Bài giảng HUFLIT không phải TLTK, nhưng là căn cứ để giảng viên chấm kiến trúc. Mỗi mục phải có chỗ trong C3/C4/phụ lục.

| Chủ đề | Nguồn bài giảng | Nội dung giảng viên quan tâm | Cách project trình bày | Artifact / trạng thái |
|---|---|---|---|---|
| Reliability / high fault tolerance | `1.Itroduction_VTHT.pdf` | Hệ thống vẫn chạy khi vài máy hỏng; Hadoop xử lý lỗi node hardware | Phân biệt cơ chế Hadoop với mô phỏng Colab; không nhận fault tolerance thật | C2/C3; chưa viết |
| NameNode / DataNode / Secondary NameNode | `2.BasicHadoop_VTHT.pdf` | Master-slave; NameNode giữ namespace/block IDs/trạng thái live-dead; DataNode lưu block; SNN giám sát | Sơ đồ có control plane; bảng vai trò giả lập | A2; chưa vẽ |
| Block replication | `2.BasicHadoop_VTHT.pdf`, `5.JSoninHadoop.pdf`, `5_PigLatin.pdf` | Block được replicate để chịu lỗi; Pig ghi HDFS và replicate | `replica_manifest.json`: primary + 2 bản logic, node/rack giả lập, hash; không RF=3 thật | A7; chưa có artifact |
| JobTracker retry / TaskTracker reschedule | `2.BasicHadoop_VTHT.pdf` | Retry task tới giới hạn; mất liên lạc thì xếp lại task ở node khác | Bảng retry policy: lỗi thoáng qua → retry; lỗi dữ liệu/schema → không retry mù | C3/C4; chưa viết |
| Task stuck/crash, speculative copy | `3.MapReduce_VTHT_part1_HV.pdf` | Task không báo progress bị kill và chạy lại input cũ; node deterministic, không side effect; task cuối chậm có bản thứ hai, bản xong trước thắng | Giải thích cơ chế; mô phỏng retry bằng seed 42, artifact không ghi đè; không nói đã bật speculative nếu chưa bật | A7 `fault_injection_log.csv`; chưa có |
| Recovery khi node fail | `3.MapReduce_VTHT_part2.pdf` | Framework lo scheduling và recovery | Đối chiếu MapReduce recovery với Spark lineage | C2/C3; chưa viết |
| Heartbeat + block report | `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf` | DataNode gửi heartbeat; block report có block id, generation stamp, length | Mô phỏng bằng manifest hash/kích thước + log; không gọi heartbeat thật | A7; chưa có |
| DataNode chết → replicate lại block | `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf` | NameNode lệnh copy block sang node khác | Fault injection: xóa/corrupt primary, loader đọc replica, ghi fallback | A7; chưa có |
| NameNode chết → journal/checkpoint | `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf` | Journal ghi thay đổi metadata; checkpoint lưu namespace; restart replay journal; CheckpointNode gộp; BackupNode giữ image đồng bộ | `checkpoint.json` + `journal.ndjson`; bảng khôi phục metadata mức file | A7; chưa có |
| Snapshot / upgrade | `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf` | Snapshot giảm hư hại khi upgrade | Ghi run id + snapshot artifact trước khi đổi notebook/protocol | Phụ lục; chưa có |
| Rack awareness / balancer | `4.HDFS_SYSTEM ANALYSIS_VTHT.pdf` | Không quá 1 replica/DataNode; không quá 2 replica/rack nếu đủ rack; balancer cân bằng | `replica_manifest.json`: A/rack-1, B/rack-1, C/rack-2; nhấn mạnh logic, không rack thật | A7; chưa có |
| Spark Driver/Executor; lineage | `5.Spark.pdf` | Driver → SparkContext → stage → task; RDD lineage chịu lỗi | Sơ đồ điều khiển Spark cạnh luồng dữ liệu; C3 giải thích retry task không cần copy dataset | A2/C3; chưa viết |
| Exception dữ liệu | Suy ra từ pipeline + bài giảng Pig/HDFS | null/duplicate/range/schema sai | Schema check; quarantine; `validation_summary.json`; đếm dòng loại | A7; chưa có |

## 3. Known / Critical Gap / Proposed

### Known

- P8 mô tả pipeline Spark/HDFS/YARN và 3 thách thức sparsity/scalability/diversity.
- P10 dựng hybrid ALS+TF-IDF end-to-end >40M bản ghi trên cụm 3 node, RF=3, có fault tolerance khi giết node.
- P11 so nhiều thuật toán CF trên Hadoop/Spark MovieLens 100k--10M, có RMSE/P/R/F1/time.
- P3 chứng minh Spark+R dùng được cho RS quy mô lớn.
- P14 xét validity của split cho sequential RS, có LOO/GTS và code công khai.
- Bài giảng HUFLIT nêu rõ replication, heartbeat, block report, journal/checkpoint, retry, speculative copy, lineage.

### Critical Gap

- Chưa bài nào trong tập đo **đồng thời** trên cùng một pipeline Big Data: rò rỉ do split, popularity bias/độ phủ đuôi dài, chi phí xử lý.
- P10/P3 dùng một split cố định; P11 chỉ RMSE/P/R/F1/time; P14 xét validity nhưng sequential/8 dataset; P8 là survey.
- Kiến trúc mẫu có fault tolerance thật trên cụm (P10); project mô phỏng Colab và **đã có artifact A7** ở run `bigdata_colab_sim_002` — replica/fault/request là logic giả lập bằng file, không phải HDFS thật.
- `analysis.R` **đã chạy thật trên Colab** ở run `bigdata_colab_sim_002`; output `wilcoxon_summary.csv` + `ndcg_by_split.png` có trong phụ lục.

### Proposed

- 3 split × 5 model trên ml-25m: metric cấp dữ liệu, ranking, bias/coverage, novelty/diversity, chi phí.
- Mô phỏng kiến trúc P10 trên Colab: HDFS local, Spark SQL thay Pig/Hive/Mahout, cell notebook thay Flask.
- Bổ sung A7: replica logic, fallback, retry/stuck, malformed data/quarantine, checkpoint/journal; mọi tình huống có detection → action → artifact.
- Dùng R sau Spark export (`metrics.csv`) để Wilcoxon/Spearman/ggplot2.

## 4. Project hiện có → việc cần làm

| Hạng mục | Project hiện có | Thiếu / rủi ro | Việc theo plan | Ưu tiên |
|---|---|---|---|---|
| Pipeline & sơ đồ | Notebook 22 cell chạy xong smoke; 6 ảnh sơ đồ có sẵn | Chỉ mới smoke 100.836 dòng; chưa chạy full 25M trên Colab | A2/A3 xong; giữ phân biệt số smoke và số canonical | Cao |
| Split & leakage | 3 split; `temporal_violation_user = 98,9158%` random; LOO relative `0%`; global `99,9988%` | notebook Big Data đã có `timestamp.desc(), movieId.asc()`, khớp PPNCKH `src/audit/splits.py` | C3/C4 ghi giới hạn; giữ seed 42 | Cao |
| Domain shift | `unseen_item_pct = 8,7595%` temporal; cold-start user `4.235.246` dòng; eval user `158.626 / 6.214 / 95.977` | Chưa fallback content-based | B1 TF-IDF từ `genres`/`tags`, model mới, không ghi đè canonical | Trung bình |
| Bias/coverage | `bias_ratio` Pop `101--165×`, ALS `11--12×`; Gini `0,97--0,9998`; `longtail_coverage = 0` cả 3 split | Giảm skew ≠ xử lý bias; chưa re-rank | B2 MMR/ε-greedy; đo lại coverage; không nói "đã xử lý bias" | Trung bình |
| Thống kê R | `analysis.R` có Wilcoxon/Spearman/ggplot2 | Đã có output thật | A4 chạy xong trên Colab; `wilcoxon_summary.csv` + `ndcg_by_split.png` trong run `bigdata_colab_sim_002` | Cao |
| Fault tolerance / replica | Đã có artifact mô phỏng | Nhớ ghi rõ không phải HDFS thật | A7 chạy xong: replica fallback OK, 3 request, `run_manifest.json` 17 artifact | Cao |
| Reproducibility | seed 42; manifest; run id; sha256 dataset | 1 seed; CPU/GPU từng chạy riêng; chưa đối chiếu công bằng | Giữ 1 seed; B3 đo chi phí cùng thiết bị; không trộn CPU/GPU | Cao |
| Serving | Cell đọc `metrics.json` | Chưa Flask/API thật; chưa kiểm tra offline/online | Chỉ ghi "mô phỏng"; API thật để Phase C/môn sau | Thấp |
| TLTK | 5 chuỗi IEEE [1]--[5] + Harper sẵn trong README | Chưa dán vào báo cáo | A1 dán [1]--[5] + citation Harper riêng, không đánh số [6]; P9/P12/P13 không đưa TLTK | Cao |

## 5. Số liệu dùng được trong báo cáo Big Data

### Project — C/D/E-fix

- Dataset: `25.000.095`, `162.541`, `59.047`; `1995-01-09` đến `2019-11-21`.
- Rò rỉ: random `98,9158%`; LOO relative `0%`; LOO global `99,9988%`.
- Eval user: `158.626 / 6.214 / 95.977`; tỷ lệ mẫu `25,5 / 1,65 / 15,4`; ngưỡng `1,2`.
- NDCG@10 ALS: `0,2581 / 0,1332 / 0,0469`.
- Bias/coverage: Pop bias `101--165×`; ALS `11--12×`; Gini `0,97--0,9998`; `longtail_coverage = 0`.
- Kiểm định: Friedman `p≈0`; Nemenyi chỉ Random khác có nghĩa.
- Chi phí: ALS fit `35--39 s/split` CPU; SASRec + CE `>1000 s/split` GPU, tách riêng.

### Số của bài — không gộp vào bảng project

- P10: RMSE ≈ `0,94`; P@10 ≈ `0,74`; 3 node; RF=3.
- P3: `19%`, `35,3%`, `~25%`.
- P11: trend RMSE/P/R/F1/time, decision tree sụt dataset lớn, hybrid tốn thời gian hơn.

### Cấm

- Project: `0,2584`, `0,0474`, `0,1364`, `158.688`, `6.219`, `96.003`, `96,1%`, `3+ seed`.
- Không viết cho project: "cụm 3 node", `RF=3`, "fault tolerance thật", "sub-linear scalability", "replica thật", "đã chạy speculative", "đã khôi phục NameNode", "P10 open-source".
- Không viết: "P14 full paper", "CORE2025 A", "RecSys SCImago Q1", "RePlay là TLTK Big Data".

## 6. Uy tín ấn phẩm — cách ghi an toàn

| Bài | Cách ghi |
|---|---|
| P8 IEEE Access | SCImago Q1 2025; file là author copy arXiv, trích DOI IEEE Access; không ghi CORE A. |
| P10 Discover Computing | SCImago Q2 2025; tạp chí đổi tên năm 2024; không có CORE. |
| P11 MMC | SCImago Q3 2024 / Q4 2025; vẫn là bài có DOI, phản biện; không loại vì quartile. |
| P3 J. Grid Comput. | CORE2020 B; SCImago Q1 2021, Q2 hiện hành; ghi rõ hai hệ xếp hạng. |
| P14 RecSys '25 | ACM RecSys; ICORE2026 A / CORE2023 A / CORE2021 A; không viết "CORE2025 A"; không dùng SCImago cho hội nghị. |

## 7. Cách dùng matrix khi update plan

1. Khi thêm việc mới vào `Implementation.md`, gắn vào ID A/B/C tương ứng và cập nhật ma trận §4.
2. Mỗi nhận định kiến trúc phải có nguồn: bài báo hoặc bài giảng; nếu là project thì có artifact.
3. Mỗi artifact fault/replica mới phải đi kèm detection → action → log; không chỉ vẽ sơ đồ.
4. Mỗi số mới phải truy `Metrics.md` đường C/D/E-fix hoặc manifest bài; không dùng số từ bản copy cũ.
5. Nếu giảng viên yêu cầu "full paper" thay P14, hỏi user trước; phương án S13/P4 có nhược điểm riêng, không tự đổi.

## Nguồn

- `docs/Project/Plans/Big_Data/Implementation.md`
- `docs/Project/Plans/Big_Data/Paper_Comparision.md`
- `docs/Project/Plans/Big_Data/00_Start_Here.md`
- `docs/References/Papers/BigData_Architecture/README.md`
- `docs/References/Papers/BigData_Architecture/Exploration/01_Paper_Fit_Assessment.md`
- `docs/References/Papers/BigData_Architecture/Exploration/02_Architecture_Extraction.md`
- `docs/References/Papers/BigData_Architecture/Exploration/03_Gap_and_Contribution_Map.md`
- `docs/References/Papers/BigData_Architecture/Exploration/04_Improvement_Backlog.md`
- `docs/References/Papers/BigData_Architecture/Exploration/05_Source_Verification.md`
- `docs/References/Papers/BigData_Architecture/Exploration/06_Venue_Reputation_CORE_SCImago.md`
- `docs/References/Papers/BigData_Architecture/Exploration/07_RePlay_Replacement.md`
- `docs/References/HUFLIT/Big Data/Master_Degree/*.pdf`




