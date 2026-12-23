# 📚 API REFERENCE — BIG DATA RECOMMENDER SYSTEM

> **Trạng thái đã đối chiếu (2026-12-21):** Không có REST/Flask thật. Lớp serving là hàm `get_metrics` mô phỏng; GCP Jupyter/Spark UI chỉ dùng quan sát và cluster đã xoá.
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

> ⚠️ Đây là request-path simulation, không phải HTTP service. Không viết "REST API deployed" trong báo cáo.

## 2. CLI và external endpoint

| Thành phần | Lệnh/endpoint | Trạng thái |
|---|---|---|
| Tạo cụm | `bash docs/Project/Plans/Big_Data/cluster_create.sh` | review-only; đã dùng bản tương đương regional |
| Submit job | `gcloud dataproc jobs submit pyspark ...` | dùng cho `bigdata_gcp_001`; job DONE |
| Quan sát | Jupyter / Spark History / YARN RM qua Component Gateway | từng dùng; URL nay không active |
| Artifact | `r2:runs/bigdata_gcp_001/` | 15 object, flat prefix |
| Credential R2 | `secrets/R2_Info.md` local, `secrets/` đã ignore | không đưa vào repo/chat |

## 3. Gotcha

- Spark 3.5.3 dùng `ALS(userCol=..., itemCol=...)`. Không dùng `userIdCol/itemIdCol` cho Spark 3.x.
- `metrics.json` là **array**; fault injection phải append sentinel dict, không gán key chuỗi.
- VM Dataproc không có outbound internet: không gọi R2 trực tiếp từ job; artifact đi staging bucket → local → rclone.

Xem chi tiết: [Architecture.md](Architecture.md), [ConnectionInformation.md](ConnectionInformation.md), [MetErrors/python.md](MetErrors/python.md).
