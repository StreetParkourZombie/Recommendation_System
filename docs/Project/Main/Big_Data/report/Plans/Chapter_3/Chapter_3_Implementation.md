# Kế hoạch viết Chương 3 — Phân tích và đề xuất

## 1. Mục tiêu chương

Trình bày cách thiết kế và kiểm chứng hệ thống gợi ý phim phân tán trên MovieLens 25M. Chương giải thích pipeline, cách chia dữ liệu, cách tính NDCG@10 và quy trình thử nghiệm chịu lỗi; không trình bày kết quả như kết luận chính (để Chương 4).

**Câu hỏi dẫn dắt:**

- Pipeline Spark SQL–HDFS tổ chức ra sao để xử lý và truy vết dữ liệu?
- ALS và MostPopular được đánh giá thế nào dưới 3 cách chia dữ liệu?
- Khi mất một DataNode hoặc NodeManager, dữ liệu và tác vụ phản ứng ra sao?
- Artifact nào cho phép kiểm tra tính nhất quán và lần lại một lượt chạy?

## 2. Nguồn và quy tắc sử dụng bằng chứng

### 2.1 Nguồn số liệu

- **Kết quả thuật toán chính:** chỉ dùng run canonical MovieLens 25M `20261126_134605_09_compare_and_reversal_6b0b99be`, theo giao thức trong `Metrics.md` và nguồn PPNCKH. Dùng 3 split: `random80_20`, `temporal_global`, `leave_one_out`; 5 baseline: Random, MostPopular, ALS, ItemKNN, SASRec+CE; chỉ số chính NDCG@10.
- **Dữ liệu:** MovieLens 25M có 25.000.095 tương tác, 162.541 người dùng, 59.047 phim. Khi cần số lượng đánh giá theo split hoặc chi tiết protocol, lấy đúng từ nguồn canonical, không suy ra bằng cách cộng các bảng tóm tắt.
- **Triển khai:** các run GCP chứng minh Spark/HDFS/R được triển khai và artifact được ghi nhận. Không dùng số ALS pilot của GCP để thay hoặc đối chiếu hiệu năng canonical; kết quả ALS pilot có bất thường đã ghi nhận.
- **Fault tolerance:** dùng `bigdata_gcp_fault_002` làm bằng chứng chính cho thử nghiệm A/B/C full 25M; `bigdata_gcp_fault_001` chỉ bổ sung khi cần minh họa. Đây là bằng chứng chịu lỗi, không phải benchmark hiệu năng. C6 kiểm tra NameNode được ghi `NOT_RUN_NO_HA`; không tuyên bố NameNode HA.
- **Smoke Colab:** chỉ dùng để minh họa pipeline/notebook chạy được trên tập nhỏ; không gộp với MovieLens 25M hoặc kết quả GCP.
- **Nguồn đối chiếu nội bộ:** `docs/Project/Main/Big_Data/Dataset_Selection.md`, `Metrics.md`, `Architecture.md`, `Environment.md`, `Drawbacks.md`, `Synthesis_Matrix.md`, run manifests, validation summaries, fault logs và protocol canonical.

### 2.2 Quy tắc diễn giải

- Tách rõ **đề xuất thiết kế**, **quan sát từ run**, và **kết luận**. Chương 3 mô tả phương pháp; Chương 4 phân tích kết quả.
- Không gọi việc chạy trên Dataproc là bằng chứng tăng tốc hay scalability nếu không có benchmark cùng workload và điều kiện.
- Không gọi kiểm tra checksum/manifest là bảo đảm toàn bộ hệ thống luôn tái lập; nêu đúng phạm vi kiểm tra.
- Không suy rộng thử nghiệm dừng DataNode/NodeManager thành NameNode HA hoặc độ sẵn sàng toàn hệ thống.
- Mọi số đo phải truy về một nguồn cụ thể. Bảng metric chính chỉ dùng canonical; thông tin GCP/fault ghi rõ là triển khai hoặc kiểm thử.

## 3. Cấu trúc dự kiến

### 3.1 Phân tích và đề xuất giải pháp

Mở đầu bằng sơ đồ pipeline tổng thể, sau đó giải thích các thành phần theo luồng dữ liệu. Nêu đầu vào, xử lý, đầu ra và bằng chứng tạo ra ở mỗi bước.

#### 3.1.1 Bài toán và phạm vi xử lý

- Đầu vào là các đánh giá phim MovieLens, gồm người dùng, phim, điểm đánh giá và thời gian.
- Đầu ra là danh sách gợi ý top-10 và các độ đo theo từng giao thức chia dữ liệu.
- Phân biệt hai mục tiêu: so sánh chất lượng mô hình trên nguồn canonical; kiểm tra triển khai và chịu lỗi trên GCP.
- Nêu giới hạn của dữ liệu tương tác tường minh và không có nội dung review để tránh ngụ ý dùng TF-IDF review.

#### 3.1.2 Bước 1 — Nạp và kiểm tra dữ liệu

- Mô tả luồng ratings từ vùng lưu trữ đầu vào sang HDFS, sau đó kiểm tra schema và quy tắc hợp lệ.
- Quy tắc chính: trường bắt buộc không rỗng, rating trong [0.5, 5.0], timestamp không âm.
- Nêu dữ liệu lỗi được tách/quarantine thay vì âm thầm loại; tóm tắt kiểm tra bằng validation summary.
- Số liệu full 25M dùng để mô tả dữ liệu/triển khai, không thay số đánh giá canonical theo split.

#### 3.1.3 Bước 2 — Lưu trữ và xử lý phân tán

- Mô tả vai trò HDFS và replication factor 3; Spark SQL đọc, biến đổi và tổng hợp dữ liệu.
- Làm rõ ranh giới vai trò: HDFS lưu và nhân bản block; Spark xử lý job; YARN/Dataproc điều phối tài nguyên trong cấu hình triển khai.
- Mô tả các đầu ra trung gian/kết quả ở mức khái niệm, không liệt kê đường dẫn nội bộ dài trong thân bài.
- Chèn sơ đồ kiến trúc thể hiện nguồn dữ liệu, HDFS, Spark, R và lớp artifact.

#### 3.1.4 Bước 3 — Tạo tập train/test và mô hình gợi ý

- Giải thích 3 protocol: chia ngẫu nhiên 80/20, chia theo thời gian toàn cục và giữ lại 1 item mỗi người dùng.
- Giải thích vì sao cùng một mô hình có thể cho kết quả khác nhau theo protocol; tránh kết luận trước về mô hình tốt hơn.
- Mô tả ngắn ALS và MostPopular là hai mô hình trọng tâm của pipeline; nêu các baseline canonical còn lại chỉ khi cần phân biệt bảng kết quả mở rộng trong Chương 4.
- Không trình bày chi tiết cấu hình ALS ngoài những gì có trong protocol/source canonical; không tự dựng seed, tham số hoặc quy tắc lọc.

#### 3.1.5 Bước 4 — Tính độ đo và phân tích thống kê

- Định nghĩa NDCG@10 bằng công thức có số thứ tự, ký hiệu dễ đọc và giải thích ngắn.
- Mô tả cách tổng hợp NDCG theo người dùng và theo split, lấy đúng quy tắc từ canonical source.
- Trình bày vai trò của Wilcoxon signed-rank và Spearman nếu thực sự thuộc pipeline canonical; xác nhận đơn vị ghép cặp, giả thuyết và cách xử lý trường hợp thiếu trước khi viết.
- Tránh dùng p-value hay hệ số tương quan để tuyên bố quan hệ nhân quả.

#### 3.1.6 Bước 5 — Ghi artifact và truy vết

- Gom artifact theo nhóm: manifest/checksum, validation, metrics, nhật ký job, checkpoint, fault log, replica manifest và request log.
- Giải thích mỗi nhóm trả lời câu hỏi nào; không đưa danh sách filename dài vào đoạn văn.
- Mô tả kiểm tra checksum/manifest ở mức đã được xác nhận; không nói checksum chứng minh đúng nội dung tính toán.

#### 3.1.7 Bước 6 — Kiểm thử chịu lỗi

- Mô tả baseline khỏe mạnh, thao tác cô lập/dừng DataNode, kiểm tra block và đọc dữ liệu full 25M khi một DataNode vắng mặt.
- Mô tả thao tác dừng NodeManager và chạy shuffle để quan sát task mất/được thử lại hoặc fetch failure rồi phục hồi.
- Nêu kiểm tra recovery/replica và đối chiếu artifact sau thử nghiệm.
- Ghi rõ C6 (NameNode negative test) không chạy vì cấu hình không có HA; không mô tả như ca thử nghiệm thành công.
- Không trình bày các giá trị đo fault như tốc độ xử lý hoặc so sánh performance.

### 3.2 Độ đo và tiêu chí kiểm chứng

Tổ chức bảng theo nhóm, không nhồi mọi chỉ số vào một bảng:

1. **Chất lượng gợi ý:** NDCG@10, đơn vị tổng hợp, split và nguồn canonical.
2. **Kiểm tra dữ liệu:** số dòng trước/sau kiểm tra, số dòng bị từ chối, các quy tắc validation.
3. **Tính nhất quán artifact:** trạng thái manifest/checksum, bản sao đối chiếu và kết quả validation.
4. **Chịu lỗi:** trạng thái DataNode/block, kết quả đọc full dữ liệu, sự kiện retry/fetch failure và trạng thái recovery.
5. **Thống kê:** Wilcoxon/Spearman nếu được xác nhận trong protocol; ghi rõ đối tượng so sánh, không đưa ngưỡng mới.

Mỗi chỉ số phải có định nghĩa, nguồn, đơn vị/cách tổng hợp và giới hạn diễn giải. Chương 3 nêu cách đo; số kết quả và nhận xét định lượng để Chương 4.

### 3.3 Sơ đồ tuần tự

Không gộp mọi hoạt động thành một sequence duy nhất. Vẽ các sơ đồ sau, mỗi sơ đồ có ranh giới bằng chứng riêng:

#### Hình 3.3 — Chạy job mới trên GCP

- **Thành phần:** Người vận hành, notebook điều phối, Dataproc, Spark driver, HDFS, Spark/YARN, vùng artifact và journal.
- **Luồng LIVE:** người vận hành xác nhận cấu hình; notebook kiểm tra `CONFIRM_CLUSTER=True`; Dataproc tạo cluster và gửi job; Spark đọc/ghi qua HDFS; hệ thống ghi artifact và trạng thái job. Chỉ thêm bước R, manifest hoặc checksum nếu log run được chọn xác nhận.
- **Ngoài phạm vi sơ đồ:** `DRY_RUN` chỉ đọc lại log/artifact có sẵn; không tạo cluster, không chạy job cloud mới.
- **Giới hạn:** đây là luồng triển khai và tạo artifact. Không dùng metric GCP để thay kết quả đánh giá canonical.

#### Hình 3.4 — Kiểm thử lỗi và đối chiếu artifact

- **Thành phần:** Người vận hành, driver kiểm thử, DataNode, NodeManager/YARN, HDFS, Spark job, bộ kiểm tra artifact.
- **DataNode:** ghi trạng thái ban đầu; dừng một DataNode; kiểm tra block và đọc dữ liệu; khởi động lại node; xác nhận trạng thái recovery. Chỉ mô tả điều đã có trong `fault_injection_scenarios.csv` và HDFS report.
- **NodeManager:** dừng NodeManager trong lúc shuffle; thể hiện stage/task thất bại và `FetchFailed` đã ghi nhận; job tiếp theo hoàn tất. Không khẳng định từng task tự retry thành công nếu log chỉ chứng minh job sau thành công.
- **Artifact:** checksum primary không khớp thì đọc bản replica; nếu cả hai không có/không hợp lệ thì trả `NOT_FOUND`. Đây là kiểm tra artifact-level, không phải HA toàn hệ thống.
- **NameNode:** ghi chú ngoài luồng thành công: ca kiểm tra được đánh dấu `NOT_RUN_NO_HA`/giới hạn cấu hình; không vẽ nhánh recovery thành công như kết quả đã chạy.

#### Đối chiếu phương pháp và bằng chứng

| Sơ đồ/sự kiện        | Bằng chứng được phép dùng                   | Không được suy diễn                                                   |
| ------------------------- | -------------------------------------------------- | -------------------------------------------------------------------------- |
| Khởi tạo và guard LIVE | Notebook generator, driver output, journal         | DRY_RUN tạo tài nguyên hoặc chạy pipeline mới                        |
| Spark/HDFS và export     | Journal, HDFS report, validation summary, manifest | GCP là benchmark hiệu năng canonical                                    |
| DataNode/NodeManager      | Fault scenario log, driver output, HDFS report     | NameNode HA hoặc độ sẵn sàng toàn hệ thống                         |
| Replica fallback          | Fault log, replica manifest, request log           | Replica bảo đảm mọi lỗi đều phục hồi                              |
| Đánh giá mô hình     | Protocol và run canonical                         | Ghép sequence metric canonical vào run GCP pilot như cùng lượt chạy |

Không đưa DRY_RUN vào sequence chạy cloud. Dùng nhóm riêng cho các kịch bản lỗi độc lập; ghi rõ bước chỉ có trong kế hoạch nhưng chưa chạy. Không mô tả request UI như chạy ALS real-time nếu UI chỉ đọc artifact.

### 3.4 Tiểu kết chương

Tóm tắt pipeline, protocol đánh giá, nhóm độ đo, lớp truy vết và phạm vi fault test. Kết nối sang Chương 4 bằng các nhóm kết quả sẽ được trình bày, không nêu trước mô hình thắng hay diễn giải kết quả.

## 4. Hình và bảng dự kiến

| Mã dự kiến         | Nội dung                                                                    | Mục đích                                                             |
| --------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| Hình 3.1             | Pipeline tổng thể từ dữ liệu đến metric và artifact                  | Cho người đọc thấy luồng xử lý trước khi vào chi tiết       |
| Hình 3.2             | Kiến trúc triển khai Spark–HDFS–R và lớp truy vết                    | Phân biệt thành phần xử lý, lưu trữ và bằng chứng            |
| Bảng 3.1             | Các bước pipeline, đầu vào, xử lý, đầu ra                          | Theo dõi luồng end-to-end                                             |
| Bảng 3.2             | Ba protocol chia dữ liệu và cách hình thành test set                   | Làm rõ khác biệt giao thức, tránh nhầm split                     |
| Bảng 3.3             | Nhóm artifact và vai trò kiểm chứng                                     | Tóm lược truy vết mà không liệt kê path chi tiết               |
| Bảng 3.4             | Độ đo và cách tổng hợp                                                | Đảm bảo phương pháp đủ rõ để đọc Chương 4                |
| Hình 3.3             | Sequence diagram khởi chạy và ghi nhận lượt chạy GCP                  | Tách LIVE khỏi DRY_RUN và cho thấy ranh giới artifact              |
| Hình 3.4             | Sequence diagram kiểm thử lỗi DataNode, NodeManager và fallback artifact | Thể hiện nhánh lỗi đã quan sát; chú thích NameNode chưa chạy |
| Bảng 3.5 (nếu cần) | Kịch bản fault test, thao tác và bằng chứng cần quan sát             | Tách phương pháp khỏi kết quả thực nghiệm                      |

Chỉ đưa hình/bảng nếu bổ sung thông tin; tránh lặp lại cùng nội dung bằng sơ đồ và bảng. Caption tự mô tả; bảng dùng `tabularx`/cột co giãn hoặc `longtable` khi cần, không thu nhỏ chữ quá mức.

## 5. Phong cách viết

- Tiếng Việt tự nhiên, câu ngắn vừa phải, giải thích thuật ngữ khi xuất hiện lần đầu.
- Dùng từ kỹ thuật cần thiết: Spark SQL, HDFS, replication factor, ALS, NDCG@10, checkpoint, manifest. Tránh lạm dụng “kiến trúc tiên tiến”, “tối ưu”, “mạnh mẽ”, “khả năng mở rộng” nếu không có phép đo hỗ trợ.
- Không kể thao tác theo kiểu nhật ký dự án; mô tả phương pháp ở mức người đọc có thể hiểu và lần theo bằng chứng.
- Không đưa đường dẫn local, tên thư mục dài, tên máy, endpoint hoặc chi tiết giao diện vào thân bài, trừ khi cần thiết cho khả năng tái lập; phần phụ lục có thể ghi chi tiết.
- Viết số bằng chữ số khi là số liệu, tỷ lệ, tham số, thứ tự hoặc tên split; giữ định dạng nhất quán với mẫu báo cáo.
- Trích dẫn IEEE cho định nghĩa/phương pháp mượn từ tài liệu; không biến citation thành tuyên bố rằng dự án đã tái tạo toàn bộ nghiên cứu được trích dẫn.
- Công thức có số thứ tự và được gọi lại trong văn bản. Không tạo công thức trang trí nếu chỉ cần mô tả bằng lời.

## 6. Trình tự viết và rà soát

1. Khóa nguồn số canonical, protocol và tên split; lập bảng mapping claim → nguồn.
2. Vẽ pipeline/kiến trúc trước, kiểm tra tên thành phần với docs và notebook.
3. Viết 3.1 theo luồng dữ liệu; tách thiết kế khỏi kết quả.
4. Viết 3.2, xác nhận công thức NDCG và cách thống kê trực tiếp từ canonical source.
5. Viết sequence diagram, chỉ giữ message/event được code hoặc log chứng minh.
6. Thêm bảng/hình, caption, nhãn và citation IEEE cần thiết.
7. Soát từng claim định lượng với nguồn; loại số pilot khỏi bảng canonical.
8. Compile toàn báo cáo; kiểm tra citation, reference, số thứ tự, float placement, overfull/underfull và bảng tràn.
9. Mở PDF ở các trang Chương 3 để kiểm tra trực quan bảng/sơ đồ, không chỉ dựa vào log LaTeX.

## 7. Điều kiện hoàn tất

- Chương có đủ 3.1 (pipeline/đề xuất), 3.2 (độ đo), 3.3 (sequence diagram) theo cấu trúc môn học; tiểu kết nối hợp lý sang Chương 4.
- Mọi con số có nguồn phân định rõ: canonical, smoke, GCP pilot hoặc fault test.
- Không có kết luận hiệu năng dựa trên ALS pilot bất thường; không dùng pilot để thay kết quả canonical.
- Fault test ghi đúng phạm vi; C6 không chạy, không tuyên bố NameNode HA.
- Thuật ngữ, bảng, hình và công thức dễ đọc; công thức có đánh số; citation hiện đúng trong bibliography.
- Build LaTeX thành công và trang Chương 3 được kiểm tra trực quan.

## 8. Ghi chú cần xác minh trước khi viết chương

- Tìm và đọc trực tiếp canonical source `20261126_134605_09_compare_and_reversal_6b0b99be` cùng các bảng protocol, tại `docs/Project/Main/Research_Methods/Metrics.md` hoặc vị trí nguồn được tài liệu đó trỏ tới. Không lấy số tóm tắt trong docs làm dữ liệu gốc nếu cần bảng chi tiết.
- Xác nhận công thức/cách tổng hợp NDCG@10, tập người dùng hợp lệ và cách xử lý cold-start/unseen item.
- Xác nhận cấu hình ALS và MostPopular, seed, tiêu chí lọc, paired observations cho Wilcoxon/Spearman từ protocol/code nguồn.
- Kiểm tra fault test `bigdata_gcp_fault_002` logs/reports để chốt event order, phạm vi C1–C8 và bằng chứng cụ thể; không suy ra từ tên file.
- Xác nhận sơ đồ có thể phân biệt rõ pipeline đánh giá canonical với triển khai GCP pilot/fault test, vì đây là các nguồn và mục tiêu khác nhau.

### 3.3.1 PlantUML — Hình 3.3: Chạy job trên GCP

Sơ đồ chỉ mô tả lượt chạy LIVE: người vận hành xác nhận cấu hình, Dataproc tạo cluster và chạy job, rồi hệ thống ghi log/artifact. Không đưa `DRY_RUN` vào sơ đồ; dry-run chỉ đọc lại kết quả có sẵn, không phải chạy cloud. Các bước manifest/checksum và R chỉ giữ nếu log của run được chọn xác nhận có thực hiện.

```plantuml

@startuml
title Hình 3.3 — Luồng chạy job trên GCP

autonumber
hide footbox

<style>
participant {
    Padding 18
}
</style>

skinparam BoxPadding 8

actor "Người vận hành" as Op
participant "Notebook điều phối" as NB
participant "Dataproc" as DP
participant "Spark driver" as Driver
participant "HDFS" as HDFS
participant "Spark / YARN" as Spark
database "Vùng artifact" as Art
participant "Journal" as Log

Op -> NB: Chọn cấu hình chạy LIVE
NB -> NB: Xác nhận CONFIRM_CLUSTER=True
NB -> DP: Tạo cluster và gửi job
DP --> NB: Cluster sẵn sàng, job ID
DP -> Driver: Khởi chạy job
Driver -> HDFS: Đọc dữ liệu đầu vào
HDFS --> Driver: Dữ liệu đầu vào
Driver -> Spark: Gửi tác vụ xử lý
Spark -> HDFS: Đọc / ghi dữ liệu
HDFS --> Spark: Kết quả thao tác
Spark -> Art: Ghi artifact đầu ra
Spark --> Driver: Trạng thái job
Driver -> Log: Ghi trạng thái kết thúc
NB <-- Log: Trạng thái và thông tin run
NB --> Op: Trả kết quả chạy

note over NB,DP
    LIVE chỉ chạy khi guard xác nhận hợp lệ.
    DRY_RUN không thuộc luồng này.
end note

@enduml
```

**Ghi chú hiệu chỉnh theo bằng chứng:** nếu run không ghi nhận bước xuất artifact hoặc journal, bỏ message tương ứng thay vì trình bày như thao tác đã hoàn tất. Không đưa kết quả metric mô hình canonical vào luồng GCP.

### 3.3.2 PlantUML — Hình 3.4: Thử lỗi và kiểm tra artifact

Ba phần `group` dưới đây là các kịch bản độc lập. Sơ đồ tránh `alt` dài để giảm rối; ghi rõ khác biệt giữa lỗi quan sát được và kết quả chỉ là điều kiện dự phòng. Không mô tả NameNode thành HA/failover.

```plantuml

@startuml
title Hình 3.4 — Các kịch bản kiểm tra chịu lỗi

autonumber
hide footbox

<style>
participant {
    Padding 18
}
</style>

skinparam BoxPadding 8

actor "Người vận hành" as Op
participant "Bộ điều khiển kiểm thử" as Test
participant "HDFS / DataNode" as HDFS
participant "YARN / NodeManager" as YARN
participant "Spark job" as Spark
participant "Bộ đọc artifact" as Reader
database "Artifact chính" as Primary
database "Artifact replica" as Replica

group A — Dừng DataNode
    Op -> Test: Bắt đầu kiểm tra
    Test -> HDFS: Ghi trạng thái ban đầu
    Op -> HDFS: Dừng một DataNode
    Test -> HDFS: Kiểm tra block và đọc dữ liệu
    HDFS --> Test: Under-replicated, không missing block
    HDFS --> Test: Đọc dữ liệu hoàn tất
    Op -> HDFS: Khởi động lại DataNode
    Test -> HDFS: Kiểm tra recovery
    HDFS --> Test: Trạng thái sau khởi động lại
end

group B — Dừng NodeManager khi shuffle
    Op -> YARN: Dừng một NodeManager
    YARN -> Spark: Executor mất kết nối
    Spark --> Test: Stage/task lỗi; FetchFailed
    Op -> YARN: Khởi động lại NodeManager
    Test -> Spark: Theo dõi job chạy sau đó
    Spark --> Test: Job sau đó hoàn tất

    note over Test,Spark
        Không khẳng định task của job lỗi
        đã retry thành công.
    end note
end

group C — Fallback artifact
    Test -> Reader: Yêu cầu đọc artifact
    Reader -> Primary: Đọc và kiểm tra checksum
    Primary --> Reader: Checksum không khớp
    Reader -> Replica: Đọc bản replica
    Replica --> Reader: Nội dung replica
    Reader --> Test: Trả artifact từ replica

    note over Reader,Replica
        NOT_FOUND chỉ là phản hồi dự phòng
        khi không còn bản hợp lệ;
        không khẳng định đã xảy ra trong run.
    end note
end

note over Op,Test
    NameNode HA/recovery không được chứng minh
    trong các kịch bản này.
end note

@enduml
```

**Ranh giới bằng chứng:** A dùng scenario log và HDFS report; B dùng driver output, Spark/YARN log; C dùng fault log, replica manifest và request log. Nhánh `NOT_FOUND` mô tả hành vi fallback khi không còn artifact hợp lệ, không khẳng định nhánh này đã xảy ra trong run.
