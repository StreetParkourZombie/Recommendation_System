# Paper Comparison — Big Data (cập nhật 2026-12-08)

**Project:** `D:\Master Exers\Big Data\Recomendation_System`
**Mục đích:** đối chiếu bài báo ↔ project hiện tại, chỉ ra **khoảng trống** và **việc cải tiến cụ thể**. Dùng cho báo cáo Big Data; đồng thời làm nền cho môn **Hệ thống gợi ý** sau này.

**Phạm vi bài:**
- **5 bài TLTK Big Data** (cập nhật 2026-12-19, architecture-first): P8, P10, **C2 Kanavos**, P11, **C1 Dahdouh**. P3/P14/P9 xuống dự phòng; lý do trong `Architecture_RefCandidate_Assessment.md`.
- **2 bài dự phòng**: P12, P13 — giữ trong `docs/References/Papers/BigData_Architecture/`, không đưa TLTK.
- **Nhánh PPNCKH** (S1–S12 trong `../Research/03_Tai_lieu_tham_khao.md`, `04_Ma_tran_tong_quan_5_cot.md`): chỉ tham khảo phương pháp đo lường/chia tập/thiên lệch, **không trích lại** trong TLTK Big Data.

**Nguyên tắc số:** mọi số dưới đây lấy từ PDF bản đã lưu (giải bằng `pypdf`), có DOI + sha256 trong `_manifest_bigdata_architecture.json`; số của project lấy từ `docs/Project/Main/Research_Methods/Metrics.md` (đường **C/D/E-fix**, không trích đường A lịch sử). Không ghi "open-source" cho bài code không public.

---

## 1. Ma trận so sánh 5 bài TLTK

| Mã | Phương pháp / model đúng tên bài | Số liệu công bố (đọc từ PDF) | Repo & dataset | Project hơn bài này ở điểm nào | Gap còn lại của bài |
|---|---|---|---|---|---|
| **P8** Xia et al., *IEEE Access* 12, 196914–196928 (2024), `10.1109/ACCESS.2024.3517492` | Survey. Fig.5 MapReduce, Fig.6 Hadoop ecosystem, Fig.7 Spark-on-HDFS/YARN, Fig.8 Spark-based RS. Nêu 3 thách thức: sparsity, scalability, diversity (§2.5) | Không có số thực nghiệm mới (survey); liệt kể 4V + kiến trúc | Không có code (survey). Dataset tổng hợp: MovieLens, Amazon, Netflix, Last.fm, Yelp | Project **đo** các thách thức đó thay vì chỉ liệt kê: leakage 98,9158% (random), unseen item 8,7595% (temporal), `longtail_coverage = 0` ở cả 3 split | Survey không đo leakage/thiên lệch/chi phí trên cùng một pipeline; không quy đổi khuyến nghị thành quyết định thiết kế cụ thể |
| **P10** Goyal et al., *Discover Computing* 29:597 (2026), `10.1007/s10791-026-10544-9` | Hybrid **ALS (CF) + TF-IDF (content)**, cosine; Flask + Pig/Hive/Mahout; HDFS RF=3, cụm **3 node** thật. Lọc ≥5 rating/user, ≥10 rating/item; `rel ≥ 4`; **1 split cố định**, 5 lần chạy, sd < 0,005 | Abstract: RMSE thấp tới **≈ 0,94**, Precision@10 tới **≈ 0,74**; sub-linear training time + multi-node speedup + fault tolerance khi giết node (§4) | Code **"available on request" — KHÔNG có repo công khai**. Amazon Reviews 2023, 4,6Mrating subset → >40M records | Project thêm **3 chiến lược split** (random/temporal/LOO), metric cấp dữ liệu, bias/coverage, kiểm định R; và **không nhận đo scalability cụm thật** (chỉ mô phỏng) → nói thật được | Một split cố định → không thấy leakage; không đo popularity bias/Gini/long-tail; ALS yếu ở sparse Books (§4.1); chỉ Amazon, không MovieLens; TF-IDF có diversity/precision thấp hơn CF (§4.2) |
| **C2** Kanavos et al., *Big Data Cogn. Comput.* 2(2):11 (2018), `10.3390/bdcc2020011` | §5 **distributed architecture** MapReduce + Spark stack, TF-IDF/cosine; 19 trang | Open access MDPI; không đo NDCG so được với project | Không có public code | Project map kiến trúc này → GCP pilot: HDFS/GCS → Spark SQL/ALS → R → serving; không copy số | Thiết kế phân tán, **không dựng cụm thật**, không MovieLens; không gọi là cải tiến thuật toán |
| **P11** Chafiki et al., *Math. Model. Comput.* 11(3), 785–797 (2024), `10.23939/mmc2024.03.785` | So sánh ALS-WR, RUME, decision tree, memory-based CF, AutoRec, KMeans-CF, hybrid **Decision tree + ALS-WR** trên cụm Hadoop/Spark **3 máy**. Đo RMSE, Precision, Recall, F1, training time | ALS-WR/RUME: RMSE tốt, train nhanh nhưng P/R/F1 thấp hơn (§4); decision tree cao ở ML-100k nhưng **sụt khi dataset lớn** (§5); hybrid tăng P/R/F1 nhưng **tốn thêm thời gian train**; RAM pressure ở ML-10M (§4) | Không có repo công khai. MovieLens 100k / 1M / 10M | Project chạy **25M** (25.000.095 dòng) và đo thêm **leakage, unseen/cold-start, Gini, coverage** mà P11 không có; có per-user test | Chỉ RMSE/P/R/F1/time; không xét chiến lược chia tập, không temporal leakage, không bias; số trên 10M không có trong PDF dạng bảng dễ trích |
| **C1** Dahdouh et al., *J. Big Data* 6:2 (2019), `10.1186/s40537-019-0169-4` | Spark/Hadoop cluster, FP-growth association rules; Spark UI/YARN/Ganglia; so Spark `34 s` / Weka `86 s` / R `65 s` ở 3.000 transactions | Số là của bài, **không copy sang project** | Không có public code; PDF OA CC BY 4.0 | Project giữ cặp Spark→R nhưng dùng R ở Wilcoxon/Spearman/ggplot2; run `002` có output thật | E-learning, không MovieLens, không có topology cụm 3 node; không nhận 5--25 worker hay số tốc độ |

### Bài dự phòng (không đưa TLTK)

| Mã | Nội dung có ích | Điểm yếu / dùng khi nào |
|---|---|---|
| **P9** Vasilev et al., *RecSys '24*, 1191–1194, `10.1145/3640457.3691701` | RePlay: Spark/Polars/Pandas, experimentation ↔ production; repo public | **Không đưa TLTK từ 2026-12-13**: ACM xếp loại *demonstration*, 4 trang; experimental package không có test coverage chặt. Giữ làm công cụ Phase C |
| **P12** Omar et al., *Informatica* 48(5), 63–70 (2024), `10.31449/inf.v48i5.5255` | ALS + đặc trưng NLP từ review, 3,1 GB / >3M ratings Amazon; 10 model (5 ALS thường + 5 ALS-NLP); chỉ dùng **20% dữ liệu**, chia 5 phần 20% | Không nêu số accuracy dạng bảng dễ trích trong text; tương lai là deep learning + Optuna. Dùng khi mở rộng nội dung → phim (genre/tag) cho môn sau |
| **P13** Barrowclough et al., *RecSys '25*, 991–994, `10.1145/3705328.3748126` | Kamae: Spark transformer ↔ Keras layer, **không cần JVM lúc inference**; giải bài toán offline/online preprocessing lệch nhau. ✅ repo [ExpediaGroup/kamae](https://github.com/ExpediaGroup/kamae), Apache-2.0, 23★ | Mới, phạm vi hẹp (Keras/TensorFlow); scikit-learn pipeline không dùng distributed compute. Dùng cho môn Hệ thống gợi ý, không cho báo cáo Big Data lần này |

---

## 2. Khoảng trống chung (Known / Critical Gap / Proposed)

**Known.** P8 mô tả pipeline Spark/HDFS/YARN + 3 thách thức; P10 dựng hybrid ALS+TF-IDF trên cụm 3 node RF=3 >40M bản ghi (code on request); P11 so CF trên Hadoop/Spark MovieLens 100k--10M; C2 mô tả distributed architecture MapReduce+Spark nhưng không dựng cụm thật; C1 triển khai Spark/Hadoop có monitoring Spark UI/YARN/Ganglia và so Spark/Weka/R. Bài giảng HUFLIT nêu replication/heartbeat/journal/checkpoint/retry/lineage.

**Critical Gap.** **Không viết gap là 'thiếu cụm'** — P10 đã có cụm thật. Gap là: chưa có gói triển khai **tái lập công khai** dạng P10 trên miền phim, với stack rút gọn, artifact truy vết và sequence diagram; P10 code on request, C1/C2 chỉ dừng ở triển khai/mô tả. Colab smoke `002` mới chứng minh mô phỏng file-level + R, chưa phải HDFS/API thật; chưa có pilot GCP đo thật.

**Proposed (của project).** Giữ P10 làm baseline; đề xuất bản rút gọn HDFS/GCS → Spark SQL thay Pig/Hive/Mahout → ALS (+TF-IDF `genres`/`tags` Phase B1) → R → serving. Làm sequence diagram 3.3, giữ A7 simulation đã có artifact, thêm GCP pilot 3 node (`bigdata_gcp_001`) đo thời gian thật + kill executor thật. 5 baseline canonical là provenance/độ đo; smoke 100k là bằng chứng pipeline; pilot là bằng chứng triển khai — không trộn số.

---

## 3. Project hiện tại ↔ bài: còn thiếu gì, làm gì

| Hạng mục | Bài mẫu | Project hiện có | Khoảng trống | Việc cần làm | Ưu tiên |
|---|---|---|---|---|---|
| Sơ đồ kiến trúc | P10 Fig.1, P8 Fig.5–8 | Notebook Colab 14 cell: `/content/hdfs/{raw,curated,gold}` → Spark → `metrics.json` | Chưa có sơ đồ riêng, dễ bị hiểu là copy ảnh bài | Vẽ lại SVG của riêng đề tài: ingest → HDFS (giả lập) → Spark SQL/ALS → metrics → serving; ghi chú thay thế Pig/Hive/Mahout bằng Spark SQL | **Cao** |
| Rò rỉ & chia tập | P10 1 split; P11 không đo; C1/C2 không đo leakage project | 3 split; `temporal_violation_user` random **98,9158%**; LOO 0%; tie-break `movieId` đã có trong notebook Big Data và PPNCKH `src/audit/splits.py` | LOO canonical là tất định, **không phải thứ tự thời gian thật** (1.799.454 nhóm ties); cả notebook Big Data và PPNCKH dùng `timestamp.desc(), movieId.asc()` | Viết câu giới hạn vào C3/C4; giữ seed 42, không đổi protocol | **Cao** |
| Cold-start / domain shift | P10 ALS yếu ở Books; P11 RAM pressure 10M | `unseen_item_pct` temporal **8,7595%**; cold-start user **4.235.246** dòng; eval user `158.626 / 6.214 / 95.977` | Chưa có fallback content-based/TF-IDF như P10 | Thêm cell Colab: TF-IDF trên `genres`/`tags` của ml-25m làm fallback cho item chưa có factor → đây là cải tiến sát P10 nhất | Trung bình |
| Thiên lệch & đuôi dài | P8 diversity; P10 diversity/novelty; P11 P/R/F1 | `bias_ratio` Pop 101–165×, ALS 11–12×; Gini 0,97–0,9998; **`longtail_coverage = 0` ở cả 3 split** | Giảm skew ≠ xử lý thiên lệch; chưa có re-rank | Thêm diversity re-rank nhẹ (MMR/ε-greedy) trên cùng split, đo lại coverage; báo là cải tiến, không ghi đè số canonical | Trung bình |
| Thống kê | C1 Spark/Hadoop + R | Python Wilcoxon/Friedman/Nemenyi đã chạy; `analysis.R` chạy xong trên Colab run `002` | Có `wilcoxon_summary.csv` + `ndcg_by_split.png` thật | Giữ output trong phụ lục; không tạo file giả | **Xong** |
| Reproducibility | P10 5 lần chạy, sd<0,005; P11 cụm 3 máy | seed 42, sha256 dataset/manifest, run id đầy đủ | 1 seed; CPU/GPU trộn trong bảng chi phí; không có cụm thật | Giữ nguyên 1 seed + ghi rõ giới hạn; **không** so sánh wall-clock GPU với CPU; không viết "3-node" | **Cao** |
| Serving / offline-online | P10 Flask, P13 Kamae; P9 RePlay (dự phòng) | Cell đọc `metrics.json` (giả lập REST) | Chưa có API thật, chưa kiểm tra preprocessing lệch offline/online | Để dành cho môn Hệ thống gợi ý; ở Big Data chỉ ghi "mô phỏng" | Thấp (môn sau) |
| Metric consistency | P9 (dự phòng; lỗi implement metric), S11 PPNCKH | Định nghĩa NDCG@10/Hit@10 rõ trong `Metrics.md` | Chưa cross-check với RePlay/Keras | Chạy 1 lần so sánh NDCG project vs RePlay trên cùng split nhỏ → báo lệch nếu có | Thấp (môn sau) |

---

## 4. Kế hoạch thực hiện (đủ cho Big Data, dùng lại cho môn sau)

### Phase A — bắt buộc cho báo cáo Big Data (rẻ, làm trước)

1. Dán 5 chuỗi IEEE trong `docs/References/Papers/BigData_Architecture/README.md` §2 vào mục `TLTK`. Dataset: Harper & Konstan, TIST 5(4), 2015, `10.1145/2827872`.
2. Vẽ sơ đồ kiến trúc riêng (P10 Fig.1 + P8 Fig.5–8 làm nền), đưa vào C3.1.
3. C2: viết CSLT từ P8 §2.5 + P10 §1; C3: pipeline + Spark/R từ C1, C2, P10 + sequence diagram; C4: số thật canonical từ `Metrics.md` §4 + P11 đối chiếu; luôn kèm "mô phỏng trên Colab, không đo scalability cụm thật" trừ khi có pilot GCP.
4. Chạy `docs/Project/Plans/Big_Data/colab_simulated_pipeline.ipynb` (Run all) → `metrics.csv` → `analysis.R` → phụ lục.
5. Kiểm tra chéo: mọi số trong báo cáo truy về `runs/<run_id>/manifest.json` hoặc `reports/*.json`; không trích đường A.

### Phase B — cải tiến để sát bài hơn (nếu còn thời gian)

6. TF-IDF fallback từ genres/tags (P10) trên ml-25m, **chỉ thêm model mới**, không ghi đè kết quả canonical.
7. Re-rank đa dạng (P8 diversity, P10 novelty) → đo lại `longtail_coverage` đang bằng 0; báo "cải tiến", kèm Wilcoxon.
8. Đo chi phí **cùng thiết bị** cho 5 model (hiện CPU Spark vs GPU RTX 4050 trộn ở §4.12.4); dùng `reports/gpu_cost_benchmark.json` nếu ở GPU.

### Phase C — dùng lại cho môn Hệ thống gợi ý sau này

9. Chạy thử [RePlay](https://github.com/sb-ai-lab/RePlay) (P9, dự phòng) trên cùng split nhỏ; đối soát metric (S11) và convergent validity (S6).
10. Thử [Kamae](https://github.com/ExpediaGroup/kamae) (P13) cho Spark→Keras preprocessing, đảm bảo offline/online cùng phép biến đổi.
11. Dựng Flask REST thật theo P10 + monitoring; đo latency riêng, không lẫn với training time.
12. NLP review/tag theo P12 (thay Amazon book reviews bằng MovieLens `tags.csv`/`movies.csv`), thử Optuna nếu có GPU.

---

## 5. Bài PPNCKH dùng tham khảo (không trích vào TLTK Big Data)

| Nhánh | Bài (mã cũ) | Dùng cho Big Data ở đâu |
|---|---|---|
| Rò rỉ | S3 `10.1145/3569930` | C3.3 giải thích tại sao random 80/20 lạc quan; đối chiếu 98,9158% của project |
| Chia tập | S4 `10.1145/3637066`, S5 `10.1145/3705328.3748164` (P14, nay dự phòng), S12 `10.1145/3383313.3418479` | C3.1 thiết kế 3 split; P14/S5 chỉ là nền lịch sử — đã thay bằng C2 ở TLTK Big Data |
| Độ tin cậy metric | S6 `10.1145/3773078.3831818`, S11 `10.1145/3460231.3478848` | Giới hạn "1 seed, 1 implementation" và cross-check RePlay (P9, dự phòng) |
| Thiên lệch | S1 `10.1145/3564284`, S2 `10.1007/s11257-024-09406-0`, S9 `10.1145/3705328.3748035`, S10 `10.1145/3618107` | C4 đọc Gini/bias ratio đúng nghĩa; không nói "ALS đã xử lý bias" |
| Nền Big Data đã nâng TLTK | C1 `10.1186/s40537-019-0169-4` (trước là S13); C2 `10.3390/bdcc2020011` mới | C1 monitoring/R, C2 distributed architecture; S14 `10.1016/j.eswa.2023.120659` vẫn chưa có PDF, không trích |

Chi tiết 10 bài trích chính thức của PPNCKH: `../Research/03_Tai_lieu_tham_khao.md` §0B. Ma trận 5 cột và cột hạn chế: `../Research/04_Ma_tran_tong_quan_5_cot.md`. Gap 3 phần: `../Research/07_Gap_3_phan_Known_CriticalGap_Proposed.md`.

---

## 6. Nguồn & kiểm chứng

- PDF: 15 entry trong `_manifest_bigdata_architecture.json` (13 cũ + C1/C2); TLTK dùng P8/P10/C2/P11/C1, P3/P14/P9/P12/P13 dự phòng. Magic `%PDF-`, bytes + sha256 + provenance verified.
- Trích PDF bằng `pypdf` 2026-12-08; mục đích là lấy đúng tên model/số liệu trong abstract và §4/§5, không suy diễn từ snippet web.
- Repo: GitHub API cũ đã verify RePlay 416★, Kamae 23★, time-to-split 26★ (2026-12-13) — đều dự phòng. P10 "on request"; C1/C2/P11/P12/P3 không có repo xác nhận.
- Số project: `docs/Project/Main/Research_Methods/Metrics.md` §1.1–1.4, §4.3, §4.12; run canonical `20261126_134605_09_compare_and_reversal_6b0b99be`.
Bảng uy tín ấn phẩm CORE/ICORE + SCImago của 7 bài: `docs/References/Papers/BigData_Architecture/Exploration/06_Venue_Reputation_CORE_SCImago.md` (RecSys là A theo ICORE2026/CORE2023/CORE2021; SCImago chỉ áp dụng cho tạp chí).
Bản phân tích chi tiết (đánh giá bài phù hợp, bóc tầng kiến trúc, gap, backlog, kiểm chứng nguồn): `docs/References/Papers/BigData_Architecture/Exploration/` (bắt đầu từ `00_README.md`).
- Uy tín hội nghị: RecSys xếp theo **chuỗi** (`/conf/recsys`), không theo kỳ năm; P14 hiện là dự phòng. C1 J. Big Data và C2 BDCC là tạp chí OA; không tự gán CORE/SCImago khi chưa tra.
- Trung thực: P8/P9/P13-file là author copy (IEEE Xplore chặn 418 / ACM author copy), trích DOI bản xuất bản; P10 PDF publisher OA nhưng code không public; P9 là demonstration paper nên không đưa TLTK; `longtail_coverage = 0` là số đo thật, không phải thiếu dữ liệu.
