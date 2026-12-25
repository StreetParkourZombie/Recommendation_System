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
