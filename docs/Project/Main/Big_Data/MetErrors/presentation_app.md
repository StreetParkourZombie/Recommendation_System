# 🐛 PROBLEMS MET — PRESENTATION / APP (BIG DATA)

**Cập nhật:** 2026-12-21 03:15 GMT+7

Big Data không có app thật; phần này ghi lỗi trình bày/slide/báo cáo.

---

## 1. Không có REST/Flask app

- **Vấn đề:** P10 có Flask; project Big Data không triển khai HTTP service.
- **Cách xử lý:** ghi rõ lớp serving mô phỏng bằng `get_metrics`; bằng chứng `request_log.csv`.
- **Không được viết:** "REST API deployed", "Flask serving thật".

## 2. Sequence diagram bị thiếu ở bản đầu

- **Triệu chứng:** báo cáo chỉ có sơ đồ pipeline, thiếu sequence diagram mục 3.3 theo `Report_Structure.md`.
- **Cách sửa:** thêm sequence diagram mermaid cho luồng user → notebook/gcloud → Spark master → worker/HDFS → artifact.
- **Trạng thái:** đã có trong `Report_Draft_Big_Data.md` mục 3.3.

## 3. `Report_Guide.png` vắng trong repo

- **Triệu chứng:** không còn file mẫu để đối chiếu format.
- **Cách xử lý:** dùng cấu trúc `docs/About/Report_Structure.md` và style project Deep Learning; ghi rõ file gốc không còn trong repo.
- **Không bịa** nội dung file mẫu.

## 4. Tên đề tài dễ bị bắt bẻ

- **Vấn đề:** tên A ban đầu dùng "tái lập"; giảng viên có thể hỏi tính mới.
- **Cách sửa:** dùng A2: **Thiết kế kiến trúc chịu lỗi có truy vết cho hệ gợi ý bằng mô phỏng Spark-HDFS trên MovieLens**.
- **Không dùng:** "Xây dựng hệ thống...", "Nghiên cứu về...", dấu chấm cuối.

## 5. Trích dẫn CORE

- **Vấn đề:** dễ ghi nhầm `CORE 2024 A` / `CORE 2025 A`.
- **Cách sửa:** ghi `In Proc. ... 2025. Hội nghị ACM RecSys: ICORE2026 A, CORE2023 A, CORE2021 A.` — xếp chuỗi hội nghị.

## 6. Slide/figure

- Không chạy script sinh slide bị lock PowerPoint trong project này.
- Figure R: `figures/ndcg_by_split.png` thật, sinh bằng base graphics trên GCP; smoke có bản ggplot2 riêng. Không trộn hai PNG.

## 7. Không nhầm VM auto-repair với DataNode failover

- Khi stop worker VM, Dataproc thay worker mới (`Live datanodes 3 → 4`); không được gọi là "HDFS chịu lỗi DataNode".
- Muốn nói DataNode failure phải tắt **daemon** (`hadoop-hdfs-datanode.service` đã mask) và capture `Live datanodes (2)` + `Under replicated > 0` + read full 25M OK.

## Cập nhật cấu trúc code & notebook (2026-12-25)

- Script Dataproc/fault đã chuyển từ `docs/Project/Plans/Big_Data/` sang `scripts/Big_Data/`; thư mục plan chỉ giữ `.md`. Thư viện dùng chung ở `src/bigdata/`; giao diện thống nhất ở `notebooks/Big_Data/` (`00_Big_Data_Overview`, `01_Cluster_Pipeline`, `02_Fault_Tolerance`, mặc định `DRY_RUN=True`).
- **Đã test full notebook 01 (6/6 cell `OK`)** trên artifact thật `bigdata_gcp_002` ở chế độ DRY-RUN replay: 113 dòng log real-time, `metrics.csv` 546.660 dòng, 4 biểu đồ SVG inline, R PNG pilot gắn nhãn *không đưa vào §4.1*, 0 lỗi. **Không tạo cluster**, không đổi bảng canonical.
