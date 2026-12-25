# 🖥️ ENVIRONMENT — LOCAL, COLAB, GCP, R2

> **Trạng thái đã đối chiếu (2026-12-21):** Ba môi trường tách bạch: local/PPNCKH canonical, Colab smoke, GCP pilot. Cluster đã cleanup.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be` (PPNCKH); smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn này.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

## 1. Local / PPNCKH

| Thành phần | Giá trị |
|---|---|
| OS | Windows 11, git-bash |
| Dataset local | `D:/recsys_data/raw/ml-25m/` |
| Canonical run | `20261126_134605_09_compare_and_reversal_6b0b99be` |
| Spark local | từng gặp `Python worker failed to connect back` với Spark 4.2 / Python 3.14; không dùng làm bằng chứng chạy chính |
| R local | không có; chỉ chạy trên Colab/GCP |

## 2. Colab smoke

| Thành phần | Giá trị |
|---|---|
| Notebook | `docs/Project/Plans/Big_Data/colab_simulated_pipeline.ipynb` |
| Drive copy | v25, 22 cell |
| Run ID | `bigdata_colab_sim_002` |
| Dataset | `ml-latest-small`, 100.836 dòng |
| Artifact | 17 file, trong đó `metrics.csv` 2.058 dòng |
| R | `r-base`, `r-cran-ggplot2`, output thật |

## 3. GCP pilot

| Thành phần | Giá trị |
|---|---|
| Project / region / zone | `master-degree-518211` / `asia-southeast1` / `asia-southeast1-c` |
| Image | Dataproc `2.2.90-debian12` |
| Master | `e2-standard-4`, 50 GB `pd-balanced` |
| Worker | 3 × `e2-highmem-2`, 30 GB `pd-balanced` |
| Spark | 3.5.3 |
| R | 4.2.2, cài từ `r-base-core.deb`, base graphics |
| JUPYTER | có, Component Gateway; đã xoá cùng cluster |
| Budget alert | `bigdata-recsys-pilot-600kVND`, alerts-only |

## 4. Storage

| Store | Vai trò |
|---|---|
| Local HDFS trên PD | job + RF=3 trong lúc cluster sống |
| GCS staging | raw deps + artifact bridge; bucket region `asia-southeast1` |
| Cloudflare R2 | artifact bền `r2:runs/bigdata_gcp_001/`; raw bucket `raw` |
| Repo | `docs/Project/Main/Big_Data/runs/bigdata_gcp_001/` |

> ⚠️ Không ghi credential vào env/repo. `secrets/` đã ignore; `git check-ignore secrets/R2_Info.md` sạch.

## 5. Fault test environment (đã cleanup)

| Thành phần | Giá trị |
|---|---|
| Cluster | `bigdata-gcp-fault-001`, zone `asia-southeast1-c`, 3 worker |
| Unit DataNode | `hadoop-hdfs-datanode.service` (tự discovery, mask/unmask) |
| Unit NodeManager | `hadoop-yarn-nodemanager.service` (tự discovery, mask/unmask) |
| Workload | full `ratings.csv` 25.000.095 dòng |
| Guardrail | TTL 12h, idle=0, `--force`, `atexit` cleanup |

> Không có outbound internet; mọi code/deps vẫn đi GCS staging. Cluster `bigdata-gcp-fault-001` đã xoá sau khi export artifact.
