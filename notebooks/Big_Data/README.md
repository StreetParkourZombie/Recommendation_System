# Notebooks Big Data — điểm truy cập thống nhất

| Notebook | Mục đích | Chế độ mặc định |
|---|---|---|
| `00_Big_Data_Overview.ipynb` | Tổng quan: kiến trúc, canonical, 3 nguồn run, fault evidence | Đọc artifact, **không tốn cloud** |
| `01_Cluster_Pipeline.ipynb` | Chạy cluster thuần full 25M, stream log real-time, biểu đồ | `DRY_RUN=True` (replay `bigdata_gcp_003`) |
| `02_Fault_Tolerance.ipynb` | A/B/C recovery drill + UI + watchdog | `DRY_RUN=True` (replay `bigdata_gcp_fault_001`) |

- `scripts/Big_Data/bigdata_gcp_pipeline.ipynb` = **source notebook của job Spark thuần**
  (đồng bộ tự động từ `bigdata_gcp_pipeline.py` qua generator), **không phải fault A/B/C**.
- `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` = **orchestrator** tạo cluster + submit job
  thuần + stream log + vẽ biểu đồ; LIVE đã ra `runs/bigdata_gcp_003/` (30 file,
  cùng loại artifact với `bigdata_gcp_002` + 9 ảnh UI).
- `notebooks/Big_Data/02_Fault_Tolerance.ipynb` = A/B/C recovery drill.
- **Nguồn duy nhất để sửa/sinh lại:** `scripts/generate_bigdata_notebooks.py` (chạy `python scripts/generate_bigdata_notebooks.py --verify`).
- Code dùng chung: `src/bigdata/` (`live.py`, `artifacts.py`, `viz.py`, `notebook_runner.py`).
- Biểu đồ SVG không cần matplotlib → chạy được cả Dataproc VM lẫn local; `save_and_display()` hiển thị inline trong Jupyter và lưu vào `figures/`.
- Log real-time: `stream_command()` in từng dòng với timestamp + lưu `logs/*.log`; `run_or_replay()` phát lại artifact thật khi `DRY_RUN=True` (không bịa log).
- Bật LIVE: đổi `DRY_RUN=False` **chỉ sau** anh duyệt cluster; Scenario C cần `--run-scenario-c` + watchdog đã review/dry-run.
