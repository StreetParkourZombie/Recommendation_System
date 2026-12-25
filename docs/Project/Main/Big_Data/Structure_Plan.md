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
│   │   └── Plans\Big_Data\
│   │       ├── Cluster_Implementation.md
│   │       ├── cluster_create.sh
│   │       ├── cluster_run_export.sh   fallback headless
│   │       ├── bigdata_gcp_pipeline.py
│   │       ├── bigdata_gcp_pipeline.ipynb
│   │       ├── analysis.R
│   │       └── analysis_gcp.R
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
docs/Project/Plans/Big_Data/
├── Fault_Tolerance_Test_Plan.md
├── fault_injection_run.py       driver A/B, export, cleanup
├── fault_read_25m.py            đọc full /data/curated/ratings khi mất DataNode
└── fault_shuffle_25m.py         shuffle full 25M cho NodeManager failure
```
