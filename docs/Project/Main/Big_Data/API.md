# 📚 API REFERENCE — BIG DATA RECOMMENDER SYSTEM

> **Trạng thái đã đối chiếu (2026-12-28):** **Có Web UI phục vụ user chạy local** (`scripts/Big_Data/serve_recsys.py`, stdlib `http.server`, `127.0.0.1:8765`) đọc artifact thật ml-25m + metrics.csv; **KHÔNG có REST/Flask deploy trên cloud**. Lớp A7 trong UI là mô phỏng fallback trên `replica_manifest.json`; cluster GCP đã xoá.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be` (PPNCKH); smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn này.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

## 1. API mô phỏng

| Giao diện | Hành vi | Bằng chứng |
|---|---|---|
| `GET /metrics` | Đọc `metrics.json` từ primary, trả `OK` | `request_log.csv`, `journal.ndjson` |
| `GET /metrics?broken=primary` | So sha256, phát hiện lệch, đọc replica, trả `OK` + `fallback=true` | `fault_injection_log.csv`, `replica_manifest.json` |
| `GET /metrics?missing=all` | Không có nguồn, trả `NOT_FOUND` | `request_log.csv` |

Hàm tham chiếu trong pipeline:

```python
def get_metrics(broken_primary=False, missing_all=False):
    if missing_all:
        return {"status": "NOT_FOUND", "data": None, "source": None, "fallback": False}
    target = broken if broken_primary else primary
    if broken_primary and sha256p(target) != manifest["primary"]["sha256"]:
        return {"status": "OK", "data": json.loads(replica.read_text()),
                "source": str(replica), "fallback": True}
    return {"status": "OK", "data": json.loads(primary.read_text()),
            "source": str(primary), "fallback": False}
```

> ⚠️ Đây là request-path simulation trong pipeline. Web UI local (mục 4) là HTTP service thật trên localhost, **không phải REST API deploy trên cloud** — không viết "REST API deployed".

## 2. CLI và external endpoint

| Thành phần | Lệnh/endpoint | Trạng thái |
|---|---|---|
| Tạo cụm | `bash scripts/Big_Data/cluster_create.sh` | chưa chạy trực tiếp; run 001/002 dựng bằng `run_gcp_pilot.py` (regional, bỏ `--zone`, idle=0) |
| Submit job | `gcloud dataproc jobs submit pyspark ...` | dùng cho `bigdata_gcp_001` và `bigdata_gcp_002`; cả hai DONE |
| Quan sát | Jupyter / Spark History / YARN RM qua Component Gateway | từng dùng; URL nay không active |
| Artifact | `r2:runs/bigdata_gcp_001/`, `r2:runs/bigdata_gcp_002/` | run 002 có 20 file (15 job + 5 control); run 001 không có `run_summary.json` |
| Credential R2 | `secrets/R2_Info.md` local, `secrets/` đã ignore | không đưa vào repo/chat |

## 3. Gotcha

- Spark 3.5.3 dùng `ALS(userCol=..., itemCol=...)`. Không dùng `userIdCol/itemIdCol` cho Spark 3.x.
- `metrics.json` là **array**; fault injection phải append sentinel dict, không gán key chuỗi.
- VM Dataproc không có outbound internet: không gọi R2 trực tiếp từ job; artifact đi staging bucket → local → rclone.

Xem chi tiết: [Architecture.md](Architecture.md), [ConnectionInformation.md](ConnectionInformation.md), [MetErrors/python.md](MetErrors/python.md).

## 4. Fault injection CLI (full 25M — DONE)

- Driver: `scripts/Big_Data/fault_injection_run.py`.
- Helper job: `fault_read_25m.py`, `fault_shuffle_25m.py`.
- Lệnh mẫu (chỉ sau khi anh duyệt):
  `python scripts/Big_Data/fault_injection_run.py --run-id bigdata_gcp_fault_001 --cluster bigdata-gcp-fault-001 --workers 3 --zone asia-southeast1-c --force`
- `--force` bắt buộc nếu scratch/repo/cluster cùng tên đã tồn tại; `--preflight-only` chỉ kiểm tra read-only.
- Unit systemd tự discovery: DataNode `hadoop-hdfs-datanode.service`, NodeManager `hadoop-yarn-nodemanager.service`. Phải `mask && stop` để tránh Dataproc tự start lại; khôi phục `unmask && start`.

> Fault test full 25M **DONE**: Scenario A/B `OK`; Scenario C `NOT_RUN_NO_HA`. Artifact `runs/bigdata_gcp_fault_001/` và `r2:runs/bigdata_gcp_fault_001/`. Kết quả: `fault_injection_scenarios.csv`, `reports/*.txt`, `fault_read_result.json`, `fault_shuffle_result.json`.

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.

## Bằng chứng UI thật từ LIVE notebook 01 (`bigdata_gcp_003`, 2026-12-25)

Chạy full `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` LIVE (`DRY_RUN=False`, `CONFIRM_CLUSTER=True`, `BIGDATA_LIVE_STREAM=1`): **8/8 cell OK**, cluster `asia-southeast1-c`, Spark `application_1798194564146_0001` (`17:34:03 → 18:02:33`), 86 completed jobs / 155 completed stages, validation 25.000.095 dòng / 0 reject, manifest **14/14 khớp**. **9 ảnh UI thật** tại `runs/bigdata_gcp_003/screenshots/` (NameNode 3 Live Nodes / 0 under-rep, Spark History, YARN RM, GCP cluster detail, JupyterLab, Billing) + `screenshots/_redaction_check.md`. Không đổi canonical; ALS pilot anomaly không đưa vào §4.1.

## 4. Web UI phục vụ user (local, artifact-backed, 2026-12-28)
Lệnh: `python scripts/Big_Data/serve_recsys.py --run bigdata_gcp_fault_002 --port 8765` → `http://127.0.0.1:8765/`
Cache tạo lại: `python scripts/Big_Data/serving/build_serving_cache.py` (~2,5 phút, đọc `D:/recsys_data/raw/ml-25m/`).

| Endpoint | Hành vi | Nguồn thật |
|---|---|---|
| `GET /` | Form nhập `userId`, bảng 10 phim gợi ý, NDCG@10 của chính user, nút so sánh model & fallback A7 | `popular_top200.json`, `movie_titles.json`, `user_pop_mask.json`, `metrics.csv` |
| `GET /api/user?user_id=1&mode=popular_unseen` | Top-10 **MostPopular chưa đánh giá** + profile + NDCG per-user | 25.000.095 ratings, 162.541 user, `metrics.csv` 546.660 dòng |
| `GET /api/compare` | Mean NDCG@10 theo split/model + tách bạch canonical 25M / pilot anomaly | `metrics.json`, `Synthesis_Matrix.md` |
| `POST /api/fault?simulate=1` | Mô phỏng primary hỏng → đọc `replica/metrics.json`, đối chiếu SHA-256, ghi `ui_request_log.csv` | `replica_manifest.json` |

**Giới hạn trung thực:** danh sách gợi ý là baseline popularity (loại phim đã chấm), **KHÔNG phải ALS real-time**; điểm ALS/MostPopular per-user lấy từ `metrics.csv` thật. Bằng chứng ảnh: `runs/bigdata_gcp_fault_002/screenshots/09_recsys_web_ui.png`.
