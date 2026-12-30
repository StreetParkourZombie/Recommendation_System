# 🐛 PROBLEMS MET & SOLUTIONS — PYTHON / SPARK / GCLOUD (BIG DATA)

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

## 1. Local Spark không chạy được

- **Triệu chứng:** `Python worker failed to connect back` với Spark 4.2 / Python 3.14 / Windows.
- **Cách sửa:** không dùng local Spark làm bằng chứng; dùng Colab smoke và Dataproc job.
- **Kết quả:** smoke 17 artifact; GCP 15 artifact.

## 2. ALS kwargs theo version

- **Sai:** dùng `userIdCol/itemIdCol` cho Spark 3.x.
- **Đúng:** Spark 3.5.3 dùng `userCol="userId", itemCol="movieId"`.
- **Tham chiếu:** Spark 3.5 source ghi `recommendForAllUsers` trả array `(itemCol, rating)`.

## 3. `metrics.json` list

- **Triệu chứng:** `TypeError` khi gán key vào list.
- **Cách sửa:** branch `isinstance(d, list)` rồi append sentinel dict.
- **Run id:** đổi sang `bigdata_colab_sim_002` trước rerun.

## 4. Apt/pip trên Dataproc fail

- **Triệu chứng:** `Network is unreachable` khi apt; curl tới mọi external host timeout.
- **Cách sửa:** tải deb local → GCS → master `dpkg -i`; dùng R base graphics thay ggplot2.
- **Boto3:** không cài được; bỏ ý định dùng boto3 trong job.

## 5. `gcloud dataproc ssh` không tồn tại

- **Triệu chứng:** `Invalid choice: 'ssh'` trên SDK 596.
- **Cách sửa:** `gcloud compute ssh <cluster>-m --zone=... --tunnel-through-iap`.
- **Thêm:** host key lần đầu tự sinh; SSH key gcloud được tạo local.

## 6. Bash path có dấu cách

- **Triệu chứng:** `'C:\Users\PC\AppData\Local\Google\Cloud' is not recognized...`.
- **Cách sửa:** dùng Python `subprocess.run([GC, ...])` thay vì lắm chuỗi bash.

## 7. Zone stockout

- **Triệu chứng:** `ZONE_RESOURCE_POOL_EXHAUSTED` ở `asia-southeast1-a`.
- **Cách sửa:** bỏ `--zone`, để Dataproc regional placement; cluster rơi vào `asia-southeast1-c`.
- **Kết quả:** cluster chạy, RF=3.

## 8. Idle deletion xoá cluster lúc stage

- **Triệu chứng:** instance not found khi đang copy file sau ~30 phút không có job.
- **Nguyên nhân:** `--delete-max-idle=30m`.
- **Cách sửa:** dùng `--delete-max-idle=0` trong lúc setup/chạy; TTL 12h; xoá tay sau export.

## 9. ALS pilot anomaly

- **Triệu chứng:** ALS NDCG@10 gần 0 trên cả 3 split; MostPopular hợp lý.
- **Đã loại:** giả thuyết `itemId` vs `movieId` (Spark docs xác nhận field = itemCol).
- **Chưa kết luận:** cần debug mẫu `recs` vs `rel`. Không sửa canonical table, không đoán root cause trong báo cáo.

## 10. Dataproc tự khởi động lại daemon & MIG auto-repair

- `gcloud compute instances stop bigdata-gcp-fault-001-w-0` → Dataproc tạo worker thay thế, `Live datanodes 3 → 4`. Đây là VM-level auto-repair, không phải DataNode failure.
- `sudo systemctl stop hadoop-hdfs-datanode.service` → daemon tự active lại, `w-0` vẫn trong `Live datanodes`.
- Sửa: tự discovery unit bằng `systemctl list-units`, rồi `systemctl mask <unit> && systemctl stop <unit>`; xác nhận `ACTIVE=inactive`; hồi phục `unmask && start`. Áp dụng cả `hadoop-yarn-nodemanager.service`.

## 11. Plink rc=3221225477 intermittently trên Windows

- `gcloud compute ssh` qua `gcloud.cmd`/Plink có thể crash `rc=3221225477` dù stdout remote đúng (`ACTIVE=failed`).
- Cách sửa: retry ssh tối đa 3 lần; chỉ fail nếu `ACTIVE=active`. `pgrep -fc` với pattern đầy đủ có thể match cả shell, không dùng làm tiêu chí chặn.

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.

## 12. Lỗi notebook 01 gọi sai flag run_gcp_pilot.py (2026-12-25)
- Khi chạy LIVE lần đầu: `run_gcp_pilot.py: error: unrecognized arguments: --workers 3 --zone asia-southeast1-c`.
- Nguyên nhân: `run_gcp_pilot.py` chỉ nhận `--run-id`, `--cluster`, `--force`, `--preflight-only`, `--skip-cleanup`; topology 1 master + 3 worker và regional placement đã chốt cứng trong driver (khác `fault_injection_run.py` nhận `--workers/--zone`).
- Sửa: bỏ `--workers/--zone` khỏi `run_cmd` trong `01_Cluster_Pipeline.ipynb` / `build_notebooks.py`; giữ `--skip-cleanup` khi `CONFIRM_CLEANUP=False` để chụp UI.

## 14. Token OAuth lọt vào log streaming (2026-12-25)
- Khi bật `BIGDATA_LIVE_STREAM=1`, `sh()` in cả stdout của `gcloud auth print-access-token` → token `ya29...` lọt vào log/notebook output. Đã dừng ngay tiến trình `proc_2811e5bdfe68` (chưa kịp tạo cluster), xoá token khỏi `logs/01_preflight.log`, `01_override_check.ipynb`, `01_Cluster_Pipeline.live.executed.ipynb`.
- Sửa `sh()`: nếu lệnh chứa `print-access-token` → chỉ in `[REDACTED]`; mọi dòng khác đi qua regex che `ya29...` và `Bearer ...`. Không bao giờ lưu credential vào artifact.

## 15. Preflight chặn bởi scratch rỗng (2026-12-25)
- Sau lần create lỗi, `scratch/gcp_runs/bigdata_gcp_003/` còn tồn tại nhưng **0 file**; preflight (không `--force`) báo `Resource/artifact cùng tên đã tồn tại`.
- Sửa `run_gcp_pilot.py`: chỉ coi là tồn tại khi thư mục có file (`any(iterdir())`); xoá thư mục rỗng. Không đụng artifact thật.

## 16. Preflight chặn khi chạy lại notebook 01 sau LIVE thành công (2026-12-25)
- Anh chạy lại `01_Cluster_Pipeline.executed.ipynb` với `DRY_RUN=False` trên cùng run `bigdata_gcp_003` → `AssertionError: Preflight thất bại`. Log `logs/01_preflight.log` cho thấy `RuntimeError: Resource/artifact cùng tên đã tồn tại. Dùng --force...` (đúng guard; **không tạo cluster**, không đụng artifact).
- Sửa notebook: thêm `ALLOW_OVERWRITE=False`; `pre_cmd`/`run_cmd` chỉ thêm `--force` khi `ALLOW_OVERWRITE=True` (trước đó `run_cmd` luôn `--force`, còn `pre_cmd` không). Hướng dẫn: xem lại giữ `DRY_RUN=True`; LIVE mới đổi sang `bigdata_gcp_fault_003`; chỉ bật `ALLOW_OVERWRITE=True` nếu muốn ghi đè 002.

## 17. Generator notebook Big Data & chú thích đầy đủ (2026-12-25)
- Nguồn duy nhất: `scripts/generate_bigdata_notebooks.py` (mẫu `Deep Learning/scripts/generate_jupiter_notebooks.py`), 3 loại cell: Markdown tổng quan, Markdown lý thuyết, Code có comment từng khối.
- Chạy `python scripts/generate_bigdata_notebooks.py --verify` → sinh 3 `.ipynb`, tự DRY-RUN ra 3 `.executed.ipynb`, đồng bộ comment vào `01_Cluster_Pipeline.live.executed.ipynb` **mà giữ nguyên 8 output LIVE**.
- `src/bigdata/build_notebooks.py` chỉ là wrapper tương thích ngược; sửa nội dung ở generator, đừng sửa tay 7 file `.ipynb`.

## 18. Phân biệt job thuần vs fault test & đồng bộ pipeline notebook (2026-12-25)
- `scripts/Big_Data/bigdata_gcp_pipeline.py` / `.ipynb` = **job Spark thuần** (ingest → validate → curated → gold 3 split → ALS/MostPopular → A7 artifact-level `primary_corrupt` fallback → R → GCS staging). **Không** kill DataNode/NodeManager/NameNode. A7 `fault_injection_log.csv` là lỗi mô phỏng ở mức artifact, không phải A/B/C.
- `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` là **orchestrator chạy pipeline thuần**; dù cluster đặt tên `bigdata-gcp-003` (theo plan thu thập evidence), nội dung LIVE của nó là pipeline thuần, đã sinh `runs/bigdata_gcp_003/` 30 file cùng loại artifact với `bigdata_gcp_002` + 9 ảnh UI. Fault A/B/C nằm ở `bigdata_gcp_fault_001` / `02_Fault_Tolerance.ipynb`.
- Generator `scripts/generate_bigdata_notebooks.py` giờ thêm `sync_pipeline_notebook()` → sinh `bigdata_gcp_pipeline.ipynb` từ `.py` (tách theo `# %%`), đã verify py/nb khớp 100%, 15 cell.

## 19. Đổi tên run thuần tránh nhầm fault (2026-12-26)
- `bigdata_gcp_fault_002` / `bigdata-gcp-fault-002` (pipeline thuần + 9 ảnh UI) → **`bigdata_gcp_003` / `bigdata-gcp-003`** cả repo + R2. Giữ nguyên byte 14 artifact đã ký hash; `run_summary.json` ghi `renamed_from`, thêm `RENAME_NOTE.md`. Tên `bigdata_gcp_fault_002` nhường lại cho fault A/B/C thật.
- Generator 01→`bigdata_gcp_003`, 02→`bigdata_gcp_fault_002`, `run_gcp_pilot.py` default→`bigdata_gcp_003`.

## 20. Preflight lặp lại sau khi đổi tên sang 003 (2026-12-26)
- Sau khi đổi run thuần sang `bigdata_gcp_003`, anh bật `DRY_RUN=False` + `CONFIRM_CLUSTER=True` trên cùng `003` → preflight lại chặn `Resource/artifact cùng tên đã tồn tại` (cluster `bigdata-gcp-003` NOT_FOUND, nhưng `runs/bigdata_gcp_003` có 31 file). Không tạo cluster, không đụng artifact.
- Sửa notebook 01: in 12 dòng cuối `logs/01_preflight.log` + thông báo rõ "đổi sang `bigdata_gcp_004`/`bigdata-gcp-004` (đã verify trống) hoặc bật `ALLOW_OVERWRITE=True` nếu muốn ghi đè 003". Cập nhật markdown hướng dẫn 003/004.

## 21. Preflight notebook 02 chặn bởi scratch của run thuần 003 (2026-12-26)
- Log `logs/02_preflight.log` 11:11:25: `bigdata-gcp-fault-002` NOT_FOUND, repo `runs/bigdata_gcp_fault_002` không có, nhưng `scratch/gcp_runs/bigdata_gcp_fault_002` còn **20 file scratch của lần LIVE thuần** (job `2967f39c8cf64d389f25a0e3b7778f2d` / sau đổi tên thành `bigdata_gcp_003`) → guard chặn.
- Đã gộp/dời scratch đó sang `scratch/gcp_runs/bigdata_gcp_003`, sửa `fault_injection_run.py` chỉ chặn scratch/repo khi có file (`any(iterdir())`) + kiểm tra thêm `fault_namenode_recovery.py`.
- Notebook 02 bổ sung 4 cổng giống notebook 01: `DRY_RUN`, `CONFIRM_CLUSTER`, `CONFIRM_CLEANUP` (mặc định `False` → `--skip-cleanup` giữ cluster chụp UI), `ALLOW_OVERWRITE` (`--force` chỉ khi bật); assert preflight in 12 dòng cuối log + gợi ý đổi sang `bigdata_gcp_fault_003`. Verify preflight rc0, `--verify` 3/3 OK.

## 22. CONFIRM_CLEANUP=True làm mất --skip-cleanup ở notebook 02 (2026-12-26)
- Anh bật `CONFIRM_CLEANUP=True` khi chạy LIVE 02 → notebook bỏ `--skip-cleanup` → `fault_injection_run.py:122` chặn: `--run-scenario-c bắt buộc đi kèm --skip-cleanup để giữ cluster nếu rollback fail-closed`. Dừng trước khi tạo cluster; `clusters list`, scratch, repo đều rỗng.
- Sửa semantics notebook 02: **driver luôn** truyền `--skip-cleanup` (bất kể `CONFIRM_CLEANUP`); `CONFIRM_CLEANUP` chỉ bật lệnh xoá cluster ở cell 5 sau khi chụp UI. Cập nhật bảng cổng + cảnh báo in ra. Generator `--verify` 3/3 OK.

## 23. UnicodeEncodeError cp1252 giết driver giữa Scenario A (2026-12-26)
- Log `logs/02_fault_tolerance.log` 12:05:34: baseline full 25M xong, vừa lúc stop DataNode thì `run_gcp_pilot.py:sh()` gọi `print(...)` dính `UnicodeEncodeError: 'charmap' codec can't encode character '\u2192'` (Jupyter Windows khởi động stdout ở cp1252, không phải UTF-8) → driver chết trước A/B/C & export. Cell 5 (`CONFIRM_CLEANUP=True`) xoá cluster lúc 12:06:47; chỉ còn 4 file scratch baseline.
- Sửa `run_gcp_pilot.py` (dùng chung cho fault driver): `sys.stdout/stderr.reconfigure(encoding="utf-8", errors="replace")` lúc import + `_safe_print()` fallback ASCII; đổi mũi tên `→` sang `->`; tương tự ở `src/bigdata/live.py` và SETUP notebook.
- Thêm SSH warm-up `stdin_data="y\n"` trên master để Plink không nhắc host key lẫn log. Archive scratch dở sang `scratch/gcp_runs/_aborted_bigdata_gcp_fault_002_20261226_1205/`; preflight `bigdata_gcp_fault_002` RC0.
- Test cp1252 parent + UTF-8 reconfigure: **RC0**. Generator `--verify` 3/3 OK.

## 24. PermissionError khi Scenario C ghi /tmp/runs/<RUN>/reports (2026-12-26)
- Anh chạy xong baseline + A + B (Spark UI xác nhận 3 app DONE) nhưng dừng ở C: `fault_namenode_recovery.py:90 PermissionError: [Errno 13] Permission denied: '/tmp/runs/bigdata_gcp_fault_002/reports'` — thư mục do pipeline tạo thuộc `root`, SSH user không mkdir được → driver chết trước bước export nên repo/R2 không có run 002.
- Sửa helper dùng `/tmp/nn_recovery_<RUN>/reports` (user-owned), `sudo chmod 644` sau `fetchImage`, upload từng file `c_*` lên GCS. Thêm `scripts/Big_Data/resume_fault_c_export.py` để chạy tiếp C + kéo reports + export **trên cluster đang sống**, không chạy lại A/B.
- Kết quả chốt: A OK (3/0 → 2/1023/0 → 3/0, read 25.000.095), B OK (Spark UI job 4 failed tasks → job 5 thành công), C `EXPECTED_LIMITATION_RECOVERY_OK` (hdfs -ls rc=1, ConnectionRefused; restart 3/0). 6 ảnh UI thật, manifest 14/14 khớp, repo/R2 49/51 file; cluster đã xoá.

## 25. Web UI mode=global: `not enough values to unpack (expected 3, got 2)` (2026-12-28)
- `serve_recsys.py:Store.recommend()` gán `recs = self.pop[:10]` (tuple 2 phần tử `movieId,count`) nhưng vòng lặp render mở `for i,(m,c,t) in enumerate(recs)` → ValueError khi anh chọn "MostPopular (toàn cục)".
- Sửa: map `self.pop[:10]` sang 3-tuple `(mid, cnt, titles[mid])`. Restart server, verify `/api/user?user_id=1&mode=global` và `mode=popular_unseen` đều trả 10 phim đầy đủ title.
