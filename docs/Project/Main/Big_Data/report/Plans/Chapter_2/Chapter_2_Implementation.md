# Kế hoạch viết Chương 2: Cơ sở lý thuyết

## 1. Mục tiêu và định hướng

**Mục đích chương:**
Trình bày công nghệ nền (Spark, HDFS, R, ALS, NDCG, artifacts), các nghiên cứu liên quan (5 TLTK), khoảng trống dẫn đến project.

**Độc giả:**
Có nền tảng IT bậc thạc sĩ, đã đọc Chương 1 (tổng quan, RQ1-4).

**Ràng buộc cấu trúc:**
Theo Report_Structure.md:
- 2.1 Công nghệ sử dụng
- 2.2 Các nghiên cứu liên quan
- 2.3 Các vấn đề tồn đọng

**Nguyên tắc:**
Truth before polish, trace every claim, structure serves reader, separate observation from inference.

## 2. Quy tắc phạm vi và độ tin cậy

**Viết về:**
- Công nghệ và nghiên cứu: concept, operation principle, why relevant to project
- Phân biệt rõ: Chapter 2 = what/why (theory/gap); Chapter 3 = how (design); Chapter 4 = numbers (results)

**Giữ trung thực:**
- Cite 5 TLTK papers correctly
- Acknowledge limitations
- Don't invent features

**Căn cứ nguồn:**
- Synthesis_Matrix.md cho papers
- Architecture.md cho tech stack
- Dataset_Selection.md cho data
- Runs directory cho evidence artifacts

**Không được:**
- Bịa số liệu
- Claim P10 features project không có
- Mix canonical/smoke/GCP numbers
- Copy số vào Chapter 2 (numbers thuộc Chapter 4)

## 3. Dàn ý đề xuất

### 2.1 Công nghệ và kiến thức nền tảng

#### 2.1.1 Apache Spark và Spark SQL

**Khái niệm:**
Distributed compute engine, DataFrame API cho xử lý dữ liệu phân tán.

**Nguyên lý hoạt động:**
- Driver program phân phối tasks cho executors
- Lazy evaluation với DAG optimization
- In-memory processing giảm disk I/O

**Vai trò trong project:**
25M ratings cần aggregation phức tạp (3 split strategies: random80_20, temporal_global, leave_one_out). Spark SQL thực hiện data prep, train/eval.

**So sánh P10:**
P10 dùng Pig→Hive→Spark (stack nặng), project chỉ Spark SQL.

#### 2.1.2 HDFS và replication factor

**Khái niệm:**
Distributed filesystem, block replication cho fault tolerance.

**Nguyên lý hoạt động:**
- File chia thành blocks (128MB default)
- Mỗi block replicate trên RF DataNodes
- NameNode quản lý metadata, DataNode lưu blocks

**Vai trò trong project:**
RF=3 configuration: mỗi block trên 3 DataNodes. Cho phép 1 DataNode failure không mất data.

**Bằng chứng GCP pilot:**
hdfs_report.txt shows 3 DataNode, 0 under-replicated blocks.

#### 2.1.3 ALS và MostPopular

**ALS (Alternating Least Squares):**
- Collaborative filtering via matrix factorization
- Rating matrix R ≈ U × V^T
- Optimize alternating: fix U solve V, fix V solve U
- Project params: rank 10, maxIter 10, regParam 0.1

**MostPopular baseline:**
- Count item popularity (số ratings per movie)
- Recommend top-N items theo popularity
- Không personalized

**Vai trò:**
ALS: main model. MostPopular: baseline comparison.

#### 2.1.4 NDCG metric

**Khái niệm:**
Normalized Discounted Cumulative Gain đo chất lượng ranking.

**Công thức:**
```
DCG@K = sum_{i=1}^K (2^{rel_i} - 1) / log2(i + 1)
NDCG@K = DCG@K / IDCG@K
```

**Giải thích:**
- rel_i: relevance của item ở vị trí i (1 nếu user rated, 0 nếu không)
- Discount factor log2(i+1): items ở top quan trọng hơn
- IDCG: ideal DCG (perfect ranking)
- Range [0, 1], higher better

**Tại sao chọn:**
Top-N recommendation (không phải rating prediction). NDCG phù hợp đo ranking quality.

#### 2.1.5 R và phân tích thống kê

**Wilcoxon signed-rank test:**
- Paired comparison cho non-normal distribution
- H0: median difference = 0
- Output: p-value, V statistic

**Spearman correlation:**
- Monotonic relationship giữa 2 variables
- Rank-based, robust to outliers
- Range [-1, 1]

**Vai trò trong project:**
R script đọc metrics.csv (546k rows: 3 splits × 2 models × nhiều users), thực hiện Wilcoxon (ALS vs MostPopular per split), Spearman (correlation across splits). Sinh wilcoxon_summary.csv + PNG figures.

**Bằng chứng GCP pilot:**
r_stdout.txt, wilcoxon_summary.csv trong runs/bigdata_gcp_003.

#### 2.1.6 Artifact traceability layer (A7)

**7 loại artifacts:**
1. validation_summary.json: data validation results
2. checkpoint/: model checkpoints
3. journal.csv: pipeline step log
4. fault_injection_log.csv: fault test events
5. request_log.csv: computation requests
6. replica_manifest.csv: HDFS replica verification
7. run_manifest.json: artifact checksums (sha256)

**Mục đích:**
Reproducibility, trace pipeline steps, verify data integrity.

**Bằng chứng GCP pilot:**
bigdata_gcp_003/run_manifest.json: 14 artifacts, 14/14 sha256 match.

**Bảng 2.1: Công nghệ sử dụng và vai trò**

| Công nghệ | Vai trò | Bằng chứng GCP pilot |
|-----------|---------|---------------------|
| Spark 3.5.3 | Compute, ALS/MostPopular | 86 jobs, 155 stages |
| HDFS RF=3 | Storage, fault tolerance | 3 DataNode, 0 under-rep |
| R 4.x | Statistical analysis | wilcoxon_summary.csv |
| A7 artifacts | Traceability | manifest 14/14 match |

*Nguồn: runs/bigdata_gcp_003/run_manifest.json, hdfs_report.txt*

### 2.2 Các nghiên cứu liên quan

#### 2.2.1 Survey về Big Data recommender systems

**Xia et al. 2024 [1]** - IEEE Access survey

**Phương pháp:**
Literature review MapReduce/Hadoop/Spark for recommendation.

**Kết quả:**
Identify 4V challenges (Volume, Velocity, Variety, Veracity), sparsity/scalability/diversity issues trong Big Data rec sys.

**Hạn chế:**
- Survey only, no new experimental numbers
- Không đề xuất implementation cụ thể

**Liên hệ với project:**
Provides context for distributed rec sys landscape. Project focuses on architecture implementation, not survey.

#### 2.2.2 Distributed recommendation với stack đầy đủ

**Goyal & Agrawal 2026 [2]** - Discover Computing P10

**Phương pháp:**
3-node Hadoop/Spark cluster. Pipeline: Pig→Hive→Spark MLlib ALS + TF-IDF + Mahout. HDFS RF=3.

**Dữ liệu:**
Amazon reviews (không phải MovieLens).

**Kết quả:**
RMSE và P@10 metrics. Sub-linear speedup quan sát được. Fault tolerance mentioned.

**Hạn chế:**
- Code on request only (không public)
- Stack heavy: Pig/Hive/Mahout
- Không có MovieLens implementation
- Amazon reviews structure khác MovieLens ratings

**Liên hệ với project:**
Baseline cho architecture comparison. Project simplifies:
- Stack: chỉ Spark SQL (không dùng Pig/Hive/Mahout)
- Adds A7 artifacts layer
- Ports to MovieLens 25M với public notebooks
- Explicit fault injection tests (P10 chỉ mention)

#### 2.2.3 Distributed architecture design

**Kanavos et al. 2018 [3]** - Big Data and Cognitive Computing OA

**Phương pháp:**
§5 distributed architecture design. MapReduce + Spark. TF-IDF/cosine similarity for content-based filtering.

**Kết quả:**
Detailed architecture flowchart, sequence diagrams.

**Hạn chế:**
- Design only, no MovieLens implementation
- No public code
- Không có actual cluster experiments

**Liên hệ với project:**
Sequence diagram inspiration cho Chapter 3 architecture diagrams. Project implements actual MovieLens 25M on Dataproc cluster với public notebooks.

#### 2.2.4 Hadoop vs Spark comparison

**Chafiki et al. 2024 [4]** - Multimedia Computing P11

**Phương pháp:**
3-machine master/slave setup. ALS-WR algorithm. RUME evaluation metric. Hybrid recommender.

**Dữ liệu:**
MovieLens 10M (not 25M).

**Kết quả:**
RMSE/Precision/Recall/time comparison Hadoop vs Spark. RAM pressure analysis.

**Hạn chế:**
- No fault injection tests
- No replica verification
- ML-10M smaller than ML-25M

**Liên hệ với project:**
Validates Spark for MovieLens domain. Project adds:
- Scale to ML-25M (2.5× larger)
- Fault tolerance tests: 1 DataNode failure tested full 25M, NodeManager failure tested với shuffle recovery
- Replica verification via hdfs_report.txt

#### 2.2.5 R integration và monitoring

**Dahdouh et al. 2019 [5]** - Journal of Big Data OA CC BY

**Phương pháp:**
Spark/Hadoop + R layer. Spark UI/YARN/Ganglia monitoring. Compare Spark vs Weka vs R performance.

**Dữ liệu:**
E-learning FP-growth (3,000 transactions, not MovieLens).

**Kết quả:**
Demonstrates R integration for analysis. Monitoring dashboards.

**Hạn chế:**
- Small dataset (3k transactions)
- FP-growth (frequent pattern), not collaborative filtering
- E-learning domain, not movie recommendation

**Liên hệ với project:**
Validates R for statistical analysis in Spark pipeline. Project uses R Wilcoxon/Spearman on metrics.csv (546k rows, collaborative filtering domain).

**Bảng 2.2: So sánh 5 nghiên cứu liên quan**

| Mã | Tác giả | Dataset | Cluster | Stack | Fault test | Code |
|----|---------|---------|---------|-------|------------|------|
| [1] | Xia 2024 | survey | - | survey | - | - |
| [2] | Goyal 2026 | Amazon | 3 node | Pig/Hive/Mahout | mentioned | on request |
| [3] | Kanavos 2018 | - | design | MapReduce/Spark | - | no |
| [4] | Chafiki 2024 | ML-10M | 3 machine | Spark ALS | no | - |
| [5] | Dahdouh 2019 | FP-growth | Spark | R integration | - | - |
| **Project** | **2026** | **ML-25M** | **1m+3w VM** | **Spark SQL** | **yes** | **public** |

*Nguồn: Synthesis_Matrix.md, runs/bigdata_gcp_003/*

### 2.3 Các vấn đề tồn đọng và khoảng trống nghiên cứu

#### 2.3.1 Hạn chế các nghiên cứu hiện có

**Gap 1: Stack complexity**
P10 [2] uses Pig→Hive→Mahout (stack nặng, nhiều layer). Chưa có research demonstrates simpler Spark-only alternative trên MovieLens.

**Gap 2: Code availability**
- P10 [2]: code on request only
- C1 [3]: no public code
→ Reproducibility gap. Khó verify claims.

**Gap 3: Fault tolerance verification**
P11 [4] compares Hadoop/Spark performance nhưng no fault injection tests. Fault tolerance chỉ theoretical, not experimentally verified on full dataset.

**Gap 4: Artifact traceability**
Không có research provides manifest/checksum/journal cho pipeline reproducibility. Khó verify data integrity và trace computation steps.

**Gap 5: MovieLens distributed implementation**
- C1 [3]: design only, no implementation
- P11 [4]: ML-10M, not ML-25M
- P10 [2]: Amazon, not MovieLens
→ Chưa có full-stack MovieLens 25M implementation trên distributed cluster với public code.

#### 2.3.2 Khoảng trống và đóng góp của project

**Đóng góp 1: Simplified stack với artifact traceability**

*Khoảng trống:*
P10 Pig→Hive→Spark nặng. Can Spark SQL alone suffice?

*Project contribution:*
- Spark SQL + ALS/MostPopular (không dùng Pig/Hive/Mahout)
- A7 artifacts: validation_summary, checkpoint, journal, fault_injection_log, request_log, replica_manifest, run_manifest

*Bằng chứng:*
bigdata_gcp_003/run_manifest.json: 14 artifacts, 14/14 sha256 match. Pipeline traceable từ validation → checkpoint → journal → manifest.

**Đóng góp 2: Fault tolerance verification trên full 25M**

*Khoảng trống:*
P11 mentions fault tolerance nhưng no injection tests.

*Project contribution:*
Test 2 failure scenarios:
1. **1 DataNode failure:** read 25M từ 2/3 nodes. 1023 under-replicated blocks → 0 after recovery.
2. **NodeManager failure:** shuffle 25M với Lost/Retrying/FetchFailed stages, job DONE.

*Bằng chứng:*
- runs/bigdata_gcp_fault_001/fault_injection_log.csv
- hdfs_report.txt shows recovery: 0 under-replicated final
- Spark UI logs: stages Retrying → SUCCESS

**Đóng góp 3: Public reproducible MovieLens 25M trên distributed cluster**

*Khoảng trống:*
- P10 [2]: Amazon, not MovieLens
- C1 [3]: no implementation
- P11 [4]: ML-10M (10M ratings), not ML-25M (25M ratings)

*Project contribution:*
MovieLens 25M trên Dataproc 1 master + 3 worker. Public notebooks:
- bigdata_gcp_pipeline.py
- 01_Cluster_Pipeline.ipynb: 8/8 cells OK

*Bằng chứng:*
- validation_summary.json: 25,000,095 rows, 0 reject
- Public repo: notebooks và scripts available
- Platform: Dataproc 2.2.90-debian12, master e2-standard-4 + 3 worker e2-highmem-2

**Đóng góp 4: R statistical analysis layer cho collaborative filtering**

*Khoảng trống:*
C2 [5] demonstrates R integration nhưng trên FP-growth (frequent pattern), not collaborative filtering.

*Project contribution:*
R Wilcoxon/Spearman trên NDCG metrics:
- Compare ALS vs MostPopular per split
- Correlation across 3 splits (random80_20, temporal_global, leave_one_out)
- Input: metrics.csv (546k rows)
- Output: wilcoxon_summary.csv + PNG figures

*Bằng chứng:*
- runs/bigdata_gcp_003/r_stdout.txt
- wilcoxon_summary.csv

**Bảng 2.3: Khoảng trống và đóng góp project**

| Gap | Existing limitation | Project contribution |
|-----|---------------------|---------------------|
| Stack simplicity | P10 Pig/Hive/Mahout | Spark SQL only |
| Artifact trace | No manifest/checksum | A7: 14/14 match |
| Fault test 25M | P11 no injection | DataNode + NodeManager tested |
| Public ML-25M code | P10 on request, C1 no impl | Public notebooks |
| R analysis CF | C2 FP-growth not CF | Wilcoxon/Spearman NDCG |

*Nguồn: Synthesis_Matrix.md gaps analysis, runs/bigdata_gcp_003/, Architecture.md*

#### 2.3.3 Giới hạn và không tuyên bố

**Project KHÔNG claim:**
- Production-ready system
- Scalability to 100s nodes (chỉ test 1m+3w)
- NameNode HA (không test scenario này)
- Faster than canonical PPNCKH (không có speedup benchmark)
- Recommendation quality superior (chỉ replicate existing algorithms)

**Project CLAIM:**
- GCP pilot demonstrates distributed architecture works on ML-25M
- Fault tolerance mechanisms function (RF=3, DataNode/NodeManager recovery tested)
- Artifacts enable reproducibility (14/14 checksum match)
- Stack simplified vs P10 (Spark SQL sufficient, không cần Pig/Hive)

**Evidence scope:**
- Platform: 1 master + 3 worker Dataproc
- Dataset: full 25M tested
- RF=3 verified: hdfs_report.txt
- 2 fault scenarios tested: DataNode failure, NodeManager failure
- NameNode HA scenario: NOT tested

## 4. Bảng và hình minh họa

### Bảng

**Bảng 2.1: Công nghệ sử dụng và vai trò**
Columns: Công nghệ | Vai trò | Bằng chứng GCP pilot
Rows: Spark 3.5.3, HDFS RF=3, R 4.x, A7 artifacts
*Nguồn: runs/bigdata_gcp_003/run_manifest.json, hdfs_report.txt*

**Bảng 2.2: So sánh 5 nghiên cứu liên quan**
Columns: Mã | Tác giả | Dataset | Cluster | Stack | Fault test | Code
Rows: [1] Xia, [2] Goyal, [3] Kanavos, [4] Chafiki, [5] Dahdouh, Project
*Nguồn: Synthesis_Matrix.md*

**Bảng 2.3: Khoảng trống và đóng góp project**
Columns: Gap | Existing limitation | Project contribution
Rows: Stack simplicity, Artifact trace, Fault test 25M, Public ML-25M code, R analysis CF
*Nguồn: Synthesis_Matrix.md gaps analysis, Architecture.md*

### Hình

**Hình 2.1: Kiến trúc tổng thể 1 master + 3 worker**
- Architecture.md ASCII art làm nguồn
- Có thể vẽ diagram: NameNode, 3 DataNode, Spark Driver, 3 Executors, HDFS RF=3 flow
- Label: master e2-standard-4, worker e2-highmem-2

**Hình 2.2: A7 artifact traceability flow**
- Flowchart: validation_summary → checkpoint → journal → manifest
- 7 artifact types: validation, checkpoint, journal, fault_log, request_log, replica_manifest, run_manifest
- sha256 verification step

**Hình 2.3 (optional): NDCG formula và interpretation**
- Math formula với explanation
- Example ranking scenarios (ideal vs actual)

## 5. Nguồn tham chiếu

### Docs và matrix

- **Synthesis_Matrix.md:** 5 TLTK papers positioning, gaps analysis
- **Architecture.md:** topology (1m+3w), A7 artifacts, fault test results, P10 mapping
- **Dataset_Selection.md:** MovieLens 25M specs (25,000,095 ratings, 162,541 users, 59,047 movies)
- **System_Context.md:** 3 run sources (canonical/smoke/GCP), R requirement, constraints

### Runs artifacts

- **runs/bigdata_gcp_003/:** canonical GCP run
  - run_manifest.json: 14 artifacts, sha256
  - validation_summary.json: 25M rows, 0 reject
  - hdfs_report.txt: 3 DataNode, 0 under-rep
  - wilcoxon_summary.csv, r_stdout.txt
  - platform_info.txt: Dataproc 2.2.90-debian12

- **runs/bigdata_gcp_fault_001/:** DataNode failure test
  - fault_injection_log.csv
  - hdfs_report.txt: recovery evidence (1023→0 under-rep)

- **runs/bigdata_gcp_fault_002/:** NodeManager failure test
  - Spark UI logs: Lost/Retrying/FetchFailed → DONE

### Reference papers

- **MIT26101_TrangSiBan_Report.pdf:** high detail style (người giỏi, điểm cao)
- **MIT26203_NGUYENNGOCHUY/bigdata.pdf:** minimal style (ổn, không phức tạp) ← prefer this

## 6. Checklist viết

### Content coverage

- [ ] 2.1 covers all technologies: Spark, HDFS, ALS, MostPopular, NDCG, R, A7
- [ ] 2.1 explains concepts clearly cho master's level reader
- [ ] 2.1 states why each technology needed (25M scale, fault tolerance, analysis)
- [ ] 2.2 covers all 5 TLTK papers: Xia, Goyal, Kanavos, Chafiki, Dahdouh
- [ ] 2.2 mỗi paper có: method, result, limitation, project relation
- [ ] 2.2 comparison table shows project row vs 5 papers
- [ ] 2.3 identifies 4-5 concrete gaps from 2.2 limitations
- [ ] 2.3 explains project contribution per gap
- [ ] 2.3 cites evidence source (artifact file names, không copy numbers)
- [ ] 2.3 states what project does NOT claim (HA, scalability 100s nodes, production)

### Structure and style

- [ ] Follow Report_Structure.md: 2.1 Công nghệ, 2.2 Nghiên cứu LQ, 2.3 Vấn đề tồn đọng
- [ ] No extra sections breaking template
- [ ] Minimal style như MIT26203 (clear, tables, concrete)
- [ ] Not extreme detail như MIT26101 (avoid jargon stacking)
- [ ] Chapter 2 stays conceptual (what/why)
- [ ] Defers implementation (how) to Chapter 3
- [ ] Defers numbers to Chapter 4

### Evidence and truth

- [ ] All technology claims traceable to Architecture.md, System_Context.md
- [ ] All paper claims traceable to Synthesis_Matrix.md
- [ ] Evidence citations: artifact file names (validation_summary.json, hdfs_report.txt)
- [ ] NO copying numbers into Chapter 2 (numbers belong Chapter 4)
- [ ] NO mixing canonical/smoke/GCP numbers
- [ ] NO invented features (NameNode HA not tested → don't claim)

### Tables and figures

- [ ] Bảng 2.1: Công nghệ vai trò (4 rows: Spark, HDFS, R, A7)
- [ ] Bảng 2.2: So sánh 5 nghiên cứu (6 rows: 5 papers + project)
- [ ] Bảng 2.3: Khoảng trống đóng góp (5 rows: 5 gaps)
- [ ] Hình 2.1: Architecture 1m+3w
- [ ] Hình 2.2: A7 artifact flow
- [ ] All tables have source citations
- [ ] All figures have captions

### Language and clarity

- [ ] Vietnamese natural (không quá academic)
- [ ] Technical terms clear cho master's reader
- [ ] Dùng số trực tiếp (25M, 3 DataNode), không số chữ (hai mươi lăm triệu)
- [ ] Không nói kết quả chi tiết trong Chapter 2 (defer to Chapter 4)
- [ ] Không nêu quá chi tiết file/folder paths (chỉ artifact names)
- [ ] Không ghi quá máy móc (natural flow)

## 7. Writing protocol

### Phase 1: Technology section (2.1)

1. Write 2.1.1-2.1.6 concepts, principles, roles
2. Add Bảng 2.1 with source citation
3. Review: all techs explained clearly? Master's level appropriate?

### Phase 2: Related work (2.2)

1. Write 2.2.1-2.2.5: each paper method/result/limitation/project relation
2. Add Bảng 2.2 comparison
3. Review: all 5 papers covered? Limitations identified for gap analysis?

### Phase 3: Gaps and contributions (2.3)

1. Write 2.3.1: list 5 gaps from 2.2 limitations
2. Write 2.3.2: 4 contributions with evidence sources (không copy numbers)
3. Write 2.3.3: giới hạn và không tuyên bố
4. Add Bảng 2.3
5. Review: gaps → contributions logical? Evidence traceable?

### Phase 4: Figures

1. Create Hình 2.1 architecture diagram
2. Create Hình 2.2 artifact flow
3. Insert figures với captions và sources

### Phase 5: Final review

1. Run through checklist Section 6
2. Verify no numbers copied (only artifact names cited)
3. Verify style minimal như MIT26203
4. Verify Chapter 2 stays conceptual (no how, no numbers)

---

**Plan complete. Ready for Chapter 2 writing execution.**

**Estimated workload:**
- 2.1: ~3 pages (6 subsections)
- 2.2: ~3 pages (5 papers)
- 2.3: ~2 pages (gaps + contributions + limits)
- Tables: 3 (2.1, 2.2, 2.3)
- Figures: 2-3 (architecture, artifact flow, optional NDCG)
- Total: ~8-10 pages

**Key principle:**
Chapter 2 explains WHAT technologies used và WHY (gaps → contributions). Chapter 3 explains HOW (pipeline design). Chapter 4 shows numbers (results).

