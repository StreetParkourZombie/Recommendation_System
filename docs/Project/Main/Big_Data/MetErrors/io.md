# 🐛 PROBLEMS MET & SOLUTIONS — I/O (BIG DATA)

**Cập nhật:** 2026-12-21 03:15 GMT+7

Ghi lỗi I/O khi staging dữ liệu, cài dependency và export artifact.

---

## 1. Cloudflare CLI từ chối file >300 MB

- **Triệu chứng:** `Files larger than 300 MB can be uploaded using the S3 Compatibility API or Workers`.
- **File:** `ratings.csv` 678.260.987 B, `genome-scores.csv` 435.164.157 B.
- **Cách sửa:** cài rclone 1.76.1 portable, dùng S3-compatible API:

```bash
rclone copyto src r2:raw/ratings.csv \
  --s3-chunk-size=100M --s3-upload-cutoff=100M \
  --transfers=4 --checkers=4 --retries=3
```

- **Kết quả:** bucket `raw` có 8 object, ~1,1 GB.

## 2. VM Dataproc không có outbound internet

- **Triệu chứng:** apt/pip/curl tới `deb.debian.org`, `pypi.org`, `github.com`, R2 endpoint đều timeout.
- **Cách sửa:** download `r-base-core.deb` và rclone Linux zip từ local, upload GCS staging, master `gsutil/gcloud storage cp` về rồi `dpkg -i`/`unzip`.
- **Kết quả:** R 4.2.2 chạy; R layer dùng base graphics, không ggplot2.

## 3. Artifact không gọi R2 trực tiếp từ VM

- **Triệu chứng:** rclone trên master timeout khi `lsd r2:`.
- **Cách sửa:** job copy artifact vào `gs://<staging>/runs/bigdata_gcp_001/`; local kéo GCS rồi rclone lên R2.
- **Kết quả:** 15 artifact, flat prefix `r2:runs/bigdata_gcp_001/`.

## 4. GCS nested prefix

- **Triệu chứng:** `gcloud storage cp -r ART DEST/` tạo `runs/<RUN>/<RUN>/...`.
- **Cách sửa:** upload lại từ thư mục con lên prefix flat; `rclone purge` prefix nested cũ.
- **Bài học:** luôn liệt kê object sau copy; không tin cây cấu trúc thư mục đích.

## 5. SCP qua IAP và đường dẫn có dấu cách

- `gcloud dataproc ssh` không tồn tại trong SDK 596; dùng `gcloud compute ssh ... --tunnel-through-iap`.
- Bash script chứa path `C:/Users/PC/AppData/Local/Google/Cloud SDK/...` dễ split nhầm; dùng Python `subprocess` list args.
- Một lần `gcloud compute scp` lớn qua IAP bị `Remote side unexpectedly closed network connection`; chuyển sang upload GCS rồi master kéo nội bộ.

## 6. Secret

- `secrets/R2_Info.md` local, đã thêm `secrets/` vào `.gitignore`.
- Kiểm tra: `git check-ignore -v secrets/R2_Info.md` sạch.

## 7. `hdfs fsck / -files -blocks -locations` crash Plink

- **Triệu chứng:** `gcloud compute ssh` thoát `rc=3221225477` sau khi in hàng ngàn dòng block location của full 25M.
- **Nguyên nhân:** stdout quá lớn qua Plink/gcloud.cmd trên Windows.
- **Cách sửa:** `hdfs dfsadmin -report` + `hdfs fsck /` + `hdfs fsck <1 file part-00000...> -files -blocks -locations`.

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.

## 13. ZONE_RESOURCE_POOL_EXHAUSTED ở asia-southeast1-a khi tạo cluster qua notebook (2026-12-25)
- Lần LIVE thứ 2: regional placement chọn `asia-southeast1-a`, cả 3 worker lỗi `ZONE_RESOURCE_POOL_EXHAUSTED`; cluster `bigdata-gcp-003` rơi state `ERROR` và không tự xoá vì `atexit` đăng ký **sau** lệnh create.
- Sửa `scripts/Big_Data/run_gcp_pilot.py`: thêm `--zone` (mặc định `asia-southeast1-c`, `auto` = regional), chuyển đăng ký `atexit` + `active` **trước** lệnh `clusters create` để mọi lỗi tạo cluster tự cleanup. Đã xoá cluster ERROR tay, `clusters list` rỗng.
- Notebook 01 truyền `--zone asia-southeast1-c` (không truyền `--workers`; topology vẫn chốt cứng 3 worker trong driver).
