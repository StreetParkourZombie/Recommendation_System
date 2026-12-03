# Kế hoạch viết Chương 4: Kết quả thực nghiệm và thảo luận

## Mục tiêu

Lập khung triển khai **Chương 4** trong bản Test. Chương 4 là chương mới, chưa có bản Base tương ứng. Vì vậy không giả sử có sẵn cấu trúc hoặc nhãn cũ; cấu trúc được thiết kế từ nhịp trình bày kết quả của `MAIVANTRONGNGHIA_MIT26206.pdf`, từ các bảng phụ lục trong slide thuyết trình, và từ số liệu đã kiểm trong artifact của dự án.

Phạm vi đợt này: **viết plan, chưa viết thân Chương 4**. Khi triển khai, chỉ viết trong `MauBaoCao_Latex_Test`. Không đụng Base, không copy sang Main khi chưa có xác nhận. Không commit khi chưa được yêu cầu.

## Đường dẫn làm việc

- Test: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test`
- Main: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Main`
- Base: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Base`
- Kế hoạch này: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\Plans\Chapter_4\Chapter_4_Implementation.md`
- Quy tắc trình bày: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Rules\Research Methods\report_writing_conventions.md`
- Báo cáo tham khảo: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\References\MAIVANTRONGNGHIA_MIT26206.pdf`
- Slide thuyết trình: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion.pptx`
- Máy sinh slide: `d:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py`
- Máy sinh ảnh kết quả: `d:\Master Exers\Big Data\Recomendation_System\scripts\generate_slide_figures.py`

## Quyết định thiết kế

1. Chương 4 có tiêu đề đề xuất: `Kết quả thực nghiệm và thảo luận`.
2. Chương 4 mở rộng phần kết quả đã được nén ở Chương 3. Không copy nguyên đoạn Chương 3; mỗi bảng trong Chương 4 phải có phân tích mới: điều kiện đo, con số, hệ quả đối với giả thuyết.
3. Chương 4 chỉ được thêm vào bản Test sau khi xác nhận báo cáo cho phép vượt khung ba chương của mẫu Base. Nếu không được phép, dùng nội dung plan này cho phần phụ lục kết quả hoặc gộp chọn lọc vào `3.5.1`.
4. Không dùng `MauBaoCao_Latex_Base/chuong4.tex` vì file không tồn tại. Không tự đặt nhãn trùng với Chương 1–3.
5. Mục tiêu độ dài: `10–12` trang, tính từ trang bắt đầu Chương 4 đến trang bắt đầu KẾT LUẬN trong `main.toc`. Không thêm đoạn chỉ để đạt số trang.

## Nguyên tắc cố định

1. `Test -> verify -> Main`. Không đi tắt.
2. Mọi con số lấy từ artifact/log mới nhất. Slide chỉ dùng để chọn nhịp trình bày và kiểm tra cách diễn đạt. Khi slide cũ mâu thuẫn artifact, dùng artifact.
3. Không dùng số stale: `0,2584`, `0,1364`, `0,0474`, `0,2556`, `0,1311`, `0,0467`, `158.688`, `6.219`, `96.003`, `0,0163`, `0,0188`, `0,0067`, `3+ seed`, `Không dùng GPU`, `Bộ nhớ chưa đo` nói chung, `Nemenyi chưa chạy`.
4. Giữ giới hạn thật: `seed 42`, `local[4]`, `1 seed`, ngưỡng `rating >= 4,0`, `top-10`, `min_train 5`.
5. Bốn mô hình MostPopular, Random, ALS, ItemKNN dùng chung tập đánh giá trong phép thử; SASRec + CE chạy trên GPU RTX 4050 Laptop 6 GB và có tập đánh giá khác. Không xếp SASRec vào Nemenyi; vẫn đưa SASRec vào bảng chất lượng, bảng cặp và bảng chi phí với ghi chú rõ.
6. Nemenyi đã chạy: `CD = 0,0663` hạng trung bình. Ghi đúng trạng thái đã chạy; không dùng câu ghi chú cũ của slide nói `Nemenyi chưa chạy`.
7. `serendipity@10` đã đo theo định nghĩa hẹp trên 5.000 người dùng; định nghĩa đầy đủ cần mô hình tham chiếu nguyên thuỷ thì chưa đo. Không viết gộp `serendipity chưa đo`.
8. Tách ba nhóm số: chất lượng chính thức, kiểm toán cách chia, chi phí riêng. Không so chéo chi phí GPU benchmark với thời gian chạy CPU, không so điểm giữa các cách chia có tập người dùng khác nhau bằng phép ghép cặp.
9. Câu dẫn đứng ngay trước mỗi bảng/hình. `FloatBarrier` đứng ngay sau mỗi bảng/hình. Caption bảng ở trên, caption hình ở dưới.
10. Bảng cao dùng `longtable`; không dùng `table` + `tabularx` cho bảng 20 dòng. Kiểm tra không có cột trống, không overflow, không che số trong caption.
11. Văn phong theo `report_writing_conventions.md`: câu thường trước, thuật ngữ sau; tên chuẩn `MostPopular`, `Random`, `ALS`, `ItemKNN`, `SASRec + CE`, `CPU`, `GPU`, `VRAM`, `seed 42`; tránh Việt hóa quá mức; không đưa cú pháp nguồn hay đường dẫn nội bộ vào thân báo cáo.
12. Mọi viết tắt định nghĩa đúng một lần bằng lệnh định nghĩa viết tắt của tài liệu tại lần dùng đầu. Không định nghĩa lại nếu đã có ở Chương 1–3.

## Cấu trúc đề xuất cho Chương 4

### Giới thiệu chương

Không đánh số. Nhịp giống báo cáo tham khảo và đúng quy tắc giới thiệu chương:

- Mở bằng một tình huống: cùng năm mô hình nhưng đổi cách chia thì điểm, thứ hạng và quyết định đọc kết quả đổi.
- Một câu cho mỗi mục `4.1` đến `4.7`, gọi bằng tham chiếu section.
- Ba hoặc bốn kết quả người đọc nắm được sau chương.
- Không nêu tên bảng, tên hình, số chi tiết, định nghĩa chỉ số.

### 4.1 Tổng quan thực nghiệm

`section` đề xuất: `Thiết lập thực nghiệm`.

| Mục | Nội dung | Float |
|---|---|---|
| 4.1.1 | Cấu hình khóa: MovieLens ml-25m, `25.000.095` dòng, `162.541` người dùng, `59.047` phim; `seed 42`, `local[4]`, `rating >= 4,0`, `top-10`, `min_train 5`, Spark 4.2.0 driver 6g, SASRec torch 2.14.1+cu126/CUDA 12.6/RTX 4050 Laptop 6.140 MiB, `tuning budget 0`. | `tab:cauhinh` |
| 4.1.2 | Năm mô hình và ba cách chia: `Random 80/20`, `Temporal`, `Leave-One-Out`; giải thích `R/T/LOO`; nêu phạm vi fit `FULL 162.541 người`. | `tab:ghiao` |
| 4.1.3 | Trạng thái số liệu: đã có audit, chất lượng, cặp kiểm định, Nemenyi, chi phí; `serendipity@10` hẹp đã đo, định nghĩa đầy đủ chưa đo; không có Latency P99, throughput chuẩn, FLOP, trace bộ nhớ liên tục. | Không |

### 4.2 Kết quả kiểm toán cách chia

`section` đề xuất: `Kết quả kiểm toán cách chia tập`.

| Mục | Nội dung | Float |
|---|---|---|
| 4.2.1 | Bảng audit: SLI toàn cục, SLI theo người dùng, số người dùng được đánh giá, tỷ lệ item chưa từng xuất hiện, quyết định `SAFE/WARN/BLOCK`. Số đã kiểm: Random `100,0%`/`98,9158%`/`158.626`/`0,0573%`; Temporal `0,0%`/`0,0%`/`6.214`/`8,7595%`; LOO `99,9988%`/`0,0%`/`95.977`/`0,0388%`. Tỷ lệ mẫu lớn nhất/nhỏ nhất `25,5272`. | `tab:audit` |
| 4.2.2 | Biểu diễn trực quan: cột SLI toàn cục màu xanh lá nhạt, cột SLI theo người dùng màu cam, đường số người dùng màu đỏ đậm đặt ngoài vùng cột. Caption nêu đúng hai định nghĩa và ba cách chia. | `fig:sli` |
| 4.2.3 | Giải thích ba quyết định chặn: Random chặn vì rò rỉ theo người dùng; Temporal và LOO chặn so sánh chéo vì lệch mẫu. Không nói Temporal hoặc LOO `sạch` một cách chung chung; phải kèm điều kiện. | Không |

### 4.3 Chất lượng và thứ hạng mô hình

`section` đề xuất: `Kết quả chất lượng và đảo thứ hạng`.

| Mục | Nội dung | Float |
|---|---|---|
| 4.3.1 | Bảng chất lượng đầy đủ: năm mô hình × sáu chỉ số theo `R/T/LOO`. Lấy trực tiếp bảng phụ lục A1 và `comparison.json`. Có `Hit@10` và `Novelty@10` — hai cột Chương 3 chưa trình bày. Random có `Hit/Coverage` là `—`, không tự điền 0. | `tab:chatluong` |
| 4.3.2 | Biểu đồ nhóm NDCG@10 của năm mô hình theo ba cách chia. Giá trị: ItemKNN `0,2679/0,1409/0,0461`; ALS `0,2581/0,1332/0,0469`; SASRec + CE `0,1570/0,1596/0,0904`; MostPopular `0,0852/0,0455/0,0183`; Random `0,0003/0,0009/0,0001`. Chú thích nêu SASRec + CE có tập đánh giá khác. | `fig:ndcg` |
| 4.3.3 | Bảng đổi mô hình có điểm cao nhất: Random → ItemKNN, Temporal → SASRec + CE, LOO → SASRec + CE; `best_model_reversals_found = 2`. Không viết `ALS thắng ở mọi cách chia`. Nếu cần nói cột `winner`, phải giải thích đó là kết quả so với Random, không phải mô hình cao nhất. | `tab:dao` |

### 4.4 Thiên lệch phổ biến và chỉ số danh mục

`section` đề xuất: `Thiên lệch phổ biến và độ phủ`.

| Mục | Nội dung | Float |
|---|---|---|
| 4.4.1 | Bảng `Coverage`, `Novelty`, `Diversity`, `Popularity Bias Ratio` của năm mô hình theo `R/T/LOO`. Ví dụ đã kiểm: tỷ lệ thiên lệch của MostPopular `158,5625/101,2576/165,2696`; ALS `18,6563/12,6917/17,3056`; SASRec + CE `8,9261/8,7073/10,2298`; Random `1,0/0,9035/1,0`. | `tab:thienlech` |
| 4.4.2 | Biểu đồ nhóm tỷ lệ thiên lệch theo ba cách chia; dùng thang log nếu cần để MostPopular không che các mô hình còn lại. Caption nêu rõ thang hiển thị. | `fig:thienlech` |
| 4.4.3 | Đọc ngược chiều: Random có Diversity cao nhất `0,841/0,8296/0,84` nhưng NDCG gần 0; MostPopular có Coverage thấp nhất nhưng chi phí nhỏ nhất. Không kết luận đa dạng đồng nghĩa chất lượng. | Không |

### 4.5 Kiểm định thống kê

`section` đề xuất: `Kiểm định thống kê và độ tin cậy`.

| Mục | Nội dung | Float |
|---|---|---|
| 4.5.1 | Bảng 20 cặp Wilcoxon signed-rank hai phía, gồm `n`, `p`, khoảng tin cậy 95%, hệ số `r`, lấy từ `paired_stats.json`. Dùng `longtable`. Giữ đúng `LOO: ALS – KNN` với `p = 0,153`, khoảng `−0,0003 … 0,0018` → không khác biệt có ý nghĩa thống kê. Không dùng ghi chú `Nemenyi chưa chạy` của slide. | `tab:cap` |
| 4.5.2 | Bảng Friedman và Nemenyi trên bốn mô hình dùng chung người đánh giá. Giữ hạng trung bình Random `2,8195/2,7388/2,5397`; ALS `1,8774/2,0877/2,4180`; ItemKNN `1,8395/2,0783/2,4290`; MostPopular `2,8195/2,7388/2,5397` theo artifact; `CD = 0,0663`. Theo artifact, chỉ cặp ALS–ItemKNN không vượt `CD`; các cặp còn lại vượt `CD`. Ghi rõ SASRec bị loại khỏi phép thử này do tập đánh giá khác. | `tab:nemenyi` |
| 4.5.3 | Ba kết luận ngắn nối H1–H4: có đổi mô hình điểm cao nhất; định nghĩa rò rỉ cho kết luận trái nhau; bộ chỉ số thiên lệch đổi theo mẫu; ba cặp cách chia bị chặn. Không viết kết luận vượt quá số có trong bảng. | Không |

> Lưu ý số liệu: Chương 3 hiện chỉ nêu `Random khác ba mô hình; ALS và ItemKNN không khác`, nhưng artifact Nemenyi cho thấy MostPopular cũng khác ALS và ItemKNN. Khi viết Chương 4 phải dùng artifact. Nếu user cho phép sửa Chương 3, cập nhật câu kết luận ở `tab:kqxephangnemenyi`; nếu không, Chương 4 ghi đúng artifact và không trích câu cũ của Chương 3.

### 4.6 Chi phí và phạm vi triển khai

`section` đề xuất: `Chi phí thực nghiệm`.

| Mục | Nội dung | Float |
|---|---|---|
| 4.6.1 | Bảng tham số mô hình và thời gian theo `R/T/LOO`: Random `48,1/17,1/34,2 s`; MostPopular `10,5/2,5/3,8 s`; ItemKNN `203,1/88,0/172,3 s`; ALS `103,7/65,9/91,6 s`; SASRec + CE `2056,0/1042,0/1795,5 s` GPU. Ghi đây là thời gian chạy chất lượng, không phải tổng chi phí benchmark. | `tab:thamso` |
| 4.6.2 | Bảng chi phí CPU đã chốt trong Chương 3: MostPopular `15,3 s`, Random `111,1 s`, ALS `286,7 s`, ItemKNN `499,7 s`. Không thay bằng tổng cộng từ slide A3 (`16,8/99,4/261,2/463,4`) khi đang đối chiếu với `tab:kqchiph`. Nếu giải thích khác biệt, nêu rõ khác định nghĩa phép đo, không tự sửa số. | `tab:chipucpu` |
| 4.6.3 | Bảng GPU benchmark riêng: năm mô hình, cùng RTX 4050 Laptop 6 GB; tổng thời gian `0,91/441,11/382,73/1.204,83/1.269,70 s`; RAM max, VRAM max, đọc/ghi đĩa lấy từ `gpu_cost_benchmark.json`. Ghi rõ benchmark này không so trực tiếp với bảng CPU. | `tab:chipugpu` |
| 4.6.4 | Đoạn định tính: giá trị là dừng so sánh sai trước khi tốn tài nguyên. Không gán số tiền, không đưa ROI giả, không suy throughput từ SASRec score gần 0. | Không |

### 4.7 Serendipity, giới hạn và tổng kết

`section` đề xuất: `Thảo luận kết quả`.

| Mục | Nội dung | Float |
|---|---|---|
| 4.7.1 | `serendipity@10` theo định nghĩa hẹp: MostPopular `3,37671/1,789688/0,251748`; Random `0,021797/0,139969/0,0` theo `R/T/LOO`. Nêu rõ mốc novelty là tương tác tích cực trong tập huấn luyện; định nghĩa đầy đủ cần mô hình nguyên thuỷ thì chưa đo. | `tab:serendipity` |
| 4.7.2 | Giới hạn: một seed; `local[4]` không phải cụm phân tán; SASRec khác tập đánh giá; chưa có trace bộ nhớ liên tục, Latency P99, throughput chuẩn, FLOP; không ngoại suy sang miền dữ liệu khác. | Không |
| 4.7.3 | Tổng kết chương: ba đến bốn câu nối audit → chất lượng → kiểm định → chi phí; không nêu số chi tiết, không nêu tên bảng. | Không |

## Ánh xạ nguồn

| Nguồn | Dùng cho Chương 4 |
|---|---|
| `MAIVANTRONGNGHIA_MIT26206.pdf` | Nhịp `scope/caveats -> cấu hình -> bảng chính -> ba nhận xét có số -> biểu đồ phụ -> giới hạn`; câu dẫn có nội dung, không chỉ `Bảng trình bày...`; caption có nhãn `(sơ bộ)`, `(riêng)` khi cần; bảng tự đứng được. Không copy đề tài, số liệu, tên mô hình hay kết luận của báo cáo đó. |
| `PPNCKH_DeCuong_15slides_Self-Adjustion.pptx` | Slide phụ lục 1–3: bảng chất lượng đầy đủ, 20 cặp kiểm định, tham số và chi phí. Slide 17–19 là nguồn trình bày; bản `extracted.txt` đã stale, không dùng số từ đó. |
| `generate_slides.py` | Đối chiếu chính tả tiêu đề bảng phụ lục, danh sách 20 cặp, bảng tham số và GPU benchmark. Ghi chú `Nemenyi chưa chạy` trong script là stale; artifact mới hơn. |
| `generate_slide_figures.py` | Tham khảo cách dựng biểu đồ SLI và biểu đồ tụt điểm; không copy ảnh slide làm ảnh chụp minh chứng. |
| `results/poc6_random80_20.json`, `results/poc6_temporal_global.json`, `results/poc6_leave_one_out.json` | Số dòng train/test, mốc thời gian, rò rỉ, item chưa thấy, cold-start, số người dùng. |
| `docs/Project/Main/Presentation/Slides/audit_report.json` | SLI toàn cục, SLI theo người dùng, số người dùng được đánh giá, quyết định audit, tỷ lệ lệch mẫu `25,5272`. |
| `runs/20261126_134605_09_compare_and_reversal_6b0b99be/outputs/comparison.json` | Năm mô hình × ba cách chia: NDCG, MRR, Hit, Coverage, Novelty, Diversity, thời gian, population note, `reversals_found`, `best_model_reversals_found`. |
| `runs/20261126_134612_12_paired_stats_54c01e2b/outputs/paired_stats.json` | 20 cặp Wilcoxon, CI 95%, hệ số `r`. |
| `reports/nemenyi_posthoc.json` | Friedman, Nemenyi, hạng trung bình, `CD = 0,0663`, ghi chú loại SASRec. |
| `reports/gpu_cost_benchmark.json` | GPU benchmark riêng: RAM max, VRAM max, I/O, tổng thời gian, cảnh báo không so với CPU. |
| `reports/serendipity@10.json` | Giá trị `serendipity@10` định nghĩa hẹp và trạng thái định nghĩa đầy đủ. |
| `results/g3_crosscheck.json` | Bằng chứng cross-check 25.000.095 dòng và `gate_G3_passed = true`; chỉ dùng nếu cần nói về độ tin cậy dữ liệu. |
| `report_writing_conventions.md` | Ngôn ngữ, float, số stale, thuật ngữ, trạng thái phép đo, bảng tự đứng được. |

## Nhãn đề xuất

Không dùng gạch dưới trong khóa nhãn. Danh sách dự kiến:

- Section: `sec:ketqua_thucnghiem`, `sec:thietlap`, `sec:audit_chia`, `sec:chatluong`, `sec:thienlech`, `sec:kiemdinh`, `sec:chiphi`, `sec:thaoluan`, `sec:tongket_c4`.
- Subsection: `subsec:cauhinh`, `subsec:ghiao`, `subsec:trangthai`, `subsec:auditketqua`, `subsec:audithinh`, `subsec:auditquyetdinh`, `subsec:chatluongbang`, `subsec:chatluonghinh`, `subsec:daothu`, `subsec:thienlechbang`, `subsec:thienlechhinh`, `subsec:capkiemdinh`, `subsec:nemenyi`, `subsec:ketluankiemdinh`, `subsec:thamso`, `subsec:chipucpu`, `subsec:chipugpu`, `subsec:chiphidoc`, `subsec:serendipity`, `subsec:gioihan`, `subsec:tongket_c4_noi`.
- Float: `tab:cauhinh`, `tab:ghiao`, `tab:audit`, `fig:sli`, `tab:chatluong`, `fig:ndcg`, `tab:dao`, `tab:thienlech`, `fig:thienlech`, `tab:cap`, `tab:nemenyi`, `tab:thamso`, `tab:chipucpu`, `tab:chipugpu`, `tab:serendipity`.

Trước khi viết, quét toàn bộ `MauBaoCao_Latex_Test` để đảm bảo các khóa trên chưa tồn tại. Nếu trùng, đổi khóa mới, không tái dùng nhãn cũ.

## Float và ảnh cần tạo

1. `fig:sli`: sinh lại từ `audit_report.json`; cột `Toàn cục` dùng xanh lá nhạt, cột `Tương đối` dùng cam, đường số người dùng dùng đỏ đậm; chú thích đặt ngoài vùng cột.
2. `fig:ndcg`: sinh từ `comparison.json`; nhóm năm mô hình theo ba cách chia; có ghi chú SASRec + CE khác tập đánh giá.
3. `fig:thienlech`: sinh từ `comparison.json`; nếu dùng thang log thì ghi rõ trong caption.
4. Mỗi ảnh mới có script sinh trong `MauBaoCao_Latex_Test/scripts`, file ảnh nằm trong `MauBaoCao_Latex_Test/figures`, có câu dẫn và `FloatBarrier`.
5. `tab:cap` dùng `longtable`; các bảng còn lại dùng `tabularx` nhưng phải kiểm tra độ rộng. Cột cuối không được trống; ô số phải kèm điều kiện hoặc có caption giải thích thứ tự cột.
6. `fig:ndcg` đã có sẵn `kq_ndcg.png` trong bản Test; nếu sinh lại thì giữ tên file và kiểm tra màu, chú thích, trục. `fig:thienlech` phải tạo mới từ `comparison.json`.

## Quy trình triển khai

### Pha 0 — Khóa phạm vi

1. Xác nhận user cho phép thêm Chương 4 vào báo cáo. Nếu chưa, dừng ở plan.
2. Ghi trạng thái hiện tại của `MauBaoCao_Latex_Test/chuong3.tex` và `main.tex`.
3. Không mở bản Main để ghi. Không đụng Base.
4. Tạo `chuong4.tex` mới trong Test; tạo thư mục plan này nếu chưa có.

### Pha 1 — Khóa số liệu

1. Mở lại các artifact ở mục `Ánh xạ nguồn`; copy số vào bảng dự thảo ngoài thân báo cáo.
2. Đối chiếu ba nhóm xung đột đã biết:
   - slide/extracted text dùng `0,2584`, `0,2556`, `158.688`, `6.219`, `96.003` → bỏ;
   - slide ghi `Nemenyi chưa chạy` → bỏ, dùng artifact `nemenyi_posthoc.json`;
   - slide ghi `serendipity chưa đo` → chỉ đúng với định nghĩa đầy đủ, không đúng với định nghĩa hẹp.
3. Không dùng tổng thời gian A3 thay cho `tab:kqchiph` khi chưa làm rõ định nghĩa.
4. Ghi chú nguồn trong đoạn cận bảng bằng lời tự nhiên; không dán đường dẫn tệp vào thân báo cáo.
5. Quét `main.vt` sau hai pass dịch. Các tên đã định nghĩa ở Chương 1–3 gồm `ALS`, `CORE`, `DIKW`, `DSRM`, `FINER`, `IEEE`, `NDCG@10`, `Nemenyi`, `ROI`, `SJR`, `SLI`, `W5H2`; Chương 4 không gọi định nghĩa lại các tên này.

### Pha 2 — Viết cấu trúc và bảng

1. Tạo `chuong4.tex` với `\chapter`, `\label{ch:chuong4}`, khung giãn dòng như Chương 3.
2. Viết giới thiệu chương theo đúng nhịp quy ước.
3. Viết `4.1` đến `4.7` theo bảng cấu trúc ở trên.
4. Mỗi float có câu dẫn, caption, nhãn, `FloatBarrier`. Không để float mồ côi.
5. Bảng 20 cặp dùng `longtable`; kiểm tra tiêu đề lặp trang và không mất dòng cuối.
6. Không thêm mục ngoài danh sách; nếu thấy cần, cập nhật plan trước rồi mới sửa.

### Pha 3 — Đưa vào bản Test

1. Sửa `MauBaoCao_Latex_Test/main.tex`: thêm `\include{chuong4}` giữa `\include{chuong3}` và `\include{ketluan}`; đổi comment đếm chương từ `3 CHƯƠNG + KẾT LUẬN` sang `4 CHƯƠNG + KẾT LUẬN` nếu comment hiện đúng cụm đó.
2. Kiểm tra câu chuyển cuối Chương 3: nếu khẳng định chuyển thẳng sang Kết luận thì sửa trong đợt viết Chương 4, chỉ khi user cho phép đụng Chương 3.
3. Không copy `chuong4.tex` sang Main ở pha này.
4. Nếu thêm `\cite{}`, phải có khóa thật trong `tailieuthamkhao.bib`; giữ chuẩn IEEE.

### Pha 4 — Kiểm tra

Quét nội dung:

```powershell
Set-Location 'd:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test'
Select-String -Path chuong4.tex -Pattern '0,2584|0,1364|0,0474|0,2556|0,1311|0,0467|158\.688|6\.219|96\.003|Nemenyi chưa chạy|Serendipity chưa đo|Không dùng GPU|Bộ nhớ chưa đo|trong repo|thư mục|file|script|artifact|Quick Copy|Notepad' -Encoding UTF8
```

Kết quả phải rỗng, trừ câu giải thích trạng thái chứa đúng `định nghĩa đầy đủ ... chưa đo`.

Quét cấu trúc:

- Mỗi nhãn trong danh sách có đúng một `\label{}`.
- Mọi `\ref{}` trỏ tới nhãn tồn tại.
- Mọi `\cite{}` có khóa trong `tailieuthamkhao.bib`.
- Mỗi float có câu dẫn ngay trước và `FloatBarrier` ngay sau.
- Bảng 20 cặp có đúng 20 dòng dữ liệu; `LOO: ALS – KNN` giữ `p = 0,153`.
- Figure 3.2/4.2 không bị caption che số; cột Toàn cục sáng hơn đường số người dùng.

Biên dịch:

```powershell
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\latexmk.exe" -xelatex -interaction=nonstopmode main.tex
```

Log phải có `EXIT=0`, không `^!`, không `Float too large`, không `Overfull \vbox`, không `Underfull \vbox`, không `??` trong `chuong4.aux`. Đọc `main.toc`: Chương 4 bắt đầu sau Chương 3 và KẾT LUẬN nằm sau Chương 4. Chiều dài Chương 4 nằm trong `10–12` trang.

### Pha 5 — Sao chép sang Main

Chỉ khi Pha 4 đạt và user xác nhận:

```powershell
Copy-Item "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test\chuong4.tex" "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Main\chuong4.tex" -Force
```

Sau đó copy riêng dòng `\include{chuong4}` sang `main.tex` bản Main bằng tay. Không copy toàn bộ `main.tex` nếu bản Main có chỉnh khác. Không đụng Base.

### Pha 6 — Kiểm tra Main

1. Compile Main.
2. `git diff --check`.
3. `git status --short`: chỉ `chuong4.tex`, `main.tex` và artifact build đổi.
4. Không commit khi chưa được yêu cầu.

## Tiêu chí dừng

1. Plan này nằm ở `Plans/Chapter_4/Chapter_4_Implementation.md`.
2. Chưa viết thân Chương 4, chưa sửa `main.tex`, chưa copy sang Main.
3. Cấu trúc chương gồm giới thiệu + `4.1` đến `4.7`; mỗi mục có đúng nhiệm vụ như bảng cấu trúc.
4. Có tối thiểu mười lăm float như danh sách nhãn, gồm ba ảnh kết quả và bảng 20 cặp kiểm định dạng `longtable`.
5. Mọi số phải truy được về artifact; không còn số stale và không còn ghi chú slide lỗi thời.
6. SASRec + CE được thể hiện đầy đủ ở bảng chất lượng, cặp kiểm định, chi phí, nhưng không đưa vào Nemenyi.
7. Nemenyi ghi là đã chạy với `CD = 0,0663`; `serendipity@10` ghi đúng hai định nghĩa.
8. Chương 4 Test compile sạch; độ dài `10–12` trang; mọi float có câu dẫn và出场 đúng thứ tự trên PDF.
9. Chỉ sang Main sau Test pass và có xác nhận của user.

## Chưa làm trong plan này

- Chưa tạo `chuong4.tex`.
- Chưa thêm `\include{chuong4}` vào `main.tex`.
- Chưa sinh ảnh `fig:ndcg`, `fig:thienlech`.
- Chưa sửa Chương 1–3, Kết luận, Tóm tắt.
- Chưa commit.
