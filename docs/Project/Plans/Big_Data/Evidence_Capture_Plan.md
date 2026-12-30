# 📸 PLAN THU THẬP BẰNG CHỨNG TRỰC QUAN — FAULT TOLERANCE A/B/C + UI

> **Trạng thái:** **PLAN ONLY (2026-12-25)** — chờ anh duyệt rồi mới tạo cluster / chạy.
> **Mục tiêu:** chạy lại A/B từ đầu + thêm **C dạng NameNode restart/recovery drill**, đồng thời chụp **UI/ảnh GCP thật**, biểu đồ từ artifact thật và log đầy đủ để điền vào `docs/About/Report_Structure.md`.
> **Mapping dự kiến:** bảng mục §2 dưới đây đối chiếu với `Report_Structure.md` hiện tại (Chương 4 chỉ có `4.1...4.4...` chưa đặt tên); sẽ đồng bộ lại khi cấu trúc mục Chương 4 chốt.
> **Nguyên tắc cứng:** bám `Synthesis_Matrix.md` §2 (1 master + 3 worker, RF=3, A7); **không HA/failover**, **không Secondary NameNode**, **không đổi canonical table**, **không gộp số pilot vào bảng hiệu năng**, **không dùng số ALS pilot anomaly**. `bigdata_gcp_fault_001` giữ nguyên làm baseline đã verify; run mới dùng ID riêng.

---

## 1. Thông tin run mới (review-only)

| Thành phần | Giá trị |
|---|---|
| Run ID | `bigdata_gcp_003` |
| Cluster | `bigdata-gcp-003` |
| Topology | 1 master `e2-standard-4` 50 GB + 3 worker `e2-highmem-2` 30 GB, `pd-balanced`, image `2.2.90-debian12` |
| Region / zone | `asia-southeast1`, ép `--zone=asia-southeast1-c` để tránh stockout `asia-southeast1-a` |
| HDFS / Spark | `dfs.replication=3`, block 128 MiB; driver/executor 6g, 2 core; bật `spark.eventLog.enabled=true` |
| Optional | `JUPYTER` + Component Gateway (bắt buộc để chụp UI) |
| Guardrail | `--skip-cleanup` (giữ cluster đến khi chụp xong), TTL `--delete-max-age=12h`, `--delete-max-idle=0`, `atexit` vẫn báo nếu abort |
| Budget | alert `bigdata-recsys-pilot-600kVND` (alerts-only, không cap) |
| Ước chi phí | ~10 vCPU ~`$0.61/giờ` → 45 phút ~`$0.46`, 1 giờ ~`$0.61` |
| Workload | **FULL MovieLens 25M** (25.000.095 dòng), không sample, không chạy lại 5 baseline canonical |

**Preflight (read-only, không `--force`):**
```bash
python "D:/Master Exers/Big Data/Recomendation_System/scripts/Big_Data/run_gcp_pilot.py" \
  --run-id bigdata_gcp_003 --cluster bigdata-gcp-003 --preflight-only
```
Kiểm tra: auth `master-degree-518211`, quota `CPUS/INSTANCES` đủ, budget alert còn, `clusters list` rỗng, rclone + GCS staging OK.

---

## 2. Ánh xạ evidence ↔ `Report_Structure.md`

| Mục báo cáo | Nội dung cần | Evidence thu được ở run 002 |
|---|---|---|
| **1.1 / 1.2** Giới thiệu, nội dung | Đề tài, pipeline, A7 | `02_cluster_overview.png`, `04_jupyter_notebook.png`, `bigdata_architecture_overview.png` |
| **1.3** Giới hạn / phạm vi | 1 master + 3 worker, RF=3, KHÔNG HA | `01_gcp_cluster_detail.png`, `03_gce_vm_instances.png`, C `NOT HA` row |
| **1.4** Phương pháp | Ingest → curated → gold → Spark → R | `04_jupyter_notebook.png`, `05_spark_history_dag.png`, `run_manifest.json` |
| **2.1 / 2.3** Công nghệ, tồn đọng | Stack rút gọn vs P10 | `screenshots/06_hdfs_namenode_ui.png`, `03_Gap_and_Contribution_Map.md` (đã sửa mục 4) |
| **3.1 / 3.3** Pipeline + Sequence Diagram | Sơ đồ 6 tầng + luồng lỗi | `bigdata_architecture_overview.png`, `bigdata_architecture_faults.png`, sequence §3.3 (có sẵn) |
| **3.2 / 3.4** Độ đo | NDCG@10, R Wilcoxon | **dùng hình canonical đã verify** (ghi source run + hash), **không** lấy NDCG từ fault-run 002; `metrics.csv`/`wilcoxon_summary.csv` của baseline pipeline chỉ lưu nội bộ, đánh dấu pilot anomaly |
| **4.1** Kết quả canonical | Bảng 5 baseline 25M | **giữ nguyên canonical**, không lấy số pilot |
| **4.2** Chi phí / thời gian | VM + Dataproc fee | `01_gcp_cluster_detail.png`, `11_billing_budget.png`, bảng `$0.61/giờ` |
| **4.x (dự kiến 4.3)** Thực nghiệm chịu lỗi | A/B/C có ảnh + log | `figures/fault_tolerance_timeline_v2.png`, `07_hdfs_2_datanodes.png`, `08_spark_history_b_retry.png`, `09_yarn_rm_app.png`, `10_c_hdfs_unavailable.png`, `12_c_recovered.png`, `reports/*.txt`, `reports/spark_eventlog/` |
| **4.4** So sánh bài báo | 5 TLTK + gap | `Synthesis_Matrix.md`, `TLTK_Big_Data.tex` |
| **5.1 / 5.2** Kết luận, hướng mở rộng | A/B pass 1 lần, C recovery không HA | `run_summary.json`, `fault_injection_scenarios.csv`, `evidence_index.md` |
| **Phụ lục** | Truy vết đầy đủ | `evidence_index.md` (SHA256), `reports/`, `screenshots/`, `r2_list.txt` |

---

## 3. Danh mục ảnh / biểu đồ / log cần chụp

Thư mục đích: `docs/Project/Main/Big_Data/runs/bigdata_gcp_003/`

### 3.1 Ảnh UI thật (Chrome/Edge đã đăng nhập Google; qua Cloud Console → Dataproc → **Web interfaces**)

| File | Nơi chụp | Thời điểm | Dùng cho |
|---|---|---|---|
| `screenshots/01_gcp_cluster_detail.png` | Console → Dataproc → cluster detail (1 master + 3 worker, image, properties) | Baseline | §1.3, §4.2 |
| `screenshots/02_cluster_overview.png` | Console → Dataproc → cluster list | Baseline | §1.1 |
| `screenshots/03_gce_vm_instances.png` | Console → Compute Engine → VM instances (`-m`, `-w-0/1/2`) | Baseline | §1.3 |
| `screenshots/04_jupyter_notebook.png` | Component Gateway → JupyterLab (source `bigdata_gcp_pipeline.ipynb`) | Baseline | §1.4 |
| `screenshots/05_spark_history_dag.png` | Spark History Server → baseline job DAG / stages / executors | Sau baseline pipeline | §1.4, §3.1 |
| `screenshots/06_hdfs_namenode_ui.png` | HDFS NameNode `dfshealth.html` (Live Nodes = 3) | Baseline | §2.1, §4.3 |
| `screenshots/07_hdfs_2_datanodes.png` | HDFS NameNode UI hoặc `hdfs dfsadmin -report` terminal trong Jupyter | **Trong lúc A** (`Live datanodes=2`, `Missing=0`, `under-replicated>0` — **ghi số thực tế**) | §4.x |
| `screenshots/08_spark_history_b_retry.png` | Spark History Server → app shuffle B (Stages/Executors, lost executor / retry) | **Trong/sau B** | §4.3 |
| `screenshots/09_yarn_rm_app.png` | YARN ResourceManager → app `application_...` `FINISHED/SUCCEEDED` | Sau B | §4.3 |
| `screenshots/10_c_hdfs_unavailable.png` | NameNode UI lỗi / `hdfs dfs -ls /` trả lỗi khi NameNode stopped | **Trong lúc C** | §4.3, §5.1 |
| `screenshots/11_billing_budget.png` | Console → Billing → Budgets (`bigdata-recsys-pilot-600kVND`) | Bất kỳ | §4.2 |
| `screenshots/12_c_recovered.png` | NameNode UI + `dfsadmin -report` sau restart (3 DataNode, 0 under) | Sau C | §4.3 |

> **Login wall:** nếu trình duyệt yêu cầu đăng nhập/2FA Google, em dừng và nhờ anh đăng nhập tay. Tuyệt đối không tự nhập mật khẩu/OTP. Không dùng ảnh dựng lại thay ảnh chụp UI.

### 3.2 Biểu đồ vẽ từ artifact thật (có nhãn "không phải screenshot UI")

| File | Dữ liệu nguồn |
|---|---|
| `figures/fault_tolerance_timeline_v2.png` | `reports/pre_report.txt`, `post_stop_report.txt`, `post_restart_report.txt`, `fault_read_result.json`, `fault_shuffle_result.json`, `c_recovery_report.txt` — gồm 3 trạng thái A + B + C recovery |
| `figures/under_replicated_bars.png` | **Số thực tế đo được ở run 002** (KHÔNG hardcode `1023` của run 001): baseline `3/0` → A `2/under>0/missing=0` → recovery `3/0` → C `unavailable → 3/0` |
| *(không sinh lại NDCG trong run 002)* | Dùng `ndcg_by_split.png` canonical đã verify, ghi rõ source run + hash. Nếu pipeline baseline vẫn sinh `figures/ndcg_by_split.png`, chỉ lưu nội bộ và gắn nhãn **pilot anomaly — không đưa vào báo cáo §4.1** |

### 3.3 Log / metadata bắt buộc

- `reports/pre_report.txt`, `post_stop_report.txt`, `post_restart_report.txt` (A)
- `reports/read_during_failure_driver_output.txt`, `fault_read_result.json`
- `reports/yarn_running_before_kill.txt`, `yarn_after_kill.txt`, `nodemanager_shuffle_driver_output.txt`, `fault_shuffle_result.json`
- `reports/spark_eventlog/` — copy event log từ `gs://<staging>/spark-logs/` hoặc `spark.eventLog.dir`; ưu tiên có `SparkListenerExecutorRemoved` / `SparkListenerTaskEnd` để trả lời đúng nhận xét của ChatGPT về attempt-level retry
- `reports/c_metadata_snapshot.json` (SHA256 của `fsimage` từ `hdfs dfsadmin -fetchImage`)
- `reports/c_hdfs_unavailable.json` + `reports/c_hdfs_unavailable.txt` (**timestamp, returncode, stdout, stderr, service_state** riêng biệt), `reports/c_unit_status.txt`, `reports/c_recovery_report.txt` (`dfsadmin -report` 3/0)
- `environment.json`: gcloud SDK version, image `2.2.90-debian12`, cluster properties, region/zone, `git rev-parse HEAD` + hash `git status --porcelain` (repo đang dirty, **không commit**), hash script/notebook/config, lệnh chạy, timestamp UTC+7
- `screenshots/_redaction_check.md`: xác nhận đã che project ID/email/URL token/bucket/billing nhạy cảm trước khi dán báo cáo
- `fault_injection_scenarios.csv` (3 dòng A/B/C, schema union; C `status=EXPECTED_LIMITATION_RECOVERY_OK`)
- `browser_endpoints.json` (URL UI trước cleanup)
- `run_manifest.json` (sinh **sau** mọi append journal; phân biệt `job_artifacts` hash và `run_files` inventory)
- `run_summary.json`, `evidence_index.md` (SHA256 toàn bộ file quan trọng), `r2_list.txt`

---

## 4. Thay đổi code cần làm trước khi chạy (chưa áp dụng ở bản plan này)

1. **`fault_injection_run.py`**
   - Thêm `--run-scenario-c` (mặc định tắt).
   - Thêm helper `fault_namenode_recovery.py`:
     - `sudo -u hdfs hdfs dfsadmin -fetchImage /tmp/nn_snapshot` → copy lên GCS staging → ghi SHA256 vào `reports/c_metadata_snapshot.json`.
     - **Auto-discover fail-closed trước khi stop**: từ danh sách `systemctl list-units --type=service --all \| grep -E "hdfs.*namenode" \| grep -v -E "secondary\|zkfc\|journal"` phải tìm **đúng 1 unit**; nếu **0 hoặc >1 unit → DỪNG, không stop**, ghi `reports/c_unit_discovery.json`. Ghi unit duy nhất vào `reports/c_unit_status.txt` và truyền làm `$NN_UNIT`.
     - **Watchdog rollback độc lập trên master (bắt buộc trước khi stop)**: thư mục marker riêng theo run `MDIR=/tmp/nn_watchdog_${RUN_ID}/`; **xóa sạch và tạo lại trước mỗi run** (`rm -rf "$MDIR" && mkdir -p "$MDIR"`) để marker cũ không làm watchdog bỏ qua recovery. Upload `nn_rollback_watchdog.sh` qua GCS, khởi chạy bằng `nohup setsid sudo bash /tmp/nn_rollback_watchdog.sh "$NN_UNIT" "$MDIR" >/tmp/nn_watchdog.log 2>&1 &` (hoặc `systemd-run --unit=nn-fault-watchdog`), ghi PID vào `reports/c_watchdog.json`.
       - **Timeout tính từ lúc watchdog KHỞI ĐỘNG (20 phút), KHÔNG phụ thuộc `STOP_ACK`.** `STOP_ACK` chỉ là marker thông tin. Nếu trong 20 phút kể từ startup **không** thấy `$MDIR/RECOVERY_DONE` (driver exception / SSH chết trước khi kịp ghi marker / process bị ngắt) hoặc `systemctl is-active "$NN_UNIT"` không về `active`, watchdog **luôn** chạy `unmask && start "$NN_UNIT"` rồi poll `hdfs dfsadmin -report` tới 3 DataNode/under 0.
       - Ghi `$MDIR/WATCHDOG_EXIT` + `reports/c_watchdog_result.json` rồi **thoát**. Driver chỉ ghi `$MDIR/RECOVERY_DONE` sau khi tự verify 3/0, sau đó đợi `WATCHDOG_EXIT` và xác nhận PID watchdog đã dừng (`kill -0` false) → `reports/c_watchdog_exit.json` **trước** T6/T7.
       - Bắt buộc `--run-scenario-c` đi kèm `--skip-cleanup` để `atexit` không xoá cluster khi lỗi.
     - **Bắt exit code có cấu trúc, không inline `$?`**: helper `fault_namenode_recovery.py` chạy `subprocess.run(["hdfs","dfs","-ls","/"], capture_output=True, text=True)` ngay trên master, ghi `reports/c_hdfs_unavailable.json` với các trường riêng `timestamp_utc7`, `command`, `returncode`, `stdout`, `stderr`, `service_state` (`systemctl is-active <NN_UNIT>`), và bản text `reports/c_hdfs_unavailable.txt`. Tránh `$?` trong chuỗi lệnh qua `gcloud.cmd`/bash Windows dễ bị expand nhầm. **Dry-run test capture lỗi bằng lệnh giả trước khi chạy C thật.** UI lỗi chỉ là minh hoạ.
     - Chụp UI `10_c_hdfs_unavailable.png` **trước** khi restart.
     - `sudo systemctl unmask "$NN_UNIT" && sudo systemctl start "$NN_UNIT"` — dùng đúng biến đã discover. Poll `hdfs dfsadmin -report` tới 3 DataNode/under 0, ghi `RECOVERY_DONE`, chụp `12_c_recovered.png`.
     - **Fail-closed:** nếu sau rollback watchdog/driver vẫn không xác nhận NameNode `active` + 3 DataNode/under 0 → **DỪNG TOÀN BỘ, giữ cluster (`--skip-cleanup`), báo anh xử lý tay**; không chạy tiếp cleanup tự động hay bước nào khác.
     - Ghi dòng C vào `fault_injection_scenarios.csv` với `status=EXPECTED_LIMITATION_RECOVERY_OK`, `ha=false`.
   - Giữ `--skip-cleanup`; không tự xoá cluster khi còn chờ chụp.
   - Sửa `run_manifest.json`: sinh sau `journal.ndjson` dòng `finished`; tách `job_artifacts` (hash 14 file) và `run_files` (inventory toàn bộ), không tái diễn lệch hash như run 001.
2. **Thêm `capture_ui.py`** (review-only): đọc `browser_endpoints.json`, mở từng URL bằng browser tool/CDP, lưu `screenshots/*.png`, in danh sách file đã chụp; dừng nếu gặp login wall.
3. **Bật Spark event log** khi submit job: `--properties=spark.eventLog.enabled:true,spark.eventLog.dir:gs://<staging>/spark-logs/`; sau B copy event log về `reports/spark_eventlog/`.
4. **Thêm `make_evidence_charts.py`**: vẽ 2 biểu đồ PIL từ file `reports/*.txt` + `*.json`, ghi rõ nguồn và nhãn "không phải screenshot UI".

---

## 5. Trình tự chạy (khi anh gật)

| Bước | Hành động | Gate |
|---|---|---|
| T0 | Preflight read-only + verify `clusters list` rỗng | RC0 |
| T1 | Tạo `bigdata-gcp-003` `--skip-cleanup`, stage raw/code từ GCS, lưu `browser_endpoints.json` | Cluster UP |
| T2 | Chạy baseline `bigdata_gcp_pipeline.py` full 25M + R; chụp `01–06`, Spark event log | 3 DataNode/0 under |
| T3 | **Scenario A**: `mask && stop hadoop-hdfs-datanode.service` trên `w-0`; chụp `07`; read full 25M; `unmask && start` | `Live datanodes = 2`, `Missing = 0`, `under-replicated > 0` (**ghi số thực tế**), read 25.000.095 dòng `DONE` → `3/0` |
| T4 | **Scenario B**: `mask && stop hadoop-yarn-nodemanager.service` trên `w-1`; chụp `08–09`; copy event log; restart NM | **Tối thiểu**: app ID + YARN `FINISHED/SUCCEEDED` + driver `Lost|Retrying|FetchFailed` + 25.000.095 dòng. **Để nhận "retry thành công"**: event log có `SparkListenerExecutorRemoved` rồi `SparkListenerTaskEnd` thành công ở attempt sau; nếu thiếu, chỉ viết "job hoàn tất sau executor loss" |
| T5 | **Scenario C recovery drill**: discover **đúng 1** `$NN_UNIT` (fail-closed) → `fetchImage` snapshot → dọn `$MDIR` → **start watchdog độc lập (timeout 20 phút từ lúc khởi động)** → `STOP_ACK` (chỉ thông tin) → `mask && stop "$NN_UNIT"` → capture JSON lỗi → chụp `10` → `unmask && start "$NN_UNIT"` → verify → `RECOVERY_DONE` → đợi `WATCHDOG_EXIT` + confirm PID dừng → chụp `12` | unavailable → 3/0; **KHÔNG HA**; nếu rollback không xác nhận → dừng, giữ cluster |
| T6 | `make_evidence_charts.py`, `evidence_index.md`, sync repo + R2, verify `rclone ls` | local == R2 |
| T7 | Ghi **thời gian thực create→delete** (và chi phí thực nếu đọc được từ Billing; không ước thành sự thật), **xoá cluster tay**, xác nhận `gcloud dataproc clusters list` rỗng | Không còn resource; có người chịu trách nhiệm T7 |

---

## 6. Rủi ro & giới hạn ghi trong báo cáo

- `ZONE_RESOURCE_POOL_EXHAUSTED` → ép `asia-southeast1-c`; nếu vẫn lỗi, dừng báo anh, không tự đổi vùng khác.
- **Redaction ảnh:** trước khi lưu/dán báo cáo, kiểm tra project ID, email, URL Component Gateway có token/query, bucket/path nhạy cảm và billing; che hoặc cắt bỏ, không bao giờ chụp credentials. Budget alert là **cảnh báo, không phải hard cap**.
- IAP/Plink transient `rc=3221225477` / `Remote side unexpectedly closed network connection` → `ssh_out` retry 5 lần (đã có).
- Dataproc auto-restart daemon → luôn `mask && stop`; `ACTIVE=failed` là đủ, không dùng `pgrep -fc` làm tiêu chí.
- `--skip-cleanup` giữ cluster → **bắt buộc xoá tay ở T7**, TTL 12h chỉ là safety net.
- C là **recovery có truy vết**, không phải HA; không viết "failover", không thêm Secondary NameNode.
- A/B/C pass trên **một lần chạy mỗi scenario**; không tuyên bố availability liên tục, scalability hay speedup.
- Canonical 25M và bảng 5 baseline **không đổi**; số GCP pilot chỉ nằm ở §4.3/phụ lục.

---

## 7. Cổng duyệt

- [ ] Anh duyệt plan này + chi phí ~`$0.6/giờ`.
- [ ] Em implement 4 mục §4 (code review-only, `bash -n` / `py_compile`), báo lại trước khi chạy.
- [ ] Review + **dry-run test capture exit code, fail-closed discovery & watchdog rollback** (đặc biệt **ngắt SSH sau khi stop** để chứng minh watchdog tự recovery dù không có `STOP_ACK`) xong trước gate.
- [ ] Anh gật **"chạy"** → em mới tạo cluster `bigdata-gcp-003`.
- [ ] Nếu dính Google login/2FA khi chụp UI → em dừng, nhờ anh đăng nhập tay.

## 8. Làm rõ cơ chế khôi phục khi stop NameNode (tránh hiểu nhầm "mất hết")

- **Không mất dataset**: block nằm trên 3 DataNode (RF=3); NameNode chỉ giữ metadata `fsimage` + `edits` trên PD master. Stop daemon graceful → start lại → replay `edits`, DataNode re-register → `/data/curated/ratings`, `/data/gold` còn nguyên.
- **Không phải nhờ A7 `checkpoint.json` hay Secondary NameNode**: `checkpoint.json` là marker pipeline, `fetchImage` snapshot là backup bổ sung để truy vết; cơ chế recover là `fsimage + edits` + DataNode block report [32][34].
- **Cái bị mất là availability**, không phải data: HDFS unavailable trong lúc down, in-flight job fail cần retry; Dataproc single-master tự reboot/recover VM nhưng không có failover liên tục [33].
- **Không delete master VM/disk**; nếu mất `dfs.namenode.name.dir` mới là mất namespace.
- **Có nên lập HA?** Chỉ khi yêu cầu **failover liên tục** (Standby NameNode + QJM/ZKFC, `--num-masters=3`, 16→18 vCPU). Đó là mở rộng phải sửa `Synthesis_Matrix.md` §2 + chạy failover thật; lưu ý ngay cả HA thì job driver submit qua Jobs API vẫn là SPOF [33]. Với mục tiêu tuần này (báo cáo SPOF + recovery có truy vết), **C recovery drill là đủ**.

## 9. Giao diện notebook thống nhất (đã tạo & replay local 2026-12-25)

Để gom code rải rác thành một điểm nhìn, đã thêm `src/bigdata/` + 3 notebook tại `notebooks/Big_Data/`:

| Notebook | Vai trò | Mặc định |
|---|---|---|
| `00_Big_Data_Overview.ipynb` | Kiến trúc, canonical, 3 nguồn run, bằng chứng fault A/B | Đọc artifact, không cloud |
| `01_Cluster_Pipeline.ipynb` | Chạy cluster thuần full 25M, stream log real-time, biểu đồ | `DRY_RUN=True` (replay `bigdata_gcp_002`) |
| `02_Fault_Tolerance.ipynb` | A/B/C recovery drill + UI + watchdog guard | `DRY_RUN=True` (replay `bigdata_gcp_fault_001`) |

- `src/bigdata/live.py`: `stream_command()` in từng dòng real-time + lưu `logs/*.log`; `run_or_replay()` phát lại log thật khi dry-run (không bịa log).
- `src/bigdata/artifacts.py`: đọc `reports/*.txt`, `fault_injection_scenarios.csv`, `metrics.csv` (stream), `journal.ndjson`, inventory; `canonical_numbers()` cố định số canonical.
- `src/bigdata/viz.py`: SVG inline không cần matplotlib (chạy được trên VM Dataproc lẫn local) + lưu `figures/*.svg`.
- `src/bigdata/notebook_runner.py` + `build_notebooks.py`: rebuild & chạy local tạo `*.executed.ipynb` có output/SVG thật.
- **Đã verify replay local:** 3/3 notebook chạy `OK`, 9 SVG inline + 5 ảnh/HTML output, 0 lỗi, không tốn cloud. Chạy LIVE vẫn chờ `--run-scenario-c` + watchdog review/dry-run + anh gật "chạy".

### Nâng cấp chạy LIVE trong notebook (2026-12-25)
- `scripts/Big_Data/run_gcp_pilot.py:sh()` hỗ trợ `BIGDATA_LIVE_STREAM=1` → stream từng dòng lệnh con `[HH:MM:SS]` (dùng chung cho `fault_injection_run.py` vì import `sh`).
- Notebook `01` có 2 cổng riêng `DRY_RUN=False` **và** `CONFIRM_CLUSTER=True`; cleanup có cổng riêng `CONFIRM_CLEANUP` (mặc định `False` để giữ cluster chụp UI).
- Đã chạy full `01_Cluster_Pipeline.executed.ipynb`: **8/8 cell OK**, 5 SVG inline, 0 lỗi (DRY-RUN replay). Quá trình test phát hiện thêm `runs/bigdata_gcp_002/run_manifest.json` lệch hash `journal.ndjson` (cùng nguyên nhân 19/20 dòng như fault_001): đã sửa hash + R2, và sửa `bigdata_gcp_pipeline.py` ghi `finished` **trước** khi hash manifest để không tái diễn.
### Lỗi LIVE lần 1 & sửa (2026-12-25)
`run_gcp_pilot.py` không nhận `--workers/--zone` (topology chốt cứng trong driver); notebook 01 đã bỏ 2 flag này, giữ `--skip-cleanup` khi chưa xác nhận cleanup. Preflight LIVE RC0 xác nhận không còn cluster nào trước khi chạy lại.
### Sửa stockout zone & atexit (2026-12-25)
`run_gcp_pilot.py` thêm `--zone` (mặc định `asia-southeast1-c`), đăng ký `atexit` trước `clusters create`; notebook 01 truyền `--zone asia-southeast1-c`. Cluster ERROR do `-a` đã xoá tay.
### Scenario C đã sẵn sàng (2026-12-26)
`--run-scenario-c` + `scripts/Big_Data/fault_namenode_recovery.py` đã implement: fail-closed discovery đúng 1 unit, `fetchImage` snapshot, watchdog 20 phút từ startup (không phụ thuộc `STOP_ACK`), capture JSON returncode/stdout/stderr, restart cùng `$NN_UNIT`, xác nhận 3/0. Self-test capture lỗi rc0. **Chưa chạy LIVE**, chờ anh duyệt cluster `bigdata-gcp-fault-002`.
### Chốt fault A/B/C LIVE 2026-12-26
`bigdata_gcp_fault_002`: A OK (3/0→2/1023/0→3/0, 25M), B OK (Spark UI failed tasks → retry succeed), C `EXPECTED_LIMITATION_RECOVERY_OK` (KHÔNG HA). Fix `PermissionError` bằng `/tmp/nn_recovery_<RUN>/reports` + `resume_fault_c_export.py`; 6 ảnh UI thật tại `runs/bigdata_gcp_fault_002/screenshots/`; repo 49 file / R2 51 dòng; cluster đã xoá.
