# Cluster Implementation — GCP pilot cho Big Data Recommendation System

Ngày lập: 2026-12-19. Trạng thái: **plan, chưa tạo resource GCP**. Mục tiêu: triển khai kiến trúc dạng P10 trên cụm thật 1 master + 3 worker để chứng minh "code đúng kiến trúc", không thay thế số canonical 25M của PPNCKH.

## 0. Nguyên tắc cố định

1. **Không chạy lại 5 model full 25M để kiểm chứng tốc độ.** PPNCKH đã có run canonical `20261126_134605_09_compare_and_reversal_6b0b99be`; Big Data tái dùng có truy vết.
2. Colab smoke `bigdata_colab_sim_002` là bằng chứng pipeline + A7/R. GCP pilot là bằng chứng **triển khai**, run id mới (`bigdata_gcp_001`).
3. Không ghi `RF=3`, "cụm 3 DataNode", "fault tolerance thật" cho artifact Colab. Chỉ ghi cho pilot nếu `hdfs dfsadmin -report` và fault log xác nhận.
4. Không gửi API key/JSON credential vào chat. Anh đã login sẵn; em chỉ gọi `gcloud` local bằng account hiện tại.
5. Không tạo resource khi chưa có xác nhận **budget alert + cho phép tạo**. Chạy xong phải xoá cluster.
6. **Không dùng GCS làm storage bắt buộc.** Raw/staging dùng local scratch + `gcloud compute scp`; artifact bền dùng **Cloudflare R2** (free 10 GB-month) hoặc Drive connector. Không gõ Access Key/Secret vào chat hay notebook — chỉ ghi在本地 `core-site.xml`/env.`

## 1. Môi trường đã check

```
GCloud CLI : C:/Users/PC/AppData/Local/Google/Cloud SDK/google-cloud-sdk/bin/gcloud.cmd
Version    : Google Cloud SDK 596.0.1
Auth       : alphazeroxteam@gmail.com
Project    : master-degree-518211
Resource   : CHƯA tạo
```

Cloudflare CLI đã check 2026-12-20:

```
cf --version : 1.2.0
cf whoami   : authenticated (OAuth local), account Alphazeroxteam
cf r2 buckets list : bucket "raw" tồn tại
cf r2 objects list --bucket-name raw : đã có README.txt, genome-tags.csv, links.csv, movies.csv, tags.csv
Chưa có trong bucket: ratings.csv (647 MB), genome-scores.csv (416 MB) — đúng thông báo lỗi 300 MB.
```

Preflight (read-only, chạy trước khi làm gì):

```bash
GC="C:/Users/PC/AppData/Local/Google/Cloud SDK/google-cloud-sdk/bin/gcloud.cmd"
"$GC" auth list
"$GC" config get-value project
"$GC" services list --enabled --filter='name:(dataproc.googleapis.com OR compute.googleapis.com)'
"$GC" compute project-info describe --format='value(quotas[].name,quotas[].limit,quotas[].usage)'
```

Nếu thiếu API: bật trong console, không tự bật khi chưa có budget.

## 1b. Quyết định storage & pricing (check 2026-12-19)

| Phương án                 | Free tier / giá từ trang chính thức                                                                                                                                                                                                                                                                                     | Dùng cho pilot?                                                                                                                                                        |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Google Cloud Storage         | Always Free: **5 GiB-month** standard storage, 5.000 Class A, 50.000 Class B, 100 GB transfer từ Bắc Mỹ — **chỉ áp dụng `us-east1`/`us-west1`/`us-central1`**. Standard storage bắt đầu `$0.02/GiB-tháng`; bảng giá theo location. Bucket `asia-southeast1` không tính free tier này. | **Không bắt buộc.** Chỉ dùng nếu đặt bucket US region và chấp nhận cross-region transfer; raw 0,68 GB + output nhỏ thì storage nằm trong free tier. |
| Cloudflare R2                | Free plan `$0/tháng`; free tier **10 GB-month** standard storage, 1 triệu Class A, 10 triệu Class B, **egress free**. Paid standard `$0.015/GB-month`, đổi `$0.0185/GB-month` từ 2027-01-01 (subscription cũ giữ `$0.015` tới 2027-03-15).                                                     | **Chọn.** Đủ 10 GB cho raw + artifact; API S3-compatible, endpoint `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`.                                          |
| Local HDFS trên Dataproc PD | Không có phí object storage riêng; HDFS data/shuffle nằm trên boot disk/PD và **bị xoá khi delete cluster**.                                                                                                                                                                                                 | **Dùng để chạy job + RF=3.** Artifact phải copy ra R2/Drive trước khi xoá.                                                                                |

Nguồn: https://cloud.google.com/storage/pricing · https://cloud.google.com/storage · https://docs.cloud.google.com/free/docs/free-cloud-features · https://developers.cloudflare.com/r2/pricing/ · https://www.cloudflare.com/plans/ · https://developers.cloudflare.com/r2/api/s3/api/ · https://docs.cloud.google.com/managed-spark/docs/concepts/hdfs

Chi phí chính vẫn là **VM Dataproc**, không phải storage 0,68 GB. Đổi GCS→R2 chỉ bỏ phí lưu object; vẫn cần budget alert + xoá cluster.

## 1d. Cấu hình node chi tiết (đề xuất)

| Vai trò      | Số lượng | Machine type                      | Disk                         | Dịch vụ chạy trên node                                                 |
| ------------- | ----------: | --------------------------------- | ---------------------------- | -------------------------------------------------------------------------- |
| Master/driver |           1 | `e2-standard-4` (4 vCPU, 16 GB) | **50 GB** balanced PD           | NameNode, ResourceManager, Spark driver, HDFS journal/checkpoint mức file |
| Worker        |           3 | `e2-highmem-2` (2 vCPU, 16 GB) | **30 GB** balanced PD mỗi node | DataNode, NodeManager, Spark executor                                      |

**Lưu ý quan trọng:** HDFS replication factor 3 cần **3 DataNode**. Vì vậy dùng **1 master + 3 worker = 4 VM**. Nếu chỉ chạy 1 master + 2 worker thì RF tối đa thực tế là 2 — không được viết `RF=3`.

Thông số Spark đề xuất (ghi vào cluster properties / `spark-defaults.conf`):

```
spark.driver.memory        6g      # master 16 GB, chừa RAM cho OS/NameNode
spark.executor.instances   3
spark.executor.cores       2
spark.executor.memory      6g      # 3 worker e2-highmem-2 (16 GB/node) × 6g = 18g executor RAM
spark.sql.shuffle.partitions 200
spark.default.parallelism  200
spark.network.timeout      300s
spark.executor.heartbeatInterval 30s
spark.local.dir            /mnt/spark/tmp   # trên PD/local SSD của từng node
```

Giữ ALS `rank=10`, `maxIter=10`, `regParam=0.1`, `seed=42` như notebook v25. Kiểm tra `spark-submit --version` để chốt image 2.2.x / Spark 3.5.x, pin `pyspark>=3.5,<5`.

Thông số HDFS:

```
dfs.replication = 3
dfs.blocksize   = 128m
```

Để Dataproc dùng path NameNode/DataNode mặc định; không tự sửa path khi chưa verify. Sau khi upload:

```
hdfs dfsadmin -report
hdfs fsck / -files -blocks -locations
```

phải thấy 3 DataNode live và block có 3 replica. Nếu không, ghi RF thực tế, không nhận RF=3.

Mạng/bảo mật: tất cả node cùng VPC/subnet; chỉ mở SSH từ IP anh hoặc dùng IAP; worker không cần public IP. R2 Access Key chỉ nằm ở local `rclone.conf` trong scratch, không đưa vào script/commit.

## 1d-2. Phương án RAM — đừng đưa master xuống 8 GB

| Phương án | Tổng vCPU | Driver / Executor | Đánh giá |
|---|---:|---|---|
| **Chọn**: master `e2-standard-4` (4 vCPU/16 GB) + 3 worker `e2-highmem-2` (2 vCPU/16 GB) | 10 | driver `6g`, 3 executor × `6g`, 2 cores/executor | **Cân bằng tốt nhất.** RAM 16 GB/node, vẫn 6 executor cores như plan cũ, nhưng ít vCPU hơn → fee thấp. VM ~`$0.51/h` + fee `$0.10/h` ≈ **`$0.61/giờ`**. |
| 4×`e2-standard-4` (16 GB/node) | 16 | driver `6g`, 3 executor × `6g` | RAM giống nhau, CPU dư không dùng hết (ta chỉ set 2 cores/executor). ~`$0.83/giờ`. Chỉ chọn nếu muốn headroom CPU. |
| Master `e2-standard-4` + 3 worker `e2-standard-2` (8 GB) | 10 | driver `6g`, 3 executor × `4g` | ~`$0.52/giờ`. RAM worker chỉ 8 GB → có thể spill; highmem-2 cùng giá/thấp hơn mà RAM vẫn 16 GB. |
| Tất cả `e2-standard-2` (8 GB/node) | 8 | driver `4g`, 3 executor × `3g` | ~`$0.42/giờ`, chưa verify ALS 25M với executor 3 GB. |
| Master 8 GB + worker 4 GB (`e2-medium`) | — | driver ≤`3g`, executor ≤`2g` | **Loại.** Dataproc không hỗ trợ shared-core `e2-medium` [10]; `6g` driver cũng không vừa RAM master; executor 2 GB quá nhỏ cho 25M. |

**Có yêu cầu tối thiểu không?**
- Không có rule "phải 4 vCPU/node" cho đề tài này. Dataproc hỗ trợ E2 predefined + custom [10]; Spark chạy được từ 8 GiB RAM/máy, khuyến 8–16 cores/máy cho production — đó là khuyến nghị tối ưu, không phải ngưỡng bắt buộc cho pilot [11].
- Yêu cầu thực tế của pipeline: driver ≥1 vCPU; mỗi executor ≥1 core (dùng **2 core** là đủ cho ALS ở đây); HDFS RF=3 cần **3 DataNode**, mỗi node 2 vCPU là chạy được.
- `e2-highmem-2` = **2 vCPU / 16 GB** (1 core vật lý, 2 luồng). GCP và Dataproc tính phí theo **vCPU**, không theo core vật lý → dùng highmem-2 giảm management fee mà vẫn giữ RAM.

Kết luận: dùng **master `e2-standard-4` + 3 worker `e2-highmem-2`**, driver `6g`, executor `6g`/2 cores. Không đưa master xuống 8 GB, không dùng `e2-medium`.

## 1e. Disk, OS, logging, security — ai cấu hình cái gì

### Disk & OS
- **OS/image:** `2.2.90-debian12` (bản 2.2.90 phát hành 2026-11-23). Image 2.2.x có sẵn **Hadoop 3.3.6, Spark 3.5.3, Pig 0.18, Hive 3.1.3** [17]. Spark 3.5.3 nằm trong kho `pyspark>=3.5,<5` của notebook → không cần đổi generator. Chọn Debian12; không dùng `2.2.84` hoặc cũ hơn đã hết Conda channel từ 25/08/2026.
- **Boot disk:** `pd-balanced` **master 50 GB / worker 30 GB/node**. Dataproc cho chọn `pd-standard`/`pd-balanced`/`pd-ssd`/`hyperdisk-balanced`; mặc định `pd-standard` [15]. **Không dùng `pd-standard` dung lượng nhỏ** vì GCP cảnh báo nên cấp ≥1 TB nếu không có local SSD để có I/O ổn định [13]. Với raw 1,1 GB × RF3 ≈ 3,3 GB + shuffle vài GB, 30 GB balanced là đủ cho pilot vài giờ.
- **Local SSD (tùy chọn):** nếu job spill/shuffle nặng, attach `--num-worker-local-ssds=1` (375 GB NVMe, mount `/mnt/<id>`, ext4). Khi có local SSD, HDFS + scratch tự động chuyển sang SSD thay vì boot disk [16]. Không bật ngay để giảm chi phí; chỉ bật nếu log báo spill lớn.
- `spark.local.dir` trỏ `/mnt/spark/tmp` trên PD; nếu thêm local SSD thì đổi sang đường dẫn `/mnt/<id>/spark/tmp`.

### Logging
- Dataproc tự export log Hadoop/Spark/YARN/Hive sang Cloud Logging [19]; service account mặc định đã có `logging.logWriter`. Không cần tạo log sink riêng cho pilot.
- Đọc log bằng `gcloud logging read "resource.type=cloud_dataproc_cluster ..."`; giữ mức `INFO`, **không bật DEBUG toàn cụm** để tránh phí log. Nếu cần debug 1 job thì dùng `--driver-log-levels` khi submit [19].
- Free tier Cloud Logging: 50 GiB log/project/tháng [4] — với pilot vài giờ không đáng kể, nhưng vẫn không spam log.

### Security
- Dùng VPC `default` + internal IP;SSH chỉ từ IP anh hoặc IAP; worker không cần public IP [13].
- **Không bật Kerberos** cho pilot: cần KDC, KMS key, root principal password, firewall port 88/749 [18] — quá nặng cho môn này. Bật **OS Login** nếu anh muốn kiểm soát sudo thật; em có thể soạn lệnh nhưng không tự cấp quyền.
- Không custom service account khi chưa cần; dùng service account mặc định để tránh thiếu `logging.logWriter`. Không ghi key/token vào repo hay notebook; R2 key chỉ ở `secrets/` (đã ignore) + `rclone.conf` local.

### Em tự cấu hình được gì?
| Việc | Em làm được không |
|---|---|
| Soạn lệnh `gcloud`, file YAML/JSON cluster, script, filter logging, checklist security | ✅ Có |
| Chạy read-only: `gcloud auth list`, `services list`, `logging read`, `dataproc clusters describe` | ✅ Có |
| Tạo budget alert, bật Billing Budget API | ✅ Đã làm theo yêu cầu anh: `bigdata-recsys-pilot-600kVND` |
| Tạo/sửa firewall/IAM/service account/OS Login, tạo cluster | ⚠️ Chỉ sau khi anh duyệt; em không tự đổi trạng thái cloud |
| Nhận/gõ Access Key, Secret, token, password Kerberos trong chat | ❌ Không; chỉ local prompts/file đã ignore |

Budget alert là **alerts-only**, không cap chi phí [5][6]; guardrail thật vẫn là scheduled deletion + quota + xoá cluster.

## 1f. Fault handling — lệnh tạo cluster có gì, chưa có gì

| Thành phần trong plan | Có từ lệnh tạo cluster không? | Ghi chú |
|---|---|---|
| 3 worker = 3 DataNode | ✅ Có | `--num-workers=3`; mỗi worker là **VM riêng**, chạy DataNode + NodeManager + Spark executor. Không phải container chung 1 VM. |
| HDFS replica `RF=3` | ✅ Có | `hdfs:dfs.replication=3` trong `--properties`; block được GCP/HDFS nhân bản thật trên 3 DataNode [20]. Verify bằng `hdfs dfsadmin -report` + `hdfs fsck`. |
| YARN retry / Spark lineage | ⚠️ Có mặc định, chưa có artifact riêng | Nền tảng tự retry task/executor; `journal.ndjson` của ta không tự ghi lại sự kiện này. Phải capture log hoặc chèn hook. |
| `validation_summary.json`, quarantine | ❌ Chưa | Nằm trong notebook cell (run `002` đã có ở Colab); cluster tạo ra không tự sinh file này. |
| `replica_manifest.json` (file-level giả lập) | ❌ Chưa | Là logic mô phỏng của A7. Không nhầm với replica block HDFS thật ở trên. |
| `checkpoint.json`, `journal.ndjson` | ❌ Chưa | Notebook sinh; Spark checkpoint cần cấu hình riêng nếu muốn ghi mức hệ thống. |
| `fault_injection_log.csv` | ❌ Chưa | Phải **kill executor/node thật trong run riêng** sau khi job chạy, rồi ghi log. Lệnh tạo cluster không tự inject lỗi. |
| NameNode chết → journal/checkpoint khôi phục | ❌ Không có | Cluster không bật HA; master là single NameNode. Chỉ mô phỏng mức file, không nhận đã khôi phục NameNode thật. |
| `--delete-max-age/--delete-max-idle` | ⚠️ Có nhưng KHÔNG phải fault handling | Đây là guardrail chi phí: tự xoá cluster theo TTL/idle [9]. |

Kết luận: lệnh tạo cluster đã dựng **nền tảng chịu lỗi thật** (3 DataNode + RF=3 + retry mặc định), nhưng **artifact A7 vẫn do notebook/run sinh**. Hai lớp phải ghi riêng trong báo cáo: "HDFS replication thật" vs "mô phỏng file-level".

## 1g-0. Plan kiểm chứng chịu lỗi (chưa chạy)

Chi tiết scenario stop DataNode, kill NodeManager/executor, negative test NameNode, tiêu chí C1–C8, chi phí và guardrail: [Fault_Tolerance_Test_Plan.md](Fault_Tolerance_Test_Plan.md).

Tóm tắt giới hạn hiện tại: `bigdata_gcp_002` mới kiểm chứng cấu hình HDFS RF=3 (3 DataNode, 0 under-replicated, `Live_repl=3`) và artifact-level fallback; **chưa kill DataNode/executor/NameNode thật**, không có NameNode HA. Không chạy fault test khi chưa có duyệt riêng.

## 1g. Cách chạy gọn hơn: Jupyter trên cluster, xem từ local browser

> Cách chạy end-to-end, cách mở Jupyter/Spark History/YARN trên browser và export artifact: [Run_Guide.md](../../Main/Big_Data/Run_Guide.md). Driver một lệnh: `docs/Project/Plans/Big_Data/run_gcp_pilot.py`.

**Khuyên dùng (đường ngắn):** cài optional component `JUPYTER` + bật Component Gateway ngay lúc tạo cluster [23][24]. Anh mở link Jupyter/JupyterLab trong Cloud Console bằng browser local, chạy từng cell và nhìn output/Spark UI trực tiếp — không cần submit script riêng, không scp notebook mỗi lần. Notebook được lưu trong staging bucket của Dataproc (chỉ vài MB) [23]; raw data vẫn staging 1 lần bằng `gcloud compute scp` vào HDFS.

Cluster vẫn là **1 master VM + 3 worker VM riêng**, RF=3 như cũ. Jupyter chỉ là UI trên master, không biến cụm thành container monolith.

### Luồng tối giản

1. Tạo cluster có `--optional-components=JUPYTER --enable-component-gateway` (đã thêm vào `cluster_create.sh`).
2. Mở Jupyter từ Component Gateway trên browser local; upload `bigdata_gcp_pipeline.ipynb` (đã sinh từ v25: bỏ Drive mount, RUN_ID `bigdata_gcp_001`, path HDFS, final cell upload R2). File `.py` cùng nội dung dùng cho job headless.
3. Cell 0 cài R + boto3 trên master: `!sudo apt-get update -qq && !sudo apt-get install -y -qq r-base r-cran-ggplot2`, `!pip -q install boto3`. Copy **1 lần** `rclone.conf` local lên master (`~/.config/rclone/rclone.conf`) — không gửi key vào notebook/chat [27].
4. Notebook chạy Spark/ALS/MostPopular, ghi artifact vào `/hdfs/runs/bigdata_gcp_001/`; final cell dùng `boto3` với endpoint R2 `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`, region `auto` để upload thẳng lên `r2:runs/bigdata_gcp_001/` [26]. Không tar/scp về local sau mỗi run.
5. Fault injection là run riêng (stop 1 worker/kill executor), upload log vào prefix riêng `runs/bigdata_gcp_fault_001/`.
6. Kiểm tra R2 object bằng `rclone ls r2:runs/bigdata_gcp_001/` hoặc `cf r2 objects list --bucket-name raw --prefix runs/bigdata_gcp_001/`, rồi xoá cluster. TTL 12h là guardrail cuối; idle 30m chỉ bật sau khi job xong (xem mục sửa lỗi).




### Kết quả pilot thực tế 2026-12-20 (in-flight)
- Job `a5695530823d40f0a75357cace3285ef` **DONE**: 14 artifact thật (metrics.csv 546.660 dòng, R wilcoxon + PNG 27.051 B, hdfs_report 529.062 B có `Live datanodes (3)`/`Under replicated blocks: 0`, run_manifest 13 artifact). Đã copy GCS → local → `r2:runs/bigdata_gcp_001/` (flat prefix, nested tạm đã purge).
- **ALS NDCG@10 gần 0** (`random80_20` ~4e-06, `temporal_global` ~0,000213, `leave_one_out` 0) trong khi MostPopular ~0,085/0,046/0,018 → KHÔNG dùng số ALS này làm kết quả báo cáo. Cần debug schema `recommendations` của ALS Spark 3.5.3 (`itemId` vs `movieId`) trong job kế.
- Job thứ hai `11c65e1e88574ed7b8d18fb200ccd7bb` còn RUNNING, đang chiếm executor; đã có background `gcloud dataproc jobs wait` chờ kết quả. Không xoá cluster cho đến khi job kết thúc/artifact chốt.

### Hoàn tất và cleanup 2026-12-20
- Hai job Dataproc (`a569...`, `11c65...`) đều **DONE**. Run cuối sinh 15 artifact, `run_manifest.json` ghi 15 artifact; local copy nằm `docs/Project/Main/Big_Data/runs/bigdata_gcp_001/` (**19.338.449 B**) và R2 `runs/bigdata_gcp_001/`.
- Đã xoá `bigdata-gcp-001` sau khi verify R2; không còn compute Dataproc.
- Số pilot chỉ chứng minh triển khai, không thay canonical: ALS NDCG bất thường gần 0; chưa xác định nguyên nhân gốc. Không đưa vào bảng hiệu năng hoặc tuyên bố speedup. MostPopular cũng là số pilot, không phải số canonical.

### Sửa lỗi trong lúc triển khai 2026-12-20
- `--zone=asia-southeast1-a` bị `ZONE_RESOURCE_POOL_EXHAUSTED` → tạo lại regional, Dataproc chọn `asia-southeast1-c`.
- `--delete-max-idle=30m` **xoá cluster khi đang stage dữ liệu** (chưa có job) → cluster biến mất giữa chừng. Khi triển khai thực tế dùng `--delete-max-idle=0` trong lúc setup/chạy; chỉ bật lại guardrail 30m khi không còn job. TTL 12h vẫn giữ.
- VM Dataproc **không có outbound internet** (`pypi/github/deb.debian.org/R2 endpoint` đều timeout). Không cài R/boto3 bằng apt/pip trực tiếp. Đã tải `r-base-core.deb` + `rclone-linux.zip` từ local, đưa qua staging bucket, cài bằng `dpkg`/`unzip` trên master. R chạy base graphics (`analysis_gcp.R`), không cần ggplot2.
- Không upload artifact thẳng R2 từ VM. Job copy artifact vào staging bucket; local kéo về rồi `rclone` lên R2. Đây là ngoại lệ bắt buộc do network, không phải do chọn sai kiến trúc.

### Trạng thái triển khai 2026-12-20
- Dataproc API đã bật. Lần tạo đầu với `--zone=asia-southeast1-a` lỗi `ZONE_RESOURCE_POOL_EXHAUSTED`; đã xoá cluster lỗi và tạo lại **không truyền `--zone`** để Dataproc auto chọn zone (đang chọn `asia-southeast1-c`). `cluster_create.sh` cần bỏ dòng `--zone` khi chốt.
- Cấu hình chạy: 1 master `e2-standard-4` (50 GB) + 3 worker `e2-highmem-2` (30 GB), `pd-balanced`, image `2.2.90-debian12`, RF=3, JUPYTER + Component Gateway, TTL 12h/idle 30m.
- File sinh: `bigdata_gcp_pipeline.py` (14 cell markers) + `bigdata_gcp_pipeline.ipynb`. Code dùng `userCol/itemCol` cho Spark 3.x/4.x (sửa lỗi bản Colab dùng `userIdCol` cho 3.x).

### Fallback headless

Nếu Component Gateway/Jupyter lỗi, dùng `cluster_run_export.sh` (fallback): `bigdata_gcp_pipeline.py` đã có → `gcloud dataproc jobs submit pyspark` → tar artifact → scp → rclone → delete. Đường này vẫn đúng nhưng rườm rà hơn.

Nguồn: [26] https://developers.cloudflare.com/r2/get-started/s3 · [27] https://developers.cloudflare.com/r2/examples/rclone · [23] https://cloud.google.com/dataproc/docs/concepts/components/jupyter · [24] https://cloud.google.com/dataproc/docs/concepts/accessing/cluster-web-interfaces

## 2. Mapping kiến trúc P10 → pilot

| Tầng P10       | Cấu hình P10                   | Pilot GCP của đề tài                                                                                                                                                                                    | Bằng chứng                                        |
| --------------- | -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| Storage         | HDFS, RF=3, >40M Amazon JSON     | **Local HDFS trên PD** (`dfs.replication=3`) chứa `ratings.csv` (678.260.987 B) + `movies.csv`/`tags.csv`; **Cloudflare R2 bucket** chỉ làm nơi lưu artifact sau khi xoá cluster | `hdfs dfsadmin -report`, `rclone ls r2:...`     |
| ETL             | Pig batch, Hive ORC              | Spark SQL/DataFrame đọc CSV → validation/quarantine → curated/gold 3 split                                                                                                                              | `validation_summary.json`, `journal.ndjson`     |
| Model           | Spark MLlib ALS + TF-IDF, Mahout | ALS + MostPopular (+ Random nếu rẻ); TF-IDF `genres`/`tags` để Phase B1, không nhận review text                                                                                                   | `metrics.csv`, `metrics.json`                   |
| Orchestration   | Flask + config                   | Notebook variant + `run_manifest.json`; Flask endpoint tùy chọn                                                                                                                                         | `run_manifest.json`                               |
| Monitoring      | Spark UI, YARN RM                | Spark UI + YARN logs; không screenshot giả                                                                                                                                                                | URL/logs thật ghi trong manifest                   |
| Fault tolerance | Giết node, RF=3                 | Stop/kill 1 executor/node trong run riêng; retry/lineage + replica fallback được log                                                                                                                    | `fault_injection_log.csv`, `journal.ndjson`     |
| R               | Không có trong P10             | `analysis.R` đọc metrics → Wilcoxon/Spearman/PNG                                                                                                                                                       | `R/wilcoxon_summary.csv`, `R/ndcg_by_split.png` |

**Không đưa vào pilot ban đầu**: ItemKNN (scipy sparse, tốn RAM), SASRec+CE (cần GPU RTX 4050), Mahout (P10 ghi Spark native similarity là alternative khả thi). Ghi rõ trong báo cáo.

## 3. Sequence diagram (bắt buộc theo `Report_Structure.md` mục 3.3)

```mermaid
sequenceDiagram
    participant U as User/Notebook
    participant G as R2/Drive raw
    participant H as HDFS 3 DataNode (RF=3)
    participant S as Spark driver/executors
    participant R as R analysis
    participant M as run_manifest

    U->>G: upload ratings.csv + movies.csv/tags.csv
    U->>H: copy raw -> curated (schema check)
    H-->>U: validation_summary.json (dòng loại/quarantine)
    U->>S: split random/temporal/LOO (tie-break movieId asc)
    S->>S: ALS + MostPopular top-10
    S-->>H: metrics.csv / metrics.json
    U->>R: read metrics.csv
    R-->>H: wilcoxon_summary.csv + ndcg_by_split.png
    U->>M: ghi artifact hash + node + RF + thời gian
    Note over H,S: fault: stop 1 executor/node -> retry/lineage -> ghi fault_injection_log.csv
```

Diagram này phải dán vào Chương 3.3; 2 ảnh tĩnh hiện có chỉ là bổ trợ.

## 4. Các bước triển khai

### Bước 0 — Xin duyệt resource

- Thông báo cấu hình: **1 master `e2-standard-4` (4 vCPU/16 GB) + 3 worker `e2-highmem-2` (2 vCPU/16 GB)**, zone `asia-southeast1`, ổ local đủ cho ~2 GB HDFS với RF=3.
- **Budget alert đã tạo**; record ngày bắt đầu/kết thúc; không giữ cluster chạy qua đêm. Ưu tiên chạy **6–12 giờ/ngày**, xoá cluster ngay sau khi có artifact; không giữ cả tháng.

### Bước 1 — Tạo cụm

- Dùng Dataproc để giảm công cài Hadoop/Spark. Managed Spark/Dataproc dùng HDFS trên VM boot disk/PD; dùng **local HDFS path** và set `dfs.replication=3` trong cluster properties; verify bằng `hdfs dfsadmin -report`. Không dùng GCS connector làm storage chính; VM boot disks bị xoá cùng cluster → sao artifact ra R2/Drive trước khi delete.
- Không tự substitute sang GCE nếu chưa hỏi; GCE cần cài Hadoop 3.3.6 + Spark 3.5.8 + Java 11 thủ công.

### Bước 2 — Upload dữ liệu

- Nguồn: Drive `project_recsys/raw/ratings.csv` (678.260.987 B), `movies.csv`, `tags.csv` từ `movielens-25m/raw`.
- **Đường đi mặc định (không cần upload file lớn lên R2):** local `D:/recsys_data/raw/ml-25m` → `gcloud compute scp` → master node → `hdfs dfs -put` vào `/hdfs/raw` rồi curated. Dùng cho `ratings.csv` (647 MB) + `genome-scores.csv` (416 MB).
- **Đường đi dự phòng R2:** cài `rclone`, tạo R2 Access Key trong dashboard (không dán key vào chat), config local `rclone.conf` với endpoint `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`, rồi `rclone copy "D:/recsys_data/raw/ml-25m" r2:raw --s3-chunk-size=100M --s3-upload-cutoff=100M`; Spark đọc `s3a://raw/...` qua Hadoop S3A (region `auto`, `fs.s3a.path.style.access=true`). Test 1 file nhỏ trước khi chạy full.
- `cf r2 objects put` (`cf` CLI 1.2.0) chỉ nhận **≤300 MB/request** — giới hạn của REST endpoint, không phải giới hạn object R2 (single PUT tới 5 GiB, multipart tới 4,995 TiB). File lớn dùng rclone/S3 API.
- Không ghi đè dataset gốc. Ghi `00_source_manifest.json` với bytes + sha256.

### Bước 3 — Notebook variant

- Copy `colab_simulated_pipeline.ipynb` (22 cell) thành bản GCP.
- Đổi `RUN_ID="bigdata_gcp_001"`, `USE_SMALL=False`, storage adapter từ `/content/hdfs` sang HDFS path/Dataproc.
- Giữ nguyên 3 split, tie-break `timestamp desc, movieId asc`, seed 42, ALS rank 10/maxIter 10/reg 0.1.
- Giữ validation/quarantine, checkpoint/journal, replica logic, request-path; thay "giả lập" bằng lời gọi HDFS thật khi có.
- Compile mọi code cell, kiểm tra embedded `analysis.R` khớp file standalone trước khi chạy.

### Bước 4 — Chạy và đo

- Chạy full 25M với **ALS + MostPopular** (+ Random nếu không tốn thêm công). Ghi wall-clock theo phase: read, split, fit, top-K, evaluate, R.
- Không nói "nhanh hơn local" khi chưa đo. So sánh trung thực với local PPNCKH: local có 16 logical CPU; cụm có master 4 vCPU + 3 worker × 2 vCPU = 10 vCPU tổng; executor chỉ 3×2 = 6 cores, driver 4 cores. RAM vẫn 16 GB/node. Không tự nhận nhanh hơn. Kết quả có thể chậm hơn — đó là điểm kiến trúc, không phải lỗi.
- Lưu `metrics.csv/json`, `validation_summary.json`, `checkpoint.json`, `journal.ndjson`, `replica_manifest.json`, `request_log.csv`, `run_manifest.json`, R output.

### Bước 5 — Fault injection thật

- Trong run riêng, stop/kill 1 executor/node khi job đang chạy; quan sát Spark retry/lineage, YARN re-schedule, HDFS replica đọc được.
- Ghi `fault_injection_log.csv`: thời điểm, node, hành động, detection, recovery, artifact.
- Không giết NameNode nếu không có HA; không tự nhận đã khôi phục NameNode.

### Bước 6 — Serving tùy chọn

- Nếu còn thời gian: Flask endpoint trả top-10 từ `metrics.json`; đo latency thật bằng request. Nếu không, giữ mô phỏng cell và ghi "chưa API thật".

### Bước 7 — Dọn

- Copy artifact từ HDFS về local scratch, rồi upload vào R2 bucket / Drive `project_recsys/runs/bigdata_gcp_001/`; sau đó `gcloud dataproc clusters delete`. Giữ lại object R2 + run manifest.
- Chụp billing thực tế từ console; **không ước lượng giá trong báo cáo**.

## 5. Acceptance criteria

| ID | Tiêu chí                                          | Artifact                                                                             |
| -- | --------------------------------------------------- | ------------------------------------------------------------------------------------ |
| C1 | 1 master + 3 DataNode live, HDFS RF=3 xác nhận    | `hdfs dfsadmin -report` + `hdfs fsck / -files -blocks -locations` trong manifest |
| C2 | Full 25M chạy xong 3 split × 2 model              | `metrics.csv`, `metrics.json`                                                    |
| C3 | Dữ liệu không ghi đè gốc                      | `00_source_manifest.json` hash + R2 object hash nếu dùng staging                 |
| C4 | Fault injection có detection → action → recovery | `fault_injection_log.csv`, `journal.ndjson`                                      |
| C5 | R chạy xong trên outputs pilot                    | `R/wilcoxon_summary.csv`, `R/ndcg_by_split.png`                                  |
| C6 | Có sequence diagram Chương 3.3                   | `Report_Draft_Big_Data.md` mục 3.3                                                |
| C7 | Cluster bị xoá, chi phí real                     | deletion log + billing screenshot/export thật                                       |
| C8 | Không trộn số canonical/smoke/pilot              | mọi bảng ghi run id nguồn                                                         |

## 6. Rủi ro và cách ghi

- **Không có speedup**: ghi thật; so sánh phải cùng thiết bị hoặc nói rõ khác phần cứng.
- **R2 qua S3A**: R2 là S3-compatible nhưng không phải native GCS connector; checksum/feature S3 có thể khác. Nếu S3A lỗi, fallback `scp` + local HDFS. Không tự động gọi R2 là HDFS hay nhân bản block.
- **RF=3 cần 3 DataNode**: 1 master + 2 worker chỉ có 2 DataNode → **không được ghi RF=3**. Nếu tiết kiệm 1 worker thì đổi acceptance thành RF=2 và nói rõ.
- **Spark/PySpark version**: pin `pyspark>=3.5,<5`, ALS auto-detect `userCol/itemCol` như notebook v25.
- **Chi phí/quota**: nếu quota không đủ, dừng và báo; không tự đổi zone/loại máy lớn hơn.
- **Thời gian**: nếu pilot không kịp nộp, báo cáo vẫn dùng smoke 002 + canonical; plan này để lại cho môn sau.

## 7. Liên kết

- `docs/Project/Plans/Big_Data/Implementation.md` — plan gốc, A1–A7.
- `docs/Project/Main/Big_Data/Synthesis_Matrix.md` — ma trận bài báo, gap kiến trúc.
- `docs/References/Papers/BigData_Architecture/Architecture_RefCandidate_Assessment.md` — ứng viên thay P3/P14.
- `docs/Project/Main/Big_Data/report/Big_Data/Report_Draft_Big_Data.md` — khung báo cáo.
- `docs/Project/Main/Research_Methods/Metrics.md` — nguồn số canonical.

## 1b-2. Ước chi phí theo báo giá thực tế của anh (2026-12-20)

Báo giá cho **1 node e2-standard-4 + 10 GB balanced PD**: `$121.79/tháng` ≈ `$0.17/giờ`; trong đó compute `$120.69`, đĩa `$1.10`; logging & snapshot **thay đổi theo usage**.

| Cấu hình | Số VM | VM/giờ (báo giá anh) | Dataproc management fee | Tổng ~ |
|---|---:|---:|---:|---:|
| 1 master `e2-standard-4` + 3 worker `e2-highmem-2` = 10 vCPU | 4 | `$0.51` | `$0.01 × 10 = $0.10/giờ` | **`~$0.61/giờ`** — cấu hình chọn |
| 4×`e2-standard-4` = 16 vCPU | 4 | `$0.67` | `$0.16/giờ` | `~$0.83/giờ` — nhiều CPU hơn nhưng không cần cho 6 executor cores |
| 1 master + 2 worker = 12 vCPU | 3 | `$0.50` | `$0.12/giờ` | `~$0.62/giờ`, nhưng chỉ **RF=2** |

Dataproc cluster tính **phí quản lý `$0.01/vCPU/giờ` cộng thêm** vào VM/PD/network [1][2]. Lightning Engine add-on `$0.0025/vCPU/giờ` từ 01/06/2026 — **không chọn**, tiết kiệm ~`$0.04/giờ`.

Kịch bản thực tế (cấu hình chọn, ~`$0.61/giờ`):
- **6 giờ**: ~`$3,7`.
- **12 giờ**: ~`$7,3`.
- **24 giờ**: ~`$14,6`.
- **1 tuần** (168 h): ~`$102`.

PD dùng **master 50 GB + 3 worker × 30 GB = 140 GB balanced** (thay vì 10 GB/node trong báo giá) để chừa OS, NameNode metadata, log và shuffle; chênh vài USD ở mốc vài giờ. **Không chạy cả tháng.**

### Guardrail chống 'credit hết bất ngờ'

- Free Trial `$300/90 ngày`: trong trial không trừ thẻ, nhưng hết trial/upgrade là tính tiền [4]. Không coi credit là budget.
- Budget **alerts-only không cap chi phí**; spend cap hiện chỉ cho Gemini/Vertex/Cloud Run/functions, **không áp Compute Engine/Dataproc** [5][6]. Phải tự cắt bằng cơ chế khác.
- Khi tạo cluster truyền scheduled deletion [9]: `--delete-max-age=12h --delete-max-idle=30m` (cái nào tới trước xoá cluster; idle tính khi hết YARN/Dataproc job).
- Đặt quota CPU vùng `asia-southeast1` vừa đủ 10 vCPU cho cấu hình chọn (hoặc thấp hơn nếu đổi config); budget alert **đã tạo**: `bigdata-recsys-pilot-600kVND` (~`$24`, billing account dùng VND), scope project `master-degree-518211`, threshold **25/50/75/100% current spend**, exclude credits, calendar month — chỉ để **biết**, không thay quota. Billing Budget API đã bật cho project.
- Không dùng Spot VM cho master/worker acceptance: giảm tới 91% nhưng preempt bất kỳ lúc nào, không SLA, free-tier credit không áp [7] → nhiễu fault injection. Serverless Dataproc (DCU, scale-to-zero) rẻ hơn [1][2] nhưng **không có HDFS 3 DataNode** → không dùng cho mục tiêu cluster.

Nguồn: [1] https://cloud.google.com/dataproc/pricing · [2] https://docs.cloud.google.com/dataproc/pricing · [4] https://docs.cloud.google.com/free/docs/gcp-free-tier · [5] https://docs.cloud.google.com/billing/docs/how-to/budgets · [6] https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps · [7] https://cloud.google.com/compute/docs/instances/spot · [9] https://cloud.google.com/dataproc/docs/concepts/scheduled-deletion · [10] https://cloud.google.com/dataproc/docs/concepts/compute/supported-machine-types · [11] https://spark.apache.org/docs/4.2.1/hardware-provisioning.html · [12] https://cloud.google.com/dataproc/docs/guides/create-cluster · [13] https://cloud.google.com/dataproc/docs/guides/create-cluster · [15] https://cloud.google.com/dataproc/docs/concepts/compute/dataproc-persistent-disks · [16] https://cloud.google.com/dataproc/docs/concepts/compute/dataproc-local-ssds · [17] https://cloud.google.com/dataproc/docs/concepts/versioning/dataproc-release-2.2 · [18] https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/security · [19] https://cloud.google.com/dataproc/docs/guides/logging

## 1c. Trạng thái upload R2 thực tế (2026-12-20)

- Cloudflare CLI `cf 1.2.0` auth OK; bucket `raw` có 8 object.
- Cài `rclone v1.76.1` portable tại `C:/Users/PC/AppData/Local/hermes/cache/scratch/rclone_tool/`; config local cùng thư mục (**không nằm trong repo**). `r2:raw` list được.
- Upload thành công bằng `rclone copyto --s3-chunk-size=100M --s3-upload-cutoff=100M`:
  - `ratings.csv`: **678.260.987 B** (khớp local).
  - `genome-scores.csv`: **435.164.157 B** (khớp local).
- Upload `00_source_manifest.json` (1.196 B) chứa bytes + sha256 của 7 file local. Không lưu secret trong repo; `.gitignore` đã thêm `secrets/`.
- 5 file nhỏ đã upload từ trước bằng `cf r2 objects put`. Tổng bucket ~1,1 GB < 10 GB free tier.

Script tạo cluster để review: `cluster_create.sh` cùng thư mục. **Chưa chạy** — cần anh duyệt budget + xác nhận resource.

Nguồn mới: [29] https://spark.apache.org/docs/3.5.6/api/python/_modules/pyspark/ml/recommendation.html · [30] https://raw.githubusercontent.com/apache/spark/v3.5.10/mllib/src/main/scala/org/apache/spark/ml/recommendation/ALS.scala

## Rerun 002 (2026-12-21)
Dựng cluster từ đầu, job `2dc100653c53481a9ff22d1b8c0f1105` DONE, 15 artifact job + 5 metadata ở `runs/bigdata_gcp_002/` và R2. Cluster đã xoá. Chi tiết cách chạy/xem browser: [Run_Guide.md](../../Main/Big_Data/Run_Guide.md). ALS pilot vẫn anomaly; không thay canonical.
