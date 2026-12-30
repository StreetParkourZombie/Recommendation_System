# 🗂️ STRUCTURE PLAN — CẤU TRÚC THƯ MỤC & CONVENTIONS

> **Trạng thái đã đối chiếu (2026-12-21):** Cấu trúc báo cáo architecture-first; artifact canonical/smoke/GCP tách thư mục.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be`; smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

## 1. Cấu trúc project Big Data

```
D:\Master Exers\Big Data\Recomendation_System\
├── .gitignore                  secrets/ đã ignore
├── secrets\R2_Info.md          credential local, không commit
├── docs\
│   ├── About\Report_Structure.md       cấu trúc báo cáo môn
│   ├── Project\
│   │   ├── Main\Big_Data\              docs báo cáo (file trong index)
│   │   │   ├── report\Big_Data\        Report_Draft, TLTK, Provenance
│   │   │   ├── runs\
│   │   │   │   ├── bigdata_colab_sim_002\   17 artifact smoke
│   │   │   │   └── bigdata_gcp_001\        15 artifact GCP
│   │   │   └── MetErrors\              lỗi đã gặp + cách sửa
│   │   └── Plans\Big_Data\          chỉ docs/plan (.md)
│   │       └── Cluster_Implementation.md, Evidence_Capture_Plan.md, ...
│   ├── scripts\Big_Data\            code chạy Dataproc / fault (đã chuyển từ Plans)
│   │   ├── run_gcp_pilot.py, cluster_create.sh, cluster_run_export.sh
│   │   ├── bigdata_gcp_pipeline.py / .ipynb, colab_simulated_pipeline.ipynb
│   │   ├── fault_injection_run.py, fault_read_25m.py, fault_shuffle_25m.py
│   │   └── analysis.R, analysis_gcp.R
│   ├── scripts\generate_bigdata_notebooks.py  generator duy nhất (mẫu DL)
│   ├── src\bigdata\                 tiện ích dùng chung (live/artifacts/viz/notebook_runner)
│   └── notebooks\Big_Data\          00/01/02 + *.executed.ipynb + figures/ + logs/
│   └── References\Papers\BigData_Architecture\
│       ├── _manifest_bigdata_architecture.json
│       ├── C1/C2 PDF + bản user tải
│       └── Exploration\00--07
└── D:\recsys_data\raw\ml-25m\           raw ratings/movies/tags/genome
```

## 2. Conventions

| Quy ước | Áp dụng |
|---|---|
| Run ID | `bigdata_colab_sim_002`, `bigdata_gcp_001` — không ghi đè run lỗi |
| Số canonical | chỉ từ PPNCKH `20261126_...` |
| Số cấm | không dùng lịch sử `0,2584`, `96,1%`, `158.688`, ... |
| Tên paper | `[1] Xia`, `[2] Goyal`, `[3] Kanavos`, `[4] Chafiki`, `[5] Dahdouh` |
| CORE | xếp chuỗi hội nghị, không viết `CORE 2024 A` |
| Credential | ngoài repo, `secrets/` ignore |
| Artifact path | local repo + R2 cùng prefix `runs/<run_id>/` |

## 3. Trục báo cáo

1. System context + dataset.
2. Kiến trúc Spark/HDFS/R + sequence diagram.
3. Cấu hình Dataproc + chi phí.
4. Luồng chạy + trace A7.
5. Kết quả canonical; smoke/GCP làm phụ lục triển khai.
6. Drawbacks + cleanup.

## 4. Fault test scripts

```
docs/Project/Plans/Big_Data/Fault_Tolerance_Test_Plan.md   (plan .md)
scripts/Big_Data/
├── fault_injection_run.py       driver A/B, export, cleanup
├── fault_read_25m.py            đọc full /data/curated/ratings khi mất DataNode
└── fault_shuffle_25m.py         shuffle full 25M cho NodeManager failure
notebooks/Big_Data/02_Fault_Tolerance.ipynb  (giao diện trực quan + replay DRY-RUN)
```

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.

## Bằng chứng UI thật từ LIVE notebook 01 (`bigdata_gcp_003`, 2026-12-25)

Chạy full `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` LIVE (`DRY_RUN=False`, `CONFIRM_CLUSTER=True`, `BIGDATA_LIVE_STREAM=1`): **8/8 cell OK**, cluster `asia-southeast1-c`, Spark `application_1798194564146_0001` (`17:34:03 → 18:02:33`), 86 completed jobs / 155 completed stages, validation 25.000.095 dòng / 0 reject, manifest **14/14 khớp**. **9 ảnh UI thật** tại `runs/bigdata_gcp_003/screenshots/` (NameNode 3 Live Nodes / 0 under-rep, Spark History, YARN RM, GCP cluster detail, JupyterLab, Billing) + `screenshots/_redaction_check.md`. Không đổi canonical; ALS pilot anomaly không đưa vào §4.1.
