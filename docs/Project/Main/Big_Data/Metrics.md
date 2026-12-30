# 📊 METRICS — CANONICAL, SMOKE, GCP PILOT

> **Trạng thái đã đối chiếu (2026-12-21):** Canonical 25M là nguồn số hiệu năng. Smoke/GCP chỉ chứng minh real execution và triển khai.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be` (PPNCKH); smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn này.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

> [!WARNING]
> Không trộn số canonical, smoke và GCP pilot vào cùng một bảng kết quả. Mọi số pilot có run id riêng.

## 1. Giao thức canonical

- Dataset: ml-25m, 25.000.095 tương tác, 162.541 user, 59.047 phim.
- Split: `random80_20`, `temporal_global`, `leave_one_out`.
- Độ đo: NDCG@10; supplement: leakage, unseen item, cold-start, bias/coverage, chi phí.
- Run: `20261126_134605_09_compare_and_reversal_6b0b99be`.

### Rò rỉ

| Split | Rò rỉ |
|---|---:|
| Random 80/20 | 98,9158% |
| Temporal | 0% |
| LOO theo user | 0% |
| LOO toàn cục | 99,9988% |

### Unseen / cold-start

| Chỉ số | Giá trị |
|---|---:|
| Unseen item | 8,7595% |
| Cold-start interactions | 4.235.246 |
| Eval sizes | 158.626 / 6.214 / 95.977 |

## 2. NDCG@10 canonical

| Split | Random | MostPopular | ALS | ItemKNN | SASRec+CE |
|---|---:|---:|---:|---:|---:|
| `random80_20` | 0,0003 | 0,0852 | 0,2581 | 0,2679 | 0,1570 |
| `temporal_global` | 0,0009 | 0,0455 | 0,1332 | 0,1409 | 0,1596 |
| `leave_one_out` | 0,0001 | 0,0183 | 0,0469 | 0,0461 | xem source PPNCKH |

> Không dùng các số cấm lịch sử: `0,2584`, `0,0474`, `0,1364`, `158.688`, `6.219`, `96.003`, `96,1%`.

## 3. Thời gian local PPNCKH

| Model | Thời gian |
|---|---:|
| ALS | 286,7 s / 3 split |
| ItemKNN | 499,7 s |
| Random | 111,1 s |
| MostPopular | 15,3 s |
| SASRec+CE | ~4.893 s trên RTX 4050 6 GB |

Đây là số local, không phải benchmark cluster.

## 4. Smoke `bigdata_colab_sim_002`

- `metrics.csv`: 2.058 dòng (3 split × 2 model).
- R: `wilcoxon_summary.csv` 3 dòng; `ndcg_by_split.png` 40.641 B.
- `run_manifest.json`: 17 artifact.
- Dataset: `ml-latest-small`, 100.836 dòng.

## 5. GCP pilot `bigdata_gcp_001`

- `metrics.csv`: 546.660 dòng user-level.
- Validation: 25.000.095 dòng, 0 reject.
- HDFS: 3 DataNode, 0 under-replicated.
- Artifact: 15 file, 19.338.449 B, R2 + repo.

| Split | ALS NDCG@10 | MostPopular NDCG@10 |
|---|---:|---:|
| `random80_20` | 4,408e-06 | 0,085371 |
| `temporal_global` | 0,000213 | 0,288499 |
| `leave_one_out` | 0 | 0,018282 |

> ⚠️ ALS pilot bất thường, root cause chưa xác định. Không dùng các số này để kết luận chất lượng mô hình hay so sánh tốc độ.

## GCP rerun 002
`runs/bigdata_gcp_002/`: 546.660 dòng metric, 25.000.095 dòng validate, 0 reject, 3 DataNode, 0 under-replicated, R output thật. ALS NDCG vẫn gần 0; không dùng làm số hiệu năng.

## 6. Fault test full 25M (chưa có số)

`bigdata_gcp_fault_001` **DONE**: A/B OK. Bằng chứng: 2 DataNode / 1023 under-replicated / 0 missing; đọc full 25M `DONE`; NodeManager stop + shuffle full 25M `DONE` có `Lost|Retrying|FetchFailed`. Đây là số kiểm chứng chịu lỗi, **không phải số hiệu năng** và không thay canonical table.

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.

## Bằng chứng UI thật từ LIVE notebook 01 (`bigdata_gcp_003`, 2026-12-25)

Chạy full `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` LIVE (`DRY_RUN=False`, `CONFIRM_CLUSTER=True`, `BIGDATA_LIVE_STREAM=1`): **8/8 cell OK**, cluster `asia-southeast1-c`, Spark `application_1798194564146_0001` (`17:34:03 → 18:02:33`), 86 completed jobs / 155 completed stages, validation 25.000.095 dòng / 0 reject, manifest **14/14 khớp**. **9 ảnh UI thật** tại `runs/bigdata_gcp_003/screenshots/` (NameNode 3 Live Nodes / 0 under-rep, Spark History, YARN RM, GCP cluster detail, JupyterLab, Billing) + `screenshots/_redaction_check.md`. Không đổi canonical; ALS pilot anomaly không đưa vào §4.1.
