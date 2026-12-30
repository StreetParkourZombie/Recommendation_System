# Kế hoạch viết Chương 4: Kết quả thực nghiệm

## 1. Mục tiêu và nguyên tắc

Chương trình bày kết quả theo ba câu hỏi: dữ liệu/job có chạy đúng không; chất lượng gợi ý đo được ra sao; hệ thống phản ứng thế nào trước các lỗi đã thử. Tăng độ sâu bằng phân tích số liệu và giới hạn, không kéo dài bằng lặp lại phương pháp ở Chương 2–3.

Kết quả gợi ý dùng pilot GCP LIVE; phần metric và fault test tách rõ. Không gọi các lượt chạy khác cấu hình là benchmark lặp, không gộp mẫu khác protocol, không suy diễn quan hệ nhân quả từ quan sát.

## 2. Nguồn bằng chứng và quy tắc

| Nhóm | Nguồn | Dùng để trình bày | Giới hạn |
|---|---|---|---|
| Chất lượng dữ liệu/job | `bigdata_gcp_003`: validation, run summary, manifest | Job hoàn tất, số dòng kiểm tra/bị loại, artifact và dấu vết | Số artifact không đại diện chất lượng mô hình; chỉ khẳng định hash sau khi đối chiếu nguồn |
| Metric theo user | `bigdata_gcp_003/metrics.csv`, `metrics.json` | Coverage và phân phối NDCG của pilot theo split/model | Đây là pilot; ALS gần 0 cần nêu như kết quả quan sát, không đoán nguyên nhân |
| Kiểm định | `analysis_gcp.R`, raw `metrics.csv`; summary chỉ dùng sau tái tính | Wilcoxon ghép cặp và Spearman trong từng split | Các `wilcoxon_summary.csv` trùng byte giữa nhiều run dù raw CSV khác; không coi summary đó là nhiều lần xác nhận độc lập |
| Fault test | `bigdata_gcp_fault_002` JSON/CSV/log/report | DataNode, NodeManager/shuffle, NameNode limitation, artifact fallback | Chỉ kết luận trong phạm vi các kịch bản đã chạy; không tuyên bố HA toàn hệ thống |
| Hình hiện có | ảnh screenshot và notebook figures | Minh họa UI/đối chiếu | Ưu tiên bảng/biểu đồ tạo từ dữ liệu có cấu trúc; ảnh chỉ bổ trợ |

### 2.1. Quy tắc số liệu thống kê

- `metrics.csv` có một dòng cho từng cặp split/model/user; `n` trong metric mô tả là số user có metric ở model đó.
- Kiểm định ghép cặp dùng giao user có đủ cả hai model. Mean trong bảng Wilcoxon phải tính trên đúng giao này, không lấy mean toàn coverage.
- Với `temporal_global`, coverage MostPopular là 30.910 user, ALS là 6.262; paired set có 6.262 user. Mean MostPopular trên paired set ≈ 0,04673; ALS ≈ 0,000213. Mean MostPopular trên coverage riêng ≈ 0,2885, không thay thế paired mean.
- `wilcoxon_summary.csv` hiện cho n=96.003 (`leave_one_out`), 158.741 (`random80_20`), 6.262 (`temporal_global`). P-value lưu 0 ở hai split không được diễn giải là xác suất bằng 0; cần tái tính/định dạng ổn định và báo dạng `< ngưỡng` hoặc scientific notation. `temporal_global` p≈2,81×10⁻²⁵⁰.
- Spearman hiện là tương quan giữa điểm NDCG per-user của ALS và MostPopular trong mỗi split, không phải độ nhất quán giữa các split. Rho hiện gần 0 ở random (≈−0,00046) và temporal (≈−0,00275); LOO là NA. Kiểm tra ties/biến hằng và ghi rõ n, không biến NA thành 0.
- P-value nhỏ không chứng minh khác biệt có ý nghĩa thực tiễn. Báo mean/median, tỷ lệ điểm dương hoặc phân phối để bổ sung; chỉ thêm effect size nếu định nghĩa và tính toán kiểm chứng được.

### 2.2. Bằng chứng fault đã xác nhận

- DataNode: live nodes 3→2→3; under-replicated blocks 0→1.023→0; missing blocks 0; lần đọc 25.000.095 dòng có trạng thái `OK`.
- NodeManager: bằng chứng UI ghi job 4 có failed stages/tasks và `FetchFailed`, job 5 thành công; kết quả scenario `OK`, 25.000.095 dòng. Chỉ mô tả retry/recovery được chứng minh bởi log; không tuyên bố cùng job tự retry nếu artifact không xác nhận.
- NameNode: `ha=false`; trạng thái `EXPECTED_LIMITATION_RECOVERY_OK`. Nêu đây là recovery drill/fail-closed theo thiết kế, không phải HA NameNode.
- Artifact fallback: checksum mismatch ở artifact chính, đọc bản replica theo manifest thành công. Nêu phạm vi artifact-level, không gọi là khôi phục toàn bộ hệ thống.

## 3. Cấu trúc đề xuất

### 4.1. Kết quả thực thi và kiểm tra dữ liệu

Mở đầu bằng cấu hình chạy ở mức khái quát, quy mô dữ liệu và trạng thái job. Bảng 4.1 tóm tắt run LIVE được chọn, trạng thái, dòng đầu vào, dòng bị loại, thời điểm/nhãn run và phạm vi validation. Chỉ giữ thông tin giúp hiểu kết quả; không chép đường dẫn project hay tên file nội bộ dài.

Phân tích ý nghĩa của số dòng được kiểm tra và số bị loại. Phân biệt kiểm tra schema/miền giá trị với đánh giá chất lượng gợi ý. Tóm tắt manifest/checksum sau khi xác minh hash thật; nêu rõ manifest bao phủ tập artifact nào.

### 4.2. Kết quả metric gợi ý trên pilot

#### 4.2.1. Coverage và thống kê mô tả

Bảng 4.2: mỗi split × model gồm số user có metric, mean NDCG, median, tỷ lệ NDCG > 0; thêm min/max hoặc percentile chỉ khi giúp giải thích phân phối. Ghi định nghĩa/mẫu số, làm tròn nhất quán.

Hình 4.1: biểu đồ coverage theo split/model. Hình 4.2: biểu đồ phân phối NDCG (box/violin hoặc histogram) nếu raw score và độ lệch phân phối đủ rõ. Không dùng biểu đồ mean đơn độc để che tỷ lệ zero/ties. Chú thích rõ đây là pilot GCP, không phải benchmark có kiểm soát.

Phân tích riêng từng split. Với `temporal_global`, giải thích chênh coverage giữa MostPopular và ALS; không coi mean trên tập khác nhau là so sánh paired. Nêu ALS score thấp như kết quả quan sát, chưa kết luận nguyên nhân.

#### 4.2.2. Wilcoxon ghép cặp

Bảng 4.3: split, số cặp, mean/median mỗi model trên paired set, Wilcoxon V, p-value đã định dạng đúng và hướng chênh lệch. Tái tính từ raw CSV của run được chọn bằng đúng logic `analysis_gcp.R`; ghi rõ xử lý user thiếu, zero/ties, `paired=TRUE`, `exact=FALSE`.

Giải thích kiểm định đánh giá khác biệt phân phối theo cặp user trong mỗi split. Không diễn giải p-value thành mức cải thiện lớn; đặt cạnh độ chênh mô tả. Nếu không thể tái tạo summary trùng hash từ raw CSV, loại kết quả đó khỏi bảng và ghi nhận vấn đề provenance trong ghi chú nội bộ, không trình bày như phát hiện.

#### 4.2.3. Spearman và giới hạn diễn giải

Bảng 4.4: split, n cặp hợp lệ, rho và trạng thái tính toán. Giải thích đây là tương quan điểm NDCG per-user giữa hai mô hình trong cùng split. LOO NA cần được giải thích sau khi xác nhận nguyên nhân qua dữ liệu/ties; không biến thành số 0.

Đối chiếu phần định nghĩa Spearman ở Chương 2–3 với code. Nếu nội dung trước nói consistency giữa split, sửa để khớp phép tính thật hoặc không đưa rho hiện tại thành bằng chứng cho consistency cross-split. Không tạo cross-split statistic khi chưa có thiết kế/mẫu ghép rõ.

### 4.3. Kết quả kiểm thử chịu lỗi

#### 4.3.1. DataNode và HDFS

Bảng 4.5: trạng thái trước/trong/sau, live DataNode, under-replicated blocks, missing blocks, số dòng đọc, kết quả. Hình 4.3: biểu đồ 3 mốc cho số DataNode và block under-replicated; dùng hai trục/panel rõ, không gây hiểu nhầm khác đơn vị. Giải thích suy giảm replica khi node dừng và phục hồi sau khi node trở lại; dữ liệu này không chứng minh mọi dạng lỗi HDFS.

#### 4.3.2. NodeManager và shuffle

Bảng 4.6: thao tác, dấu hiệu lỗi, trạng thái job/application được ghi nhận, kết quả đọc và nguồn log. Dùng screenshot Spark History như hình phụ nếu chữ đọc được; bảng/log là bằng chứng chính. Phân biệt failed job/stage với job sau thành công; không khẳng định retry cùng job khi chưa xác nhận.

#### 4.3.3. NameNode và artifact fallback

Bảng 4.7 gồm hai phần: NameNode drill với `ha=false`, trạng thái recovery có giới hạn; artifact corruption/fallback với checksum mismatch và đọc replica thành công. Nêu rõ phạm vi từng cơ chế, không nhập thành một tuyên bố fault tolerance chung.

### 4.4. Tổng hợp và giới hạn

Tổng hợp ba kết luận riêng: pipeline xử lý/validation; metric pilot và độ tin cậy thống kê; hành vi ở các fault scenario. Thảo luận chênh lệch coverage, score gần 0, ties, p-value, rho gần 0, giới hạn một/ít lượt chạy và khác biệt giữa scenario. Không quy kết anomaly cho nguyên nhân chưa kiểm chứng; không khái quát từ fault drill thành độ sẵn sàng production.

## 4. Danh mục bảng và hình dự kiến

| Mục | Nội dung | Nguồn/cách tạo |
|---|---|---|
| Bảng 4.1 | Trạng thái run LIVE và validation | run summary + validation summary |
| Bảng 4.2 | Coverage và thống kê NDCG mô tả | Tính lại từ `metrics.csv` theo split/model |
| Hình 4.1 | Coverage theo split/model | Tạo mới từ bảng 4.2 |
| Hình 4.2 | Phân phối NDCG | Raw metric CSV; chỉ thêm nếu biểu đồ truyền tải thông tin rõ |
| Bảng 4.3 | Wilcoxon ghép cặp | Tái tính từ raw CSV, không tin summary trùng hash nếu chưa đối chiếu |
| Bảng 4.4 | Spearman theo split | Tái tính từ raw paired scores; ghi NA/ties đúng |
| Bảng 4.5 | DataNode/HDFS trước-trong-sau | Fault 002 JSON/report |
| Hình 4.3 | DataNode và under-replicated blocks | Tạo mới từ các mốc fault 002 |
| Bảng 4.6 | NodeManager/shuffle | Scenario CSV, logs và Spark History |
| Bảng 4.7 | NameNode và artifact fallback | Reports, fault log, replica manifest |
| Hình phụ | Spark History hoặc screenshot liên quan | Chỉ dùng nếu dễ đọc, hỗ trợ bảng và không thay bằng chứng log |

Không cần nhồi toàn bộ danh mục nếu một bảng/hình trùng thông tin. Mục tiêu khoảng 8–12 trang tùy dàn trang; mỗi tiểu mục cần có kết quả, giải thích và giới hạn. Không kéo dài bằng lặp định nghĩa metric đã trình bày ở chương trước.

## 5. Quy trình triển khai và kiểm chứng

1. Đối chiếu schema/nguồn từng CSV, JSON và log; chọn rõ run cho mỗi bảng.
2. Tái tính mô tả metric, paired counts, Wilcoxon và Spearman từ raw scores; kiểm tra hash summary, ties, NA và cách làm tròn.
3. Tạo script tái lập bảng/biểu đồ; lưu cùng project, nhưng báo cáo chỉ mô tả phương pháp và nguồn ở mức cần thiết.
4. Kiểm chứng từng claim fault với scenario, log và trạng thái thực tế; không suy rộng ngoài kịch bản.
5. Viết chương theo câu hỏi kết quả, tránh lặp phương pháp và tránh diễn đạt máy móc.
6. Compile toàn báo cáo; kiểm tra tham chiếu, caption, đơn vị, overflow, độ đọc biểu đồ và phân trang.
7. Rà soát nội dung ngoài phạm vi trong plan/chương trước khi chốt.

## 6. Điều kiện hoàn tất

- Bảng/hình có nguồn, mẫu số, đơn vị, caption và được phân tích trong văn bản.
- Coverage từng model tách khỏi paired subset; mọi test tái tạo được từ raw data.
- Spearman được mô tả đúng nghĩa và LOO NA được giữ nguyên nếu chưa xác minh.
- Fault claims khớp log, không phóng đại HA, retry hoặc khả năng phục hồi.
- Nội dung và kết quả bám đúng phạm vi đề tài.
- Chương có chiều sâu từ kết quả và thảo luận, không phải từ lặp nội dung.

## 7. Nguồn cần đối chiếu

- `docs/Project/Main/Big_Data/runs/bigdata_gcp_003/`
- `docs/Project/Main/Big_Data/runs/bigdata_gcp_fault_002/`
- `scripts/Big_Data/analysis_gcp.R` và script tạo notebook liên quan
- `notebooks/Big_Data/01_Cluster_Pipeline.ipynb`
- `notebooks/Big_Data/02_Fault_Tolerance.executed.ipynb`
- `docs/Project/Main/Big_Data/report/Big_Data/MauBaoCao_Latex_Test/chuong2.tex`
- `docs/Project/Main/Big_Data/report/Big_Data/MauBaoCao_Latex_Test/chuong3.tex`
- `docs/Project/Main/Big_Data/report/References/MIT26203_NGUYENNGOCHUY/bigdata.pdf` — chỉ tham khảo cách tổ chức bảng, hình và thảo luận.

