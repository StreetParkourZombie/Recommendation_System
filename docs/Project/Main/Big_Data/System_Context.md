# 🎬 SYSTEM CONTEXT — BIG DATA RECOMMENDER SYSTEM

> **Trạng thái đã đối chiếu (2026-12-21):** Project Big Data architecture-first; canonical/smoke/GCP tách bạch; GCP cluster đã cleanup.
>
> **Quy ước nguồn số:** canonical 25M = `20261126_134605_09_compare_and_reversal_6b0b99be`; smoke = `bigdata_colab_sim_002`; GCP pilot = `bigdata_gcp_001`. Không trộn ba nguồn.

**Cập nhật:** 2026-12-21 03:15 GMT+7

---

**Môn:** IT252BIDA — Big Data (Thạc sĩ CNTT HUFLIT)
**Học viên:** Trần Khôi Nguyên (MIT26004)
**Nguồn project:** `D:\Master Exers\Big Data\Recomendation_System` (tái dùng từ PPNCKH)

---

## 1. Tổng quan

Đồ án gợi ý phim trên MovieLens ml-25m với trục **kiến trúc dữ liệu lớn**: Spark + HDFS + R, triển khai thử nghiệm trên Dataproc 1 master + 3 worker VM. Không đập project PPNCKH; giữ canonical run, notebook, artifact và 2 sơ đồ, chỉ đổi cách kể chuyện sang architecture-first.

- **Bài toán:** gợi ý top-10 phim; đánh giá NDCG@10 trên 3 split.
- **Dataset chính:** ml-25m, 25.000.095 tương tác, 162.541 user, 59.047 phim.
- **Compute:** Spark SQL + ALS/MostPopular; R dùng ở bước phân tích kết quả.
- **Storage:** local HDFS trên PD với RF=3 trong lúc chạy; artifact bền ở R2.
- **Serving:** simulated `get_metrics`, không REST/Flask thật.

## 2. Ba nguồn số

| Nguồn | Run ID | Vai trò |
|---|---|---|
| PPNCKH canonical | `20261126_134605_09_compare_and_reversal_6b0b99be` | bảng hiệu năng chính |
| Colab smoke | `bigdata_colab_sim_002` | notebook 22 cell chạy thật |
| GCP pilot | `bigdata_gcp_001` | bằng chứng triển khai kiến trúc |

Không trộn số. Không thay canonical bằng smoke/GCP.

## 3. Workflow

```
Raw R2 / local ml-25m
        │  gcloud compute scp / GCS staging
        ▼
HDFS /data/raw/ratings.csv
        │  Spark validation + splits
        ▼
HDFS /data/curated/ratings, /data/gold/<split>
        │  ALS + MostPopular, NDCG@10
        ▼
Artifact /tmp/runs/bigdata_gcp_001
        │  Rscript analysis_gcp.R + trace A7
        ▼
GCS staging → local → r2:runs/bigdata_gcp_001/
```

## 4. Trạng thái hiện tại

- 2 job Dataproc `DONE`; 15 artifact chốt ở repo và R2.
- `hdfs_report.txt`: 3 DataNode, 0 under-replicated block.
- Cluster `bigdata-gcp-001` đã xoá; budget alert vẫn enabled nhưng không compute mới.
- ALS pilot NDCG bất thường gần 0; không đưa vào bảng canonical, không suy luận root cause khi chưa có debug.

## 5. Ràng buộc báo cáo

- R bắt buộc, đặt ở phân tích kết quả.
- Giảng viên không yêu cầu chia cluster; Colab giả lập đúng kiến trúc là đạt. GCP pilot là phần chứng minh triển khai thêm.
- Trích IEEE theo `TLTK_Big_Data.tex`, 5 bibitem + citation riêng.
- Tên đề tài A2: **Thiết kế kiến trúc chịu lỗi có truy vết cho hệ gợi ý bằng mô phỏng Spark-HDFS trên MovieLens**.

Xem [Architecture.md](Architecture.md), [Metrics.md](Metrics.md), [Synthesis_Matrix.md](Synthesis_Matrix.md).

## 6. Fault test full 25M (DONE)

- Anh duyệt chạy fault test **full 25M** để trả lời trực tiếp câu hỏi DataNode/NodeManager/NameNode xử lý lỗi thế nào, vẫn bám gap `Synthesis_Matrix.md` §2.
- Cluster riêng `bigdata-gcp-fault-001`, 3 worker, zone c, run `bigdata_gcp_fault_001`.
- Phát hiện quan trọng: Dataproc MIG tự sửa VM (`stop w-0` → worker mới); vì vậy inject phải nhắm vào daemon HDFS/YARN với `mask && stop`.
- Kết quả: A OK (2 DataNode, 1023 under-rep, read 25.000.095 dòng OK, hồi phục 3/0); B OK (NodeManager stop, shuffle full 25M DONE có Lost/Retrying/FetchFailed); C `NOT_RUN_NO_HA`. Artifact + cleanup xong.
