# 🧪 FAULT TOLERANCE TEST PLAN — BIG DATA GCP PILOT

> **Trạng thái:** **ĐÃ CHẠY & CHỐT 2026-12-24** — full 25M, Scenario A/B **OK**, Scenario C `NOT_RUN_NO_HA`, artifact repo/R2, cluster đã xoá. Anh đã duyệt full 25M + topology 3 worker khớp `Synthesis_Matrix.md` §2. Đã có 1 lần thử tạo cluster thất bại do `ZONE_RESOURCE_POOL_EXHAUSTED` ở `asia-southeast1-a`; cluster lỗi đã xoá, không còn resource, không có artifact fault test.
> **Mục tiêu:** trả lời có bằng chứng câu hỏi "khi 1 DataNode / executor / master-NameNode gặp lỗi thì hệ thống xử lý thế nào".
> **Nguyên tắc:** tách biệt hoàn toàn với run chính `bigdata_gcp_001/002`; không ghi đè artifact, không đổi bảng canonical, không tuyên bố HA khi chưa có.

**Cập nhật:** 2026-12-21 GMT+7

---

## 0. Phạm vi và câu trả lời cần kiểm chứng

| Câu hỏi | Trạng thái hiện tại | Plan này sẽ chứng minh / bác bỏ |
|---|---|---|
| HDFS RF=3 có thật không? | Đã có bằng chứng tĩnh: `hdfs_report.txt` 3 DataNode, `fsck Live_repl=3` | Giữ nguyên, lấy lại baseline trước khi inject trên full 25M |
| Stop 1 DataNode, đọc dữ liệu có tiếp tục được không? | **Chưa test** | Scenario A |
| Khi 1 DataNode chết, under-replicated có tăng và hồi phục khi node về không? | **Chưa test** | Scenario A |
| Kill 1 executor / NodeManager, Spark/YARN có retry không? | **Chưa test** | Scenario B |
| Master / NameNode chết có failover không? | **Chưa test; thiết kế không có HA** | Scenario C (negative test, tùy chọn) |

> ⚠️ Với topology hiện tại **1 master + 3 worker**, RF=3 nghĩa là mỗi block có 3 replica trên đúng 3 DataNode. Nếu stop 1 worker, chỉ còn **2 DataNode**, nên HDFS vẫn đọc được nhưng **không thể đạt lại RF=3 cho đến khi worker thứ 3 quay lại** (hoặc thêm worker thứ 4 — xem mục 6). Không viết "tự re-replicate về 3 trong lúc vẫn mất 1 node" cho topology 3 worker.

---

## 1. Cấu hình thử nghiệm

| Thành phần | Giá trị |
|---|---|
| Cluster | `bigdata-gcp-fault-001` (mới, không tái dùng `bigdata-gcp-001/002`) |
| Run IDs | `bigdata_gcp_fault_001` (DataNode), `bigdata_gcp_003` (executor), `bigdata_gcp_fault_003` (NameNode, tùy chọn) |
| Project / region | `master-degree-518211` / `asia-southeast1`, regional placement |
| Master | `e2-standard-4`, 50 GB `pd-balanced` |
| Worker | 3 × `e2-highmem-2`, 30 GB `pd-balanced` |
| Image | `2.2.90-debian12` |
| HDFS | `dfs.replication=3`, block 128 MiB |
| Spark | driver 6g, executor 6g / 2 core, shuffle 200 |
| Optional | `JUPYTER`, Component Gateway để xem YARN/Spark UI |
| Guardrail | TTL 12h, `--delete-max-idle=0` trong lúc test, xoá tay sau export |
| Budget | alert `bigdata-recsys-pilot-600kVND` (alerts-only, **không cap**) |
| Workload | **FULL MovieLens 25M** (`ratings.csv` 25.000.095 dòng). Chạy pipeline ALS + MostPopular + A7; fault read/shuffle cũng trên full `/data/curated/ratings`. Không chạy lại 5 baseline canonical |

---

## 2. Preflight bắt buộc (read-only)

> `--force` chỉ bỏ guard ghi đè/xoá khi runtime; **không dùng cho `--preflight-only`** vì preflight không tạo/xoá resource.

Chạy trước khi tạo resource:

```bash
python "D:/Master Exers/Big Data/Recomendation_System/scripts/Big_Data/run_gcp_pilot.py" \
  --run-id bigdata_gcp_fault_001 \
  --cluster bigdata-gcp-fault-001 \
  --preflight-only
```

Checklist:
- [x] Auth đúng project `master-degree-518211`.
- [x] API `dataproc`, `billingbudgets`, `compute` enabled.
- [x] Quota `CPUS=32/0`, `INSTANCES=8/0` đủ 10 vCPU / 4 VM.
- [x] Budget alert `bigdata-recsys-pilot-600kVND` vẫn tồn tại.
- [x] rclone binary + config local OK, không lưu key trong repo.
- [x] GCS staging có `pilot/ratings.csv`, `pilot/r-base-core.deb`, code pilot.
- [x] Không có cluster `bigdata-gcp-fault-001` đang sống.

---

## 3. Bootstrap chung

1. Tạo cluster regional, không `--zone`, idle `0`, TTL `12h`.
2. Lưu `browser_endpoints.json` (Jupyter, Spark History, YARN RM, HDFS NameNode).
3. Master kéo từ GCS:
   - `pilot/ratings.csv` → `/data/raw/ratings.csv`
   - `pilot/r-base-core.deb` → cài R nếu chưa có
   - code fault-test script (sẽ sinh khi duyệt) → `/tmp/fault_test.py`
4. **Không lấy sample.** Chạy `bigdata_gcp_pipeline.py --run-id bigdata_gcp_fault_001` trên **toàn bộ 25.000.095 dòng** để tạo `/data/curated/ratings`, `/data/gold/*`, metrics và A7 baseline. Mọi bước đọc/shuffle khi inject cũng dùng `/data/curated/ratings` full 25M.

```python
sample = (spark.read.option("header", "true").option("inferSchema", "true")
          .csv("/data/raw/ratings.csv")
          .sample(False, 0.04, seed=42))
# Không dùng sample; curated parquet full 25M là đối tượng fault test
```

5. Baseline trước mọi lỗi:

```bash
hdfs dfsadmin -report
hdfs fsck /
hdfs fsck <1 part file> -files -blocks -locations
```

Lưu thành `reports/pre_report.txt`, `reports/fsck_before.txt`. (`hdfs fsck / -files -blocks -locations` trên full 25M quá lớn làm Plink crash; Hadoop 3.x không nhận `-summary` — xem mục 16–17.)

**Baseline pass:** `Live datanodes (3)`, `Under replicated blocks: 0`, `Missing blocks: 0`, curated/gold blocks có `Live_repl=3`.

---

## 4. Scenario A — DataNode daemon failure (chính; chạy thực tế)

**Mục tiêu:** chứng minh RF=3 cho phép đọc dữ liệu khi mất 1 DataNode; đo under-replicated và hồi phục khi worker về.

### A1. Tắt DataNode daemon trên `w-0` (KHÔNG stop VM, KHÔNG delete)

```bash
sudo systemctl mask hadoop-hdfs-datanode.service && sudo systemctl stop hadoop-hdfs-datanode.service
# Xác nhận ACTIVE=failed/inactive; Dataproc tự restart daemon nên phải mask
```

> Bản plan cũ dùng `gcloud compute instances stop`; Dataproc managed instance group tự tạo VM thay thế (mục 15). Quy trình chốt là **mask + stop daemon**, khôi phục bằng `unmask && start`.

### A2. Quan sát ngay sau stop

```bash
hdfs dfsadmin -report
hdfs fsck /data/curated/ratings -files -blocks -locations
hdfs dfs -cat /data/curated/ratings/_SUCCESS
```

Ghi `reports/post_stop_report.txt`, `reports/fsck_during.txt`.

**Kỳ vọng hợp lý cho 3 worker:**
- `Live datanodes (2)`
- `Under replicated blocks > 0` (vì chỉ còn 2 DataNode cho RF=3)
- `Missing blocks: 0`
- Đọc `_SUCCESS` / `spark.read.parquet("/data/curated/ratings").count()` (**25.000.095 dòng**) **vẫn thành công** từ 2 replica còn lại.

Nếu read fail hoặc missing block > 0 → ghi `FAILED`, không diễn giải là chịu lỗi.

### A3. Chạy read + tiny job trong lúc mất 1 DataNode

```python
df = spark.read.parquet("/data/curated/ratings")
print("FULL25M_ROWS_DURING_FAILURE", df.count())
```

Ghi stdout vào `reports/read_during_failure.txt`.

### A4. Khôi phục DataNode daemon

```bash
sudo systemctl unmask hadoop-hdfs-datanode.service && sudo systemctl start hadoop-hdfs-datanode.service
```

Đợi DataNode re-register, rồi capture:

```bash
hdfs dfsadmin -report
hdfs fsck / -files -blocks -locations
```

Lưu `reports/post_restart_report.txt`, `reports/fsck_after.txt`.

**Pass:** `Live datanodes (3)`, `Under replicated blocks: 0`, `Missing blocks: 0`.

---

## 5. Scenario B — YARN NodeManager / executor failure (đã chạy, OK)

**Mục tiêu:** quan sát YARN retry / Spark lineage khi mất executor trên 1 worker, **không tắt DataNode**.

1. Submit Spark shuffle job trên **full 25M** `/data/curated/ratings`, giữ app chạy đủ lâu để có container.
2. Trên master lấy app ID:

```bash
yarn application -list
```

3. Trên worker còn lại (`bigdata-gcp-fault-001-w-1`), tắt **chỉ NodeManager**:

```bash
sudo systemctl stop hadoop-yarn-nodemanager.service
```

4. Theo dõi:
   - `yarn application -status <app_id>`
   - Spark UI / YARN RM qua Component Gateway
   - log driver: `Task failed` / `FetchFailed` / task retry / job `DONE`

5. Khôi phục:

```bash
sudo systemctl start hadoop-yarn-nodemanager.service
```

**Pass thực tế:** `Lost` (7), `Retrying` (24), `FetchFailed` (18) trong driver log + YARN `FINISHED / SUCCEEDED` + 25.000.095 dòng. **Giới hạn:** chưa có log attempt-level `reschedule`/Spark UI event log; chỉ khẳng định "executor loss + shuffle fetch failure, job hoàn tất", không khẳng định từng task retry thành công.

---

## 6. Scenario C — Master / NameNode failure (negative test, tùy chọn)

**Không có NameNode HA.** Mục tiêu chỉ để chứng minh giới hạn, không nhận failover.

1. Trên master, tắt NameNode service:

```bash
sudo systemctl stop hadoop-namenode
```

2. Thử đọc HDFS:

```bash
hdfs dfs -ls /
```

Kỳ vọng: lỗi kết nối NameNode / HDFS unavailable.

3. Khôi phục:

```bash
sudo systemctl start hadoop-namenode
hdfs dfsadmin -report
```

**Pass:** sau restart, `Live datanodes (3)`, `Under replicated blocks: 0`.  
**Không được viết:** "NameNode tự failover" hay "master HA".

> **Làm rõ "có mất hết dữ liệu không?" (2026-12-25):** KHÔNG. NameNode chỉ giữ **metadata** (`fsimage` + `edits` trên `dfs.namenode.name.dir` = PD của master); block dữ liệu nằm trên 3 DataNode (RF=3). Khi `systemctl stop` (graceful) rồi `start`, NameNode nạp lại `fsimage`, replay `edits`, DataNode re-register → `/data/curated/ratings` và `/data/gold` vẫn còn. `hdfs dfsadmin -fetchImage` là **backup bổ sung**, không phải cơ chế tự recover; `checkpoint.json` của A7 là checkpoint ứng dụng, **không phải** HDFS checkpoint. Mất dữ liệu chỉ xảy ra nếu xoá VM/disk master hoặc hỏng `name.dir`; vì vậy plan **chỉ stop daemon, không delete VM/disk**. Điều mất đi trong lúc NameNode down là **tính sẵn sàng (HDFS unavailable)** và job đang chạy có thể fail cần retry, không phải dữ liệu [32][33][34].

> Nếu dừng cả master VM thì Spark driver/YARN RM cũng mất; đây là recovery bằng restart VM, không phải HA.

---

## 7. Biên bản bắt buộc

Scenario A/B ghi vào `runs/bigdata_gcp_fault_001/fault_injection_scenarios.csv` (schema thực, union fieldnames); A7 baseline `fault_injection_log.csv` giữ riêng, không ghi đè:

```csv
after_live_datanodes,after_under_rep,before_live_datanodes,before_under_rep,case,command,job_state,missing_blocks,read_rows,read_status,recovery_live_datanodes,recovery_under_rep,retry_evidence,status,target,yarn_app
2,1023,3,0,datanode_stop_full25m,sudo systemctl mask/start hadoop-hdfs-datanode.service,,0,25000095,DONE,3,0,,OK,bigdata-gcp-fault-001-w-0,
,,,,nodemanager_stop_full25m,sudo systemctl mask/start hadoop-yarn-nodemanager.service,DONE,,,,,,Lost|Retrying|FetchFailed in driver log,OK,bigdata-gcp-fault-001-w-1,application_1798123258270_0003
```

> Scenario C nếu chạy recovery drill thêm dòng `namenode_restart_drill` với `status=EXPECTED_LIMITATION`, không viết `HA_OK`.

Artifact export về:

- `docs/Project/Main/Big_Data/runs/bigdata_gcp_fault_001/`
- `r2:runs/bigdata_gcp_fault_001/`

Bao gồm: `reports/*.txt`, `fault_injection_log.csv`, `browser_endpoints.json`, `run_manifest.json`, `run_summary.json`.

---

## 8. Tiêu chí chấp nhận

| ID | Tiêu chí | Bắt buộc |
|---|---|---|
| C1 | Baseline 3 DataNode, 0 under-replicated, `Live_repl=3` | ✅ |
| C2 | Sau stop 1 worker: 2 live DataNode, under-replicated > 0, missing = 0 | ✅ |
| C3 | Đọc **full 25M curated** vẫn thành công khi mất 1 DataNode | ✅ |
| C4 | Sau start worker: 3 live DataNode, under-replicated về 0 | ✅ |
| C5 | NodeManager/executor fail có `Lost|Retrying|FetchFailed` + job DONE (chưa có attempt-level reschedule) | ✅ (mức pilot) |
| C6 | NameNode stop → unavailable, restart → recover; ghi rõ không HA | tùy chọn |
| C7 | Artifact đã export repo + R2; cluster đã xoá | ✅ |
| C8 | Không đổi canonical table, không dùng số fault test làm hiệu năng | ✅ |

---

## 9. Chi phí & rủi ro

| Rủi ro | Xử lý |
|---|---|
| `ZONE_RESOURCE_POOL_EXHAUSTED` | regional placement, không truyền `--zone` |
| Quên xoá cluster | TTL 12h + `atexit` cleanup + kiểm tra `gcloud dataproc clusters list` |
| Xoá nhầm worker disk | chỉ `stop`, không `delete`; xác nhận tên `...-w-0` |
| 3 worker không đạt RF=3 khi mất 1 node | chờ worker quay lại; nếu muốn re-replicate về 3 khi node vẫn_down, cần cluster **4 worker** (xem mục 10) |
| VM không outbound internet | mọi deps/raw đi GCS staging |
| Ảnh hưởng run 001/002 | dùng cluster/run id riêng; không ghi đè |

**Ước giá:** cấu hình 10 vCPU ~`$0.61/giờ`. 1h ~`$0.61`, 2h ~`$1,22`, 4h ~`$2,44`. Budget alert VND chỉ báo, không cap.

---

## 10. Mở rộng tùy chọn: 4 worker cho re-replication khi node vẫn down

Nếu anh muốn chứng minh mạnh hơn "HDFS tự re-replicate về RF=3 **trong lúc 1 DataNode vẫn chết**", cần topology **1 master + 4 worker**:

- RF=3, stop 1 worker → vẫn còn **3 DataNode sống**.
- NameNode có thể copy block từ 2 replica sang DataNode thứ 3 còn lại → under-replicated về 0 **mà không cần restart worker**.
- Chi phí tăng thêm 1 `e2-highmem-2` (~`$0.11/giờ` + management fee), tổng ~`$0.72/giờ`.

Không tự áp dụng; chỉ làm nếu anh chọn phương án 4 worker.

---

## 11. Trạng thái

- [x] Lập plan này.
- [x] Anh duyệt **full 25M** và bám gap `Synthesis_Matrix.md` §2.
- [x] Chốt 3 worker (mặc định, khớp báo cáo); 4 worker chỉ làm extension nếu anh đổi ý.
- [x] Sinh `fault_injection_run.py`, `fault_read_25m.py`, `fault_shuffle_25m.py`.
- [x] Preflight-only RC0.
- [x] Chạy `fault_injection_run.py --run-id bigdata_gcp_fault_001 --cluster bigdata-gcp-fault-001 --workers 3 --zone asia-southeast1-c --force` (A/B OK, C `NOT_RUN_NO_HA`).
- [x] Triển khai sáng, capture evidence, export artifact repo/R2 (`rclone ls` remote xác nhận), xoá cluster.

## 12. Liên kết gap Synthesis_Matrix.md §2

Fault test này lấp đúng các mục đã xác định:
- P10 có cụm thật + RF=3 + kill node nhưng stack Pig/Hive/Mahout nặng, code on request, chưa port MovieLens, chưa gói artifact truy vết.
- Project giữ bản rút gọn **Spark SQL + ALS/MostPopular + HDFS RF=3 + A7 trace**, nay chạy **full MovieLens 25M** và đo trạng thái trước/trong/sau khi mất 1 DataNode.
- Không thay canonical table; không tuyên bố speedup hay NameNode HA. Kết quả là bằng chứng triển khai/chịu lỗi, không phải số so sánh thuật toán.

> Credit CLI: `gcloud alpha/beta billing credits list` không có component trong bản cài hiện tại, nên **không đọc được số credit còn lại**. Billing account đang `OPEN`, budget alert `600kVND` tồn tại, quota `CPUS=32/0`, `INSTANCES=8/0`; cluster fault sẽ dùng ~10 vCPU và xoá sau khi export.

## 13. Ghi nhận lần thử trước (2026-12-21 tối)

- Driver tự tạo regional rơi vào `asia-southeast1-a` và lỗi `ZONE_RESOURCE_POOL_EXHAUSTED` cho cả 3 worker (`...-w-0/1/2`).
- Cluster `bigdata-gcp-fault-001` trạng thái lỗi đã **xoá**; `gcloud dataproc clusters list` rỗng; không có artifact repo/R2 cho fault test.
- Sáng dùng `--zone asia-southeast1-c` hoặc retry regional nếu stockout vẫn còn. Driver đã thêm flag `--zone`.

## 14. Sửa sau lần chạy 2026-12-24

- Stop worker VM xong **phải đợi DataNode heartbeat timeout** (poll tới `Live datanodes (2)` và `Under replicated blocks > 0`) rồi mới chụp `post_stop_report.txt` và chạy read full 25M. Lần trước chụp quá sớm nên vẫn thấy 3 DataNode.
- Tên service đúng trên Dataproc 2.2 Debian12 là `hadoop-yarn-nodemanager.service`, **không phải** `yarn-node-manager.service` [31]. Driver đã sửa.

Nguồn: [31] https://cloud.google.com/dataproc/docs/support/spark-job-tuning

## 15. Phát hiện Dataproc auto-repair VM (2026-12-24)

- Khi `gcloud compute instances stop bigdata-gcp-fault-001-w-0`, managed instance group của Dataproc **tự tạo worker thay thế**: `Live datanodes` đi `3 → 4`, `Under replicated blocks: 0`. Đây là bằng chứng VM-level auto-repair, **không phải** DataNode failure test.
- Để cô lập lỗi DataNode, Scenario A đổi thành **tắt chỉ DataNode daemon** trên `w-0` (`sudo systemctl stop <hadoop-datanode.service>`; unit được tự discovery bằng `systemctl list-units`), poll tới `Live datanodes (2)` + `Under replicated > 0`, đọc full 25M, rồi start daemon lại.
- Scenario B cũng tự discovery unit NodeManager thay vì hardcode.

## 16. Sửa sau lần chạy 2026-12-24 (DataNode auto-restart + fsck output)

- `sudo systemctl stop hadoop-hdfs-datanode.service` bị Dataproc tự khởi động lại (`w-0` vẫn nằm trong `Live datanodes`). Cách sửa: `systemctl mask <unit> && systemctl stop <unit>`, xác nhận `ACTIVE=inactive`/PID=0; khôi phục bằng `unmask && start`. Áp dụng cả cho NodeManager.
- `hdfs fsck / -files -blocks -locations` trên full 25M trả output quá lớn làm Plink/gcloud crash `rc=3221225477`. Thay bằng `hdfs dfsadmin -report` + `hdfs fsck /` + `hdfs fsck <1 file part-00000...> -files -blocks -locations`.

## 17. Sửa cú pháp fsck summary (2026-12-24)

Hadoop 3.x `hdfs fsck` **không nhận `-summary`** (in usage, rc=255). Dùng `hdfs fsck /` (mặc định chỉ in summary) + `hdfs fsck <1 part file> -files -blocks -locations`. Driver và docs đã sửa.

## 18. Windows Plink rc=3221225477 (2026-12-24)

`gcloud.cmd`/Plink trên Windows đôi khi thoát `rc=3221225477` dù lệnh remote đã in đúng `ACTIVE=failed`. Driver thêm retry 3 lần cho `ssh_out`. `systemctl is-active` trả `failed`/`inactive` đều là daemon đã dừng; `pgrep -fc` có thể đếm cả shell chứa chuỗi pattern nên **không dùng DPID làm tiêu chí chặn**, chỉ chặn khi `ACTIVE=active`.

## 19. Scenario A full 25M đã chạy OK (2026-12-24, bản chưa export cuối)

- Baseline: 3 DataNode, under=0.
- `mask && stop hadoop-hdfs-datanode.service` trên `w-0` → `ACTIVE=failed`, `Live datanodes (2)`, `Under replicated blocks: 1023`, `Missing blocks: 0`.
- Đọc `/data/curated/ratings` **25.000.095 dòng** trong lúc mất DataNode → job `DONE`.
- `unmask && start` → hồi phục.
- Scenario B bị ngắt bởi IAP/Plink transient `Remote side unexpectedly closed network connection`; driver tăng retry SSH transient lên 5 lần và thêm `|| true` cho `yarn application -list`.

## 20. Kết quả chốt `bigdata_gcp_fault_001` (2026-12-24)

| Scenario | Kết quả | Bằng chứng |
|---|---|---|
| A — DataNode daemon stop (full 25M) | **OK** | `reports/pre_report.txt` 3/0 → `reports/post_stop_report.txt` 2/1023/0 → `fault_read_result.json` 25.000.095 dòng `DONE` → `reports/post_restart_report.txt` 3/0 |
| B — NodeManager stop (full 25M) | **OK** | `yarn_running_before_kill.txt` app `application_1798123258270_0003`; `nodemanager_shuffle_driver_output.txt` có `Lost|Retrying|FetchFailed`; `fault_shuffle_result.json` 25.000.095 dòng `DONE` |
| C — NameNode/master | **NOT_RUN_NO_HA** | Không có HA; không tuyên bố failover |

Artifact: `docs/Project/Main/Big_Data/runs/bigdata_gcp_fault_001/` và `r2:runs/bigdata_gcp_fault_001/` (`fault_injection_scenarios.csv`, `reports/*.txt`, `fault_read_result.json`, `fault_shuffle_result.json`, `run_manifest.json`, `run_summary.json`). Cluster đã xoá; không đổi canonical table, không tuyên bố speedup.

## 21. Plan thu thập bằng chứng trực quan A/B/C + UI (2026-12-25)

Khi anh muốn chạy lại A/B từ đầu + C recovery drill để chụp UI GCP/Spark/YARN/HDFS và biểu đồ cho `docs/About/Report_Structure.md`, xem [Evidence_Capture_Plan.md](Evidence_Capture_Plan.md). Run mới `bigdata_gcp_003` / cluster `bigdata-gcp-003`, `--skip-cleanup`, **không HA**, không đổi canonical; `bigdata_gcp_fault_001` giữ nguyên. **Chưa chạy**, chờ anh duyệt.
