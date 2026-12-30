# Big Data RecSys — GCP Pilot Run Guide

> **Mục đích:** dựng Dataproc từ đầu, chạy Spark + HDFS RF=3 + R, export artifact lên repo và Cloudflare R2, rồi xoá cluster.  
> **Trạng thái:** hướng dẫn dùng cho run `bigdata_gcp_002`. Run `bigdata_gcp_001` đã chốt; không ghi đè.

---

## 1. Yêu cầu trước khi chạy

| Thành phần | Kiểm tra |
|---|---|
| gcloud CLI | `gcloud version` — bản dùng ở đây: 596.0.1 |
| Account | `alphazeroxteam@gmail.com` hoặc account có quyền Dataproc project |
| Project | `master-degree-518211` |
| API | `dataproc.googleapis.com`, `billingbudgets.googleapis.com`, `compute.googleapis.com` đã enabled |
| Budget alert | `bigdata-recsys-pilot-600kVND` — alerts-only, không cap spend |
| Python local | Python 3.x chạy `run_gcp_pilot.py` |
| rclone | `C:/Users/PC/AppData/Local/hermes/cache/scratch/rclone_tool/rclone-v1.76.1-windows-amd64/rclone.exe` |
| R2 config | `C:/Users/PC/AppData/Local/hermes/cache/scratch/rclone_tool/rclone.conf` — ngoài repo |
| Dữ liệu | đã có trong `gs://dataproc-staging-asia-southeast1-98261893917-okccwev2/pilot/ratings.csv` |

> ⚠️ Không gõ R2 key vào chat/notebook/code. `secrets/` đã nằm trong `.gitignore`.

**Kiểm tra rclone trước khi chạy:**

```bash
R="C:/Users/PC/AppData/Local/hermes/cache/scratch/rclone_tool/rclone-v1.76.1-windows-amd64/rclone.exe"
C="C:/Users/PC/AppData/Local/hermes/cache/scratch/rclone_tool/rclone.conf"
test -f "$R" && test -f "$C" && "$R" --config "$C" lsd r2:
```

**Preflight read-only (không tạo/xoá resource):**

```bash
python "D:/Master Exers/Big Data/Recomendation_System/scripts/Big_Data/run_gcp_pilot.py"   --run-id bigdata_gcp_003 --cluster bigdata-gcp-003 --force --preflight-only
```

> Mặc định driver **từ chối** nếu cluster/scratch/repo cùng `run_id` đã tồn tại. Chỉ thêm `--force` khi chắc chắn muốn ghi đè. Nếu driver lỗi giữa chừng, `atexit` tự xoá cluster trừ khi có `--skip-cleanup`; vẫn phải kiểm tra tay: `gcloud dataproc clusters list --project=master-degree-518211 --region=asia-southeast1`. Budget alert chỉ cảnh báo, không cap spend.

---

## 2. Chạy nhanh (khuyên dùng)

Từ bất kỳ terminal nào:

```bash
python "D:/Master Exers/Big Data/Recomendation_System/scripts/Big_Data/run_gcp_pilot.py" \
  --run-id bigdata_gcp_002 \
  --cluster bigdata-gcp-002
```

Script làm tuần tự:

1. Kiểm tra auth/project; nếu cluster cùng tên còn tồn tại thì xoá trước.
2. Tạo cluster mới ở regional `asia-southeast1` — **không truyền `--zone`** để tránh `ZONE_RESOURCE_POOL_EXHAUSTED`.
3. Bật `JUPYTER` + Component Gateway; TTL 12h; `--delete-max-idle=0`.
4. Lưu URL browser vào `runs/bigdata_gcp_002/browser_endpoints.json`.
5. Upload code mới lên staging bucket.
6. Stage `ratings.csv`, cài R nếu thiếu, đưa raw vào HDFS `/data/raw/ratings.csv`.
7. Submit job async với `--run-id=bigdata_gcp_002`.
8. Chờ job `DONE`.
9. Copy artifact: GCS → local scratch → R2 → repo.
10. Xoá cluster.

Nếu muốn **giữ cluster lại để tự xem browser**, thêm:

```bash
  --skip-cleanup
```

Khi đó nhớ xoá tay:

```bash
gcloud dataproc clusters delete bigdata-gcp-002 \
  --project=master-degree-518211 --region=asia-southeast1 --quiet
```

---

## 3. Xem kết quả trên trình duyệt

### 3.1 Cách dễ nhất — Cloud Console

1. Mở https://console.cloud.google.com/dataproc/clusters?project=master-degree-518211
2. Chọn cluster `bigdata-gcp-002`.
3. Vào tab **Web interfaces**.
4. Bấm một trong các link:
   - **Jupyter / JupyterLab** — mở notebook, terminal, file trên master.
   - **Spark History Server** — xem DAG, stage, executor, shuffle sau/khi job chạy.
   - **YARN ResourceManager** — xem application đang chạy.
   - **HDFS NameNode** — xem filesystem/DataNode.

Cloud Console sẽ proxy qua Component Gateway; đăng nhập bằng cùng Google account đã dùng với gcloud. Không cần tự tunnel SSH.

### 3.2 Cách lấy URL bằng CLI

Trong lúc cluster còn sống:

```bash
gcloud dataproc clusters describe bigdata-gcp-002 \
  --project=master-degree-518211 \
  --region=asia-southeast1 \
  --format=json
```

Tìm field:

```text
config.endpointConfig.httpPorts
```

Hoặc đọc file mà driver đã lưu:

```bash
cat "D:/Master Exers/Big Data/Recomendation_System/docs/Project/Main/Big_Data/runs/bigdata_gcp_002/browser_endpoints.json"
```

> ⚠️ Sau khi cluster bị xoá, các URL này **không còn active**. Đây là lý do driver lưu file endpoint trước cleanup.

### 3.3 Notebook có phải là thứ đang chạy không?

Không. Job thật được submit bằng:

```bash
gcloud dataproc jobs submit pyspark gs://.../bigdata_gcp_pipeline.py \
  --cluster=bigdata-gcp-002 --region=asia-southeast1 --async \
  -- --run-id=bigdata_gcp_002
```

Notebook `bigdata_gcp_pipeline.ipynb` là bản source, dùng để đọc/run tay trong Jupyter nếu cần. Spark History/YARN mới là chỗ quan sát job headless.

### 3.4 Theo dõi log job từ local

```bash
gcloud dataproc jobs wait JOB_ID \
  --project=master-degree-518211 --region=asia-southeast1
```

`JOB_ID` nằm ở:

```text
docs/Project/Main/Big_Data/runs/bigdata_gcp_002/job_id.txt
```

Driver cũng lưu toàn bộ output tại `driver_output.txt` trong cùng thư mục.

---

## 4. Chạy thủ công từng bước (để hiểu luồng)

### Bước 0 — Auth và API

```bash
gcloud auth login
gcloud config set project master-degree-518211
gcloud services enable dataproc.googleapis.com billingbudgets.googleapis.com compute.googleapis.com
```

### Bước 1 — Tạo cụm

```bash
bash "D:/Master Exers/Big Data/Recomendation_System/scripts/Big_Data/cluster_create.sh"
```

> Script này review-only. Nếu dùng bản driver ở mục 2 thì không cần chạy tay.

Cấu hình chốt:

| Thành phần | Giá trị |
|---|---|
| Master | `e2-standard-4`, 50 GB `pd-balanced` |
| Worker | 3 × `e2-highmem-2`, 30 GB `pd-balanced` |
| Image | `2.2.90-debian12` |
| HDFS | `dfs.replication=3` |
| Extra | `JUPYTER`, Component Gateway |
| Guardrail | TTL 12h, idle delete `0` |

### Bước 2 — Stage dữ liệu + R

> Zone lấy từ `config.gceClusterConfig.zoneUri` trong lệnh `clusters describe` bên trên; driver tự động dùng zone này.

```bash
gcloud compute ssh bigdata-gcp-002-m \
  --project=master-degree-518211 --zone=<zone từ describe> --tunnel-through-iap \
  --command='gcloud storage cp gs://dataproc-staging-asia-southeast1-98261893917-okccwev2/pilot/ratings.csv /tmp/ratings.csv && hdfs dfs -mkdir -p /data/raw && hdfs dfs -put -f /tmp/ratings.csv /data/raw/ratings.csv && Rscript --version'
```

Nếu VM chưa có R:

```bash
gcloud compute ssh bigdata-gcp-002-m \
  --project=master-degree-518211 --zone=<zone từ describe> --tunnel-through-iap \
  --command='gcloud storage cp gs://dataproc-staging-asia-southeast1-98261893917-okccwev2/pilot/r-base-core.deb /tmp/r-base-core.deb && sudo dpkg -i /tmp/r-base-core.deb'
```

### Bước 3 — Submit và đợi

```bash
gcloud dataproc jobs submit pyspark \
  gs://dataproc-staging-asia-southeast1-98261893917-okccwev2/pilot/bigdata_gcp_pipeline.py \
  --project=master-degree-518211 --region=asia-southeast1 \
  --cluster=bigdata-gcp-002 --async \
  -- --run-id=bigdata_gcp_002
```

### Bước 4 — Export artifact

```bash
rclone --config "C:/Users/PC/AppData/Local/hermes/cache/scratch/rclone_tool/rclone.conf" \
  copy "C:/Users/PC/AppData/Local/hermes/cache/scratch/gcp_runs/bigdata_gcp_002/" \
  r2:runs/bigdata_gcp_002/ \
  --s3-chunk-size=100M --s3-upload-cutoff=100M
```

### Bước 5 — Xoá cluster

```bash
gcloud dataproc clusters delete bigdata-gcp-002 \
  --project=master-degree-518211 --region=asia-southeast1 --quiet
```

---

## 5. Output sau khi chạy

| Nơi | Nội dung |
|---|---|
| `docs/Project/Main/Big_Data/runs/bigdata_gcp_002/` | 20 file: 15 job artifact + 5 control (`browser_endpoints.json`, `job_id.txt`, `driver_output.txt`, `r2_list.txt`, `run_summary.json`). `run_summary.json` chỉ có ở run 002 |
| `r2:runs/bigdata_gcp_002/` | bản bền trên R2 |
| `validation_summary.json` | số dòng raw, số dòng reject |
| `hdfs_report.txt` | 3 DataNode, under-replicated blocks |
| `metrics.csv` / `metrics.json` | user-level NDCG@10 cho ALS + MostPopular |
| `R/wilcoxon_summary.csv`, `R/ndcg_by_split.png` | output R thật |
| `journal.ndjson`, `checkpoint.json`, `replica_manifest.json`, `fault_injection_log.csv`, `request_log.csv`, `run_manifest.json` | trace A7 |

## 5.1. Kết quả run `bigdata_gcp_002` đã chốt

- Job `2dc100653c53481a9ff22d1b8c0f1105`: **DONE**.
- 15 artifact job + 5 file điều khiển (`browser_endpoints.json`, `job_id.txt`, `driver_output.txt`, `r2_list.txt`, `run_summary.json`) ở repo và R2.
- `validation_summary.json`: 25.000.095 dòng, 0 reject. `hdfs_report.txt`: 3 DataNode, 0 under-replicated.
- Cluster `bigdata-gcp-002` đã xoá; URL trong `browser_endpoints.json` hết active.

> ⚠️ ALS NDCG pilot vẫn gần 0 ở run 002 (`4e-06` / `0,000213` / `0`). Ghi là anomaly; không thay bảng canonical và không tự kết luận root cause.

---

## 6. Troubleshooting

| Triệu chứng | Xử lý |
|---|---|
| `ZONE_RESOURCE_POOL_EXHAUSTED` | bỏ `--zone`, để regional placement chọn zone khác |
| Cluster biến mất lúc stage | `--delete-max-idle=30m` đã xoá; dùng `0` trong lúc chạy |
| `gcloud dataproc ssh: Invalid choice` | dùng `gcloud compute ssh ... --tunnel-through-iap` |
| Bootstrap có vẻ chạy nhưng `/data/raw/ratings.csv` không tồn tại | gcloud.cmd trên Windows có thể nuốt nội dung multi-line `--command`; driver upload `bootstrap_master.sh` lên GCS rồi gọi `bash /tmp/bootstrap_master.sh` một dòng |
| `/tmp/bootstrap_master.sh: set: -: invalid option` | file script bị ghi CRLF từ Windows; driver phải ghi LF (`newline="\n"`) |
| apt/pip/curl timeout trên VM | VM không có outbound internet; stage deps qua GCS |
| Cloudflare CLI chối file >300 MB | dùng rclone multipart qua S3 API |
| GCS artifact bị nested `RUN/RUN/` | upload từng file thay vì `cp -r` cả thư mục |
| Jupyter link không mở sau cleanup | cluster đã xoá; recreate hoặc dùng `--skip-cleanup` |
| NameNode/master failure | **Chưa chạy**, không có HA. Đã inject DataNode daemon + NodeManager ở `bigdata_gcp_fault_001`; không kết luận NameNode failover |
| `run_manifest.json` thiếu | job chưa hoàn tất; không báo cáo artifact |
| Job `DONE` nhưng artifact vẫn rơi vào prefix cũ | parser chỉ so khớp `--run-id` tách biệt; script đã sửa để nhận cả `--run-id=X` lẫn `--run-id X`. Luôn kiểm tra dòng `ARG RUN_ID` trong driver output |
| Export fail `URLs matched no objects` với URL kết thúc `/` | `gcloud storage ls -r` trả cả dòng prefix (`.../:`). Dùng `gcloud storage rsync gs://...runs/<RUN>/ local/ --recursive` để giữ cấu trúc `fault_injection/`, `figures/`, `replica/` |

## 6.1. Fault test full 25M (article riêng)

Xem `docs/Project/Plans/Big_Data/Fault_Tolerance_Test_Plan.md`. Lệnh khi đã duyệt:

```bash
python "D:/Master Exers/Big Data/Recomendation_System/scripts/Big_Data/fault_injection_run.py"   --run-id bigdata_gcp_fault_001 --cluster bigdata-gcp-fault-001   --workers 3 --zone asia-southeast1-c --force
```

| Triệu chứng | Xử lý |
|---|---|
| Stop VM nhưng vẫn `Live datanodes (3→4)` | Dataproc MIG auto-repair; dùng `mask && stop` DataNode daemon thay vì stop VM |
| `hadoop-hdfs-datanode.service` tự active lại | `systemctl mask <unit> && systemctl stop <unit>`, recovery `unmask && start` |
| `rc=3221225477` khi `hdfs fsck / -files -blocks -locations` | output quá lớn; dùng `fsck /` + `fsck <1 part file>` |
> Để có **screenshot UI thật** (Spark History / YARN RM), dựng lại fault cluster với `--skip-cleanup`, mở link từ `browser_endpoints.json`, chụp rồi mới xoá tay. Hiện tại có [sơ đồ bằng chứng từ artifact thật](runs/bigdata_gcp_fault_001/figures/fault_tolerance_timeline.png) và [bảng SHA256](runs/bigdata_gcp_fault_001/fault_tolerance_evidence.md).

## Bằng chứng UI thật từ LIVE notebook 01 (`bigdata_gcp_003`, 2026-12-25)

Chạy full `notebooks/Big_Data/01_Cluster_Pipeline.ipynb` LIVE (`DRY_RUN=False`, `CONFIRM_CLUSTER=True`, `BIGDATA_LIVE_STREAM=1`): **8/8 cell OK**, cluster `asia-southeast1-c`, Spark `application_1798194564146_0001` (`17:34:03 → 18:02:33`), 86 completed jobs / 155 completed stages, validation 25.000.095 dòng / 0 reject, manifest **14/14 khớp**. **9 ảnh UI thật** tại `runs/bigdata_gcp_003/screenshots/` (NameNode 3 Live Nodes / 0 under-rep, Spark History, YARN RM, GCP cluster detail, JupyterLab, Billing) + `screenshots/_redaction_check.md`. Không đổi canonical; ALS pilot anomaly không đưa vào §4.1.

## 5. Dùng thử hệ thống gợi ý (Web UI local, không cloud)
Sau khi có artifact (`bigdata_gcp_fault_002` hoặc `bigdata_gcp_003`), chạy:
```bash
python scripts/Big_Data/serve_recsys.py --run bigdata_gcp_fault_002 --port 8765
# mở http://127.0.0.1:8765/?run=bigdata_gcp_fault_002
```
- Nhập `userId` (1..162541, gợi ý thử `1`, `148`, `243`, `392`, `6109`) → 10 phim **MostPopular chưa đánh giá** + số lượt đánh giá trên 25M + NDCG@10 của chính user từ `metrics.csv`.
- Nút **So sánh model** → mean NDCG@10, có ghi chú tách canonical ALS 0,2581 vs pilot anomaly.
- Nút **A7: Simulate lỗi → Replica** → đọc `replica/metrics.json` đối chiếu `replica_manifest.json`, ghi `ui_request_log.csv`.
- Tạo lại cache nếu cần: `python scripts/Big_Data/serving/build_serving_cache.py`.
- **Không train lại, không tạo VM, không bloom/filter online**; UI là lớp phục vụ tối giản trên batch artifact. Ảnh chứng minh: `runs/bigdata_gcp_fault_002/screenshots/09_recsys_web_ui.png`.
