# 📁 CONNECTION INFORMATION — BIG DATA PILOT

> **Trạng thái đã đối chiếu (2026-12-21):** Cluster đã xoá. Các endpoint Jupyter/Spark/YARN từng dùng nay không active; thông tin giữ lại để recreate/đối chiếu.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be` (PPNCKH); smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn này.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

> ⚠️ File này KHÔNG chứa secret. R2 key nằm ở `secrets/R2_Info.md` local; `secrets/` đã ignore.

## 1. Project và cụm

| Thành phần | Giá trị |
|---|---|
| GCP project | `master-degree-518211` |
| Region | `asia-southeast1` |
| Zone thực tế | `asia-southeast1-c` (regional placement) |
| Cluster cũ | `bigdata-gcp-001` — **đã xoá** |
| Master | `e2-standard-4`, 50 GB `pd-balanced` |
| Worker | 3 × `e2-highmem-2`, 30 GB `pd-balanced` |
| Image | `2.2.90-debian12` |
| HDFS | `dfs.replication=3` |
| Component | `JUPYTER`, Component Gateway |
| TTL | 12h; idle delete dùng `0` trong lúc chạy |

## 2. Đường dẫn dữ liệu và artifact

| Layers | Đường dẫn |
|---|---|
| Raw local | `D:/recsys_data/raw/ml-25m/ratings.csv` |
| Raw R2 | `raw/ratings.csv` (bucket `raw`) |
| Raw HDFS lúc chạy | `/data/raw/ratings.csv` |
| Curated/Gold HDFS | `/data/curated/ratings`, `/data/gold/<split>` |
| Artifact job | `/tmp/runs/bigdata_gcp_001/` |
| Artifact repo | `docs/Project/Main/Big_Data/runs/bigdata_gcp_001/` |
| Artifact R2 | `r2:runs/bigdata_gcp_001/` |
| Staging bucket | `dataproc-staging-asia-southeast1-98261893917-okccwev2` |

## 3. Lệnh đối chiếu

```bash
gcloud dataproc clusters describe bigdata-gcp-001 \
  --project=master-degree-518211 --region=asia-southeast1 --format=json

gcloud compute ssh bigdata-gcp-001-m \
  --project=master-degree-518211 --zone=asia-southeast1-c --tunnel-through-iap \
  --command='hdfs dfsadmin -report'
```

> Cluster đã xoá nên lệnh trên chỉ có ý nghĩa trước khi cleanup hoặc sau khi recreate bằng `docs/Project/Plans/Big_Data/cluster_create.sh`.

## 4. Nguyên tắc secret

- Không gõ key R2 vào chat, notebook hay file repo.
- Dùng config local và rclone; kiểm tra `git check-ignore secrets/R2_Info.md`.
- Budget alert `bigdata-recsys-pilot-600kVND` chỉ báo chi phí, không cap.

Xem thêm [Environment.md](Environment.md), [PlatformAPIs.md](PlatformAPIs.md).

## 5. Fault test cluster (đã cleanup)

| Thành phần | Giá trị |
|---|---|
| Cluster riêng | `bigdata-gcp-fault-001` |
| Run ID | `bigdata_gcp_fault_001` |
| Zone ép | `asia-southeast1-c` (tránh `asia-southeast1-a` stockout) |
| SSH worker | `gcloud compute ssh <cluster>-w-0 --project=master-degree-518211 --zone=asia-southeast1-c --tunnel-through-iap` |
| Endpoint browser | lấy động từ `clusters describe` / lưu `browser_endpoints.json`; hết active sau cleanup |

> `bigdata-gcp-fault-001` cũng đã xoá sau export. Artifact tại `runs/bigdata_gcp_fault_001/` và `r2:runs/bigdata_gcp_fault_001/`.
