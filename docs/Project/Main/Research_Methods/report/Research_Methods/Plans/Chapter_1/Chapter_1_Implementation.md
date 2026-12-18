# Kế hoạch hoàn thành báo cáo: Chương 1 trước, bản chính sau

## Mục tiêu

Hoàn thành **Chương 1** trong `MauBaoCao_Latex_Test`. Kiểm tra đầy đủ. Chỉ sao chép sang `MauBaoCao_Latex_Main` sau khi bản Test đạt tiêu chí nghiệm thu.

Không viết Chương 1 vào bản Main ngay. Không đụng `MauBaoCao_Latex_Base`. Không sửa Chương 2/3, Kết luận, Tóm tắt trong đợt này.

## Đường dẫn làm việc

- Test: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test`
- Main: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Main`
- Base: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Base`
- Kế hoạch này: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Plans\Research\Others\Report_Completion.md`

## Nguyên tắc cố định

1. `Test -> verify -> Main`. Không đi tắt.
2. Dùng nguồn local: templates LaTeX, plans, docs, bài giảng, kết quả chạy có trong repo.
3. Không dùng web, ChatGPT share, kết luận ngoài repo làm nguồn chốt.
4. Giữ numbered citation IEEE. Giữ `\bibliographystyle{ieeetr}`.
5. Toàn báo cáo hướng tới `15-20` tài liệu, `>= 50%` bài gần 5 năm. Riêng Chương 1 chỉ thêm tài liệu được trích dẫn thật.
6. Không ghi các giá trị cũ/sai: `0,2584`, `0,1364`, `0,0474`, `158.688`, `6.219`, `96.003`, `0,0163`, `0,0188`, `0,0067`, `3+ seed`, `Nemenyi` như kết quả đã chạy, `9 bài CORE A*/A`, `14 bài`, `Không dùng GPU`, `chưa đo memory`.
7. Giọng văn: giải thích bằng câu thường trước, thuật ngữ đứng sau. Không dùng viết tắt khi chưa định nghĩa.
8. Mỗi ý lý thuyết phải đi kèm một ví dụ của đề tài, tốt nhất có số hoặc hành động đã làm. Không chép định nghĩa sách giáo khoa.
9. Phân biệt nghiên cứu khoa học với dự án kỹ thuật: phải có câu hỏi, đóng góp và cách kiểm chứng. Không chỉ kể công cụ hay mô hình đã chạy.

## Trạng thái xuất phát

- File kế hoạch này hiện là bản duy nhất cần giữ. Không tạo thêm bản `final`, `backup`, `old`.
- `MauBaoCao_Latex_Base`, `MauBaoCao_Latex_Main`, `MauBaoCao_Latex_Test` đang có `chuong1.tex` và `main.tex` cùng hash:
  - `chuong1.tex`: `45E7DC4BACB4B0CD30D7FF944A374D203A38660D192F08268FD67283A860867F`
  - `main.tex`: `288ECA177DD29C48D6D2F9F82F8EB42FE75FA3B804B2C3E94478CEE3D23D1052`
- Chưa viết nội dung Chương 1 vào bản Test. Chưa đụng bản Main và Base.
- Base chưa tracked. Coi là bản dự phòng/template. Không đụng.
- Main là bản chính. Test là nơi viết thử.

## Ánh xạ nguồn

| Nguồn | Dùng cho Chương 1 |
|---|---|
| `MauBaoCao_Latex_Test/chuong1.tex` | Cấu trúc, label, bảng, hướng dẫn mẫu. Giữ label cũ. |
| `MauBaoCao_Latex_Test/main.tex` | XeLaTeX, `extreport 14pt`, Times New Roman, IEEE style, yêu cầu tài liệu. |
| `docs/Project/Main/Rules/Research Methods/raw_01_Tổng quan PPNCKH.txt` | DIKW, 3 cách tư duy, 7 bước, phân biệt NCKH/dự án, W5H2, 5 phần phát biểu vấn đề, CRAAP, FINER, 3 mô hình tổ chức. |
| `docs/Project/Main/Rules/Research Methods/raw_02_Tong Quan Tai Lieu.txt` | CORE/SJR, Think-Check-Submit/COPE, Boolean 3 trục, PRISMA, đọc 3 lượt, ma trận 5 cột, gap 3 phần, Zotero/IEEE. |
| `docs/Project/Main/Rules/Research Methods/raw_03_Phuong Phap Luan Thiet Ke NC.txt` | GO/SO/RQ/FINER, DSRM 6 bước + 3 vòng, artifact, biến/H0/H1, 4 loại validity, pipeline 5 tầng, benchmark công bằng. |
| `docs/Project/Main/Rules/Research Methods/raw_04_Du_Lieu_Thuc_Nghiem_va_Danh_Gia.txt` | Rò rỉ tiền xử lý/thời gian/trùng hoặc nhóm; fit train - transform test; IID K-Fold, walk-forward theo thời gian, GroupKFold; MRR/NDCG@k, Wilcoxon/Friedman, ablation. |
| `docs/Project/Plans/Research/01_De_tai_va_Ke_hoach.md` | W5H2, FINER, RQ, dữ liệu, mục tiêu. |
| `docs/Project/Plans/Research/03_Tai_lieu_tham_khao.md` | Quy tắc xếp hạng/trích dẫn bài. Không dùng rank cũ. |
| `docs/Project/Plans/Research/08_Tao_tac_SLI_va_giao_thuc_audit.md` | SLI, ngưỡng, audit 3 bước, artifact. |
| `docs/Project/Plans/Research/00_QUICKSTART.md`, `Others/TEMP.md`, `Metrics.md` | Quyết định khóa, số liệu chuẩn, tránh lặp lỗi cũ. |
| `docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_15slides_Self-Adjustion.pptx` | Chuẩn giọng văn trình bày: câu ngắn, hỏi - giải thích - chốt, ví dụ có số. Không chép nguyên slide vào báo cáo. |

## Đọc lại hướng dẫn trong `chuong1.tex`

Khối `\begin{huongdan}` không phải lời nhắc viết lý thuyết suông. Mỗi khối là một yêu cầu phải trả lời. Nếu một mục chỉ có định nghĩa mà thiếu ví dụ đề tài hoặc lý do chọn, chưa đạt.

| Vị trí trong `chuong1.tex` | Hướng dẫn thực chất yêu cầu gì | Phải ghi rõ trong Chương 1 |
|---|---|---|
| `11-13` - Giới thiệu chương | Nêu 3 mục, mối liên hệ, 3 kết quả sau chương; không chép định nghĩa sách giáo khoa | Mục `sec:tri_thuc`, `sec:quy_trinh_mo_hinh`, `sec:dao_duc`; chuỗi "dữ liệu → tư duy → quy trình → viết đúng"; 3 kết quả đạt được |
| `23-25` - DIKW | Định nghĩa 4 cấp, mô tả chuyển đổi giữa các cấp, ví dụ đề tài, nêu đề tài đóng góp cấp nào | 4 tên "Có gì / thấy gì / hiểu gì / quyết định gì"; 3 mũi tên chuyển đổi; ví dụ MovieLens có số; nêu đóng góp ở cấp Wisdom/Theory |
| `32-34` - 3 cách tư duy | Định nghĩa ngắn từng cách, ví dụ từ đề tài, chỉ rõ cách chủ đạo kèm lý do | 1 câu định nghĩa trước bảng; 3 ví dụ trong `tab:tu_duy`; chọn quy nạp và giải thích bằng nhiều lần chạy thật |
| `64-66` - 7 bước | Liệt kê ≥7 bước, giải thích liên hệ/phụ thuộc, bước dễ sai + cách phòng, ánh xạ từng bước vào kế hoạch đề tài | 7 câu hỏi + trả lời; chuỗi phụ thuộc; bước 4-5 dễ sai; đối chiếu G1-G5; kiểm soát bằng `SLI → số người → đọc chỉ số` |
| `98-100` - 3 mô hình | Đặc điểm, ưu/nhược từng mô hình, lý giải cụ thể vì sao chọn (không nói chung "phù hợp") | Đủ 4 dòng đặc điểm/ưu/nhược/phù hợp trong `tab:mo_hinh_nc`; dòng "Đề tài này dùng?" ghi Có/Không; 4 lý do cụ thể cho vòng lặp |
| `134-136` - Liêm chính | Định nghĩa + 3 hình thức đạo văn, kỹ thuật paraphrase kèm câu gốc và câu viết lại, IEEE, cam kết, Think-Check-Submit/COPE | 3 hình thức; 1 cặp câu gốc → câu diễn giải; trích IEEE ngay đoạn; 1 câu cam kết; 1 câu nhớ kiểm tra nguồn trước khi gửi |
| `143-145` - Dữ liệu | Xin phép/ký thỏa thuận/ẩn danh, quyền riêng tư, công bố trung thực, cam kết cụ thể | MovieLens ẩn danh, có license, trích DOI; không đăng `userID` thô; ghi đúng số đã chạy; 1 câu cam kết riêng cho đề tài |
| `152-154` - Tổng kết | Điểm lại 3 nội dung, 1 câu chuyển sang Chương 2 | 3 câu tóm tắt đúng 3 mục; câu chuyển dùng ví dụ của đề tài, không nói chung "doanh nghiệp" |

Bảng này là bảng đối chiếu, không phải nội dung Chương 1. Thêm vào Pha 4: đối chiếu từng dòng trước khi compile. Mỗi dòng phải có câu trả lời trong `chuong1.tex`.

## Cách diễn đạt trong báo cáo

Chuẩn giọng văn lấy từ slide đã thuyết trình, nhưng viết thành đoạn văn hoàn chỉnh. Mỗi mục đi theo chuỗi: **có gì → thấy gì → hiểu gì → làm gì**. Câu thường đứng trước, thuật ngữ đứng sau.

- Dùng `hệ thống gợi ý phim`, không dùng `recsys` khi chưa giải thích.
- Dùng `cách chia tập`, không dùng `split`, `splitting protocol`.
- Giải thích `DIKW` ở lần đầu: bốn cấp từ dữ liệu đến quyết định. Sau đó mới dùng chữ `DIKW`.
- Giải thích `SLI` ở lần đầu bằng câu thường: chỉ số báo trước rủi ro rò rỉ do cách chia tập. Không chỉ ghi tên viết tắt.
- Giải thích `LOO` ở lần đầu: cách để trừ một người dùng khi kiểm tra. Giải thích `W5H2` bằng bảy câu: làm gì, ai làm, ở đâu, khi nào, vì sao, bằng cách nào, chênh bao nhiêu; không viết nhầm thành sáu. Giải thích `FINER`, `RQ`, `DSRM` theo cách tương tự, hoặc bỏ viết tắt nếu không cần.
- Slide ghi `98,91%`; trong văn bản có thể viết `98,91%` để dễ đọc, nhưng bảng và chỗ cần chính xác ghi `98,9158%`.
- Mỗi ví dụ có số phải kèm 1 câu giải thích số đó nói về cái gì. Không để số đứng riêng.
- Kết đoạn bằng 1 câu ngắn, bám hành động đã làm: đo gì, so gì, quyết định gì.

Mẫu đoạn bám slide 3, dùng làm tham khảo giọng văn:

> Bắt đầu từ dữ liệu, đề tài có `25.000.095` lượt chấm của `162.541` người dùng cho `59.047` phim. Đếm lại thì thấy `1.799.454` nhóm người chấm cùng một giây và `8,76%` dòng test là phim chưa từng có trong train. Đứng ở mức thông tin, đó là dấu hiệu của rò rỉ theo thời gian. Đứng ở mức tri thức, cùng một mô hình ALS nhưng đổi cách chia tập, NDCG@10 rớt từ `0,2581` xuống `0,0469`. Vì vậy, trước khi tin điểm, đề tài đo `SLI` và số người có ít nhất một phim phù hợp.

Không làm:

- Không viết câu kiểu "theo lý thuyết, ... là ..." rồi dừng lại. Phải nối ngay vào ví dụ MovieLens.
- Không xếp nhiều thuật ngữ trong một câu. Quá 3 thuật ngữ thì tách câu.
- Không dùng từ mơ hồ như `hiệu quả tốt hơn`, `kết quả khả quan` khi chưa nêu tên cách chia, số người và `seed`.
- Không chép nguyên câu slide dài vào báo cáo. Slide là nhịp diễn đạt, báo cáo là đoạn văn có chủ ngữ - vị ngữ rõ ràng.

## Những gì Chương 1 phải có

### 1. Mở đầu chương

Mở bằng câu hỏi bám đề tài: "Vì sao cùng một mô hình mà điểm đổi khi chỉ đổi cách chia tập?" Nêu ngay đây là nghiên cứu, không phải dự án kỹ thuật: có câu hỏi, có đóng góp về cách kiểm tra trước khi tin điểm, có cách đối chiếu bằng số. Sau đó nêu 3 mục và mối liên hệ:

- Mục `sec:tri_thuc`: đi từ dữ liệu đến quyết định, lấy ví dụ bằng số của MovieLens.
- Mục `sec:quy_trinh_mo_hinh`: dùng quy trình 7 bước và chọn cách tổ chức nghiên cứu có vòng lặp.
- Mục `sec:dao_duc`: viết đúng, trích đúng, dùng dữ liệu đúng.

Chuỗi liên kết viết bằng câu thường: dữ liệu đặt câu hỏi → tư duy quyết định cách đo → quy trình quyết định cách chạy → đạo đức quyết định cách báo cáo.

Ba kết quả sau chương, viết rõ không viết tắt:

1. Hiểu được bốn cấp từ dữ liệu đến quyết định và ba cách tư duy, có ví dụ từ đề tài.
2. Mô tả và so sánh được ba cách tổ chức nghiên cứu, nêu được vì sao đề tài chọn vòng lặp.
3. Nêu được các nguyên tắc viết đúng và dùng dữ liệu đúng, kèm cam kết cụ thể cho đề tài.

Không chép định nghĩa sách giáo khoa vào đoạn mở đầu.

### 2. Từ dữ liệu đến quyết định (DIKW)

Giữ label `sec:tri_thuc`, `subsec:dikw`. Dùng 4 tên dưới đây làm tiêu đề phụ bám slide. Mỗi tên là một câu giải thích, không phải thuật ngữ đứng riêng:

- Data - "Có gì trong tay": `25.000.095` lượt chấm, `162.541` người dùng, `59.047` phim. Mỗi dòng có `userID`, `movieId`, `rating`, `timestamp`. Đây là dữ liệu thô cần dọn, có vấn đề riêng tư dù đã ẩn danh.
- Information - "Nhìn sâu hơn thấy gì": dữ liệu thêm ngữ cảnh thời gian và đếm lại thành `0` dòng trùng; `1.799.454` nhóm người chấm cùng `1` giây; `8,76%` dòng test là phim chưa có trong train; `323.737` key `(movieId, year)` nếu đoạn này nói đến đếm trên MapReduce.
- Knowledge - "Hiểu ra quy luật": cùng ALS, chỉ đổi cách chia tập, NDCG@10 rớt `0,2581 → 0,0469`, chênh khoảng `5,5` lần. Đây là quy luật về cách đo, không phải quy luật về sở thích phim.
- Wisdom - "Quyết định trước khi đọc điểm": đo `SLI` trước; so số người có ít nhất `1` phim phù hợp ở tập test giữa hai cách chia; nếu bên lớn gấp `20%` bên nhỏ, chỉ nói "điểm cao hơn", không nói "tốt hơn"; báo kèm tên cách chia, số người và `seed`. Phân biệt rò rỉ toàn cục và rò rỉ theo từng người; rò rỉ theo thời gian khác rò rỉ do trùng người hoặc trùng nhóm. Quyết định được đưa ra dù điểm còn thiếu thông tin.

Viết riêng một đoạn ngắn cho quá trình chuyển đổi, đúng yêu cầu hướng dẫn:

- Dữ liệu → thông tin: gom các dòng chấm rồi đếm theo thời gian, key `(movieId, year)`, tỉ lệ phim mới ở test.
- Thông tin → tri thức: so cùng ALS trên 3 cách chia, thấy điểm đổi theo cách chia.
- Tri thức → quyết định: đặt `SLI` và số người vào trước khi đọc NDCG@10, rồi mới kết luận mô hình nào đáng tin.

Kết thúc mục bằng 1 câu: đề tài đóng góp ở cấp quyết định (Wisdom/Theory), vì không chỉ báo điểm mà đưa ra cách kiểm tra trước khi tin điểm.

### 3. Ba cách tư duy

Giữ label `subsec:tu_duy`, bảng `tab:tu_duy`. Dùng tên "Cách 1 / 2 / 3" như slide.

Trước bảng, định nghĩa ngắn từng cách bằng 1 câu: cách 1 đi từ quy luật có sẵn xuống trường hợp cụ thể; cách 2 đi từ nhiều trường hợp lên quy luật; cách 3 thấy dữ liệu lạ rồi đoán nguyên nhân hợp lý nhất và đi kiểm tra.

| Cách | Các bước viết | Ví dụ bám slide |
|---|---|---|
| Cách 1 - có quy luật sẵn (Diễn dịch) | Tiền đề → giả thuyết → đối chiếu | Theo lý thuyết tách tập, `train/test` độc lập. Suy ra chia ngẫu nhiên có thể lộ thời gian. Đếm thì random rò rỉ `98,9158%`, LOO theo từng người `0%`. |
| Cách 2 - có nhiều quan sát (Quy nạp) | Nhìn nhiều trường hợp → rút quy luật → kết luận từ dữ liệu thật | `3` cách chia · `5` mô hình · điểm đổi theo cách chia, không chỉ theo mô hình. Quy luật: hỏi cách đo trước, tin số sau. |
| Cách 3 - thấy lạ → đoán → kiểm tra (Suy đoán) | Thấy điểm bất thường → đoán nguyên nhân → đếm lại | ALS tụt `0,2581 → 0,0469`. Đoán: random làm rò rỉ tương lai. Đếm: `98,9158%` mẫu kiểm tra cũ hơn lượt mới nhất. |

Sau bảng, viết rõ cách chủ đạo và lý do: chọn quy nạp làm cách chính vì kết luận rút từ nhiều lần chạy thật trên `3` cách chia, `5` mô hình, `25M` dữ liệu; không phải từ một tiền đề duy nhất. Vẫn dùng diễn dịch để đặt tiền đề và suy đoán để giải thích cú rớt điểm, rồi quay lại đếm để kiểm chứng.

Ghi hạn chế bằng câu thường: diễn dịch phụ thuộc tiền đề, tiền đề sai thì kết luận sai; quy nạp cần đủ trường hợp, ít mẫu thì dễ vội vàng hoặc khái quát quá đà; suy đoán chỉ là giả thuyết cho đến khi đếm lại. Phần này chỉ để giải thích cách chọn, không kéo sang Chương 2.

### 4. Quy trình làm việc 7 bước

Giữ label `sec:quy_trinh_mo_hinh`, `subsec:quy_trinh`, `fig:quy_trinh_nc`. Hướng dẫn yêu cầu ≥7 bước, liên hệ giữa các bước, bước dễ sai + cách phòng, và ánh xạ vào kế hoạch đề tài. Viết mỗi bước như một câu hỏi, trả lời bằng ví dụ đề tài, rồi thêm cột kế hoạch như bảng dưới đây. Khi chuyển sang LaTeX, giữ sơ đồ `fig:quy_trinh_nc` ngay sau câu dẫn mở đầu; câu dẫn trước đó chỉ nhắc `Hình~\ref{fig:quy_trinh_nc}`. Sau sơ đồ mới viết câu dẫn bảng rồi đặt bảng ánh xạ ngay trước mục so sánh mô hình; không viết `Bảng~\ref{...}` ở đoạn trước khi bảng chưa xuất hiện.

| Bước | Câu hỏi và câu trả lời cho đề tài | Khớp kế hoạch |
|---|---|---|
| 1 | Bài toán là gì? Rò rỉ và thiên lệch khi chia tập làm kết luận gợi ý sai. | `01_De_tai_va_Ke_hoach.md` |
| 2 | Đã có tài liệu nào nói về điều này? Giữ `10` bài, nêu ngắn nhóm CORE A/B và Q1; không ghi `9 bài CORE A*/A` hay `14 bài`. | `03_Tai_lieu_tham_khao.md` |
| 3 | Mình đoán gì, hỏi gì? Cách chia làm đổi điểm; ghi tiêu chí rõ ràng/khả thi (FINER) và câu hỏi nghiên cứu (RQ) sau khi giải thích chữ. | FINER/RQ trong slide 13 |
| 4 | Kiểm tra bằng cách nào? Chọn `3` cách chia, `5` mô hình, đo `SLI`, chuẩn bị Wilcoxon/Friedman; không ghi Nemenyi như kết quả đã chạy. | G1 (`11/2026`), G2 (`01/2027`) |
| 5 | Dữ liệu ở đâu? MovieLens `25M`, lấy bản công khai, fit tiền xử lý chỉ trên train rồi mới transform test. Chạy Spark trên máy cá nhân, `local[4]`; ghi lưu `seed 42`. | G1, dữ liệu đã tải về |
| 6 | Đọc kết quả ra sao? So điểm theo từng cách chia; dùng số liệu thật (`0,2581/0,1332/0,0469` cho ALS), không dùng số stale. | Slide 17-19 |
| 7 | Báo cáo và phản hồi ghi gì? Ghi tên cách chia, số người, `seed`, giới hạn `1` seed; phản biện nội bộ rồi sửa. | G3-G5 (`02-06/2027`) |

Thêm một đoạn ngắn giải thích mối liên hệ: bước 1 đặt câu hỏi nên bước 2 mới biết cần tài liệu nào; bước 2 dẫn đến giả thuyết ở bước 3; bước 3 quyết định thiết kế ở bước 4; bước 4 mới kéo theo dữ liệu ở bước 5; sai ở bước 4-5 làm bước 6 đọc sai và bước 7 báo cáo sai.

Đánh dấu bước dễ sai nhất: bước `4-5` - thiết kế và chia dữ liệu. Cách phòng viết thành chuỗi ngắn: `SLI → số người → đọc chỉ số`, kèm log tên cách chia và `seed`. Khi giải thích thiết kế, nêu ngắn ba nguồn rò rỉ: tiền xử lý, thời gian, trùng người hoặc trùng nhóm; ba cách chia ứng với ba kiểm soát: IID K-Fold, walk-forward theo thời gian, GroupKFold theo người. Không né bằng cách đổi tiền xử lý sau khi đã đọc điểm test.

Giữ label `fig:quy_trinh_nc` nếu dùng sơ đồ. Nếu tạo bảng ánh xạ, giữ label `tab:quy_trinh_anh_xa`. Nếu bảng trôi sang mục sau dù đã đặt đúng chỗ, chèn `\FloatBarrier` ngay sau bảng. Không đổi label.

### 5. Chọn cách tổ chức nghiên cứu

Giữ label `subsec:so_sanh_mo_hinh`, bảng `tab:mo_hinh_nc`. Hướng dẫn yêu cầu đủ đặc điểm, ưu điểm, nhược điểm, lý do chọn cụ thể. Giữ 5 dòng của bảng mẫu, điền bằng câu dễ hiểu:

| Tiêu chí | Mô hình tuần tự (Sequential) | Mô hình vòng lặp (Iterative) | Mô hình tiến hóa (Evolutionary) |
|---|---|---|---|
| Đặc điểm chính | Làm xong bước này mới sang bước khác, đi thẳng một chiều. | Chạy thử, thấy lỗi, sửa, rồi đo lại nhiều vòng. | Mở nhiều nhánh/phiên bản, thích nghi liên tục. |
| Ưu điểm | Dễ quản lý, mốc rõ ràng. | Phát hiện lỗi sớm, sửa được ngay. | Hợp bài toán lớn, nhiều hướng cùng lúc. |
| Nhược điểm | Qua bước rồi khó quay lại sửa. | Dễ trễ mốc nếu không khóa phạm vi. | Cần nhiều kinh nghiệm và thời gian. |
| Phù hợp khi | Việc đã rõ, ít thay đổi. | Kết quả chạy thử bắt buộc phải dùng để sửa thiết kế. | Nghiên cứu dài hạn, nhiều nhánh. |
| Đề tài này dùng? | Không. Lỗi chia tập chỉ lộ sau khi chạy thử, đi thẳng sẽ bỏ qua. | Có. Chạy 3 cách chia, phát hiện rò rỉ, đổi quy trình rồi đo lại. | Không. Phạm vi đã khóa; không mở nhánh dài, không làm `3 seed`. |

Sau bảng, viết 4 lý do cụ thể cho lựa chọn vòng lặp. Mở đầu bằng một câu thường: đề tài làm theo thiết kế - dựng sản phẩm - kiểm tra - sửa, rồi quay lại kiểm tra (gần với DSRM: xác định vấn đề, đề xuất giải pháp, thiết kế artifact, trình diễn, đánh giá, truyền thông). Gọi tên DSRM sau câu thường đó. Không viết đủ 6 bước DSRM thành bảng riêng; Chương 1 chỉ cần nêu vòng lặp. Khi nói về đánh giá, nêu 3 vòng: liên quan, thiết kế, chặt chẽ, nhưng không kể chi tiết từng vòng.

- Có sản phẩm kiểm tra: pipeline gợi ý, chỉ số `SLI`, quy trình kiểm toán `3` bước. Gọi đây là artifact dạng mô hình, phương pháp và hiện thực hóa (pipeline chạy được).
- Có vòng lặp thật: phát hiện rò rỉ tương lai rồi sửa cách chia, chạy lại để đối chiếu `0,2581` với `0,0469`.
- Có phần đo riêng: thời gian và bộ nhớ khi chạy mô hình, không trộn vào kết quả xếp hạng.
- Không mở rộng sang nhiều nhánh dài, không làm ma trận `3 seed`.

Không viết chung chung kiểu "phù hợp với đề tài" mà không kèm ví dụ số hoặc hành động đã làm.

### 6. Viết đúng và dùng dữ liệu đúng

Giữ label `sec:dao_duc`, `subsec:dao_van`, `subsec:dao_duc_du_lieu`.

#### Liêm chính học thuật và đạo văn

- Định nghĩa ngắn: đạo văn là dùng lời, ý hoặc số của người khác mà không nói rằng đó là của người khác.
- Ghi đủ 3 hình thức theo hướng dẫn: chép nguyên đoạn không đặt trong ngoặc kép/không trích; đổi vài chữ nhưng giữ nguyên ý rồi trình bày như của mình; tự mượn lại bài đã nộp ở nơi khác mà không trích.
- Kỹ thuật paraphrase: đọc nguồn, gập lại, viết lại bằng lời mình, giữ ý và số, trích ngay đoạn đó. Không thay đồng nghĩa từng chữ.
- Cặp câu mẫu bắt buộc: câu gốc "Cùng mô hình ALS, NDCG@10 giảm từ 0,2581 xuống 0,0469 khi đổi cách chia." → câu viết lại "Chỉ thay cách chia tập, ALS rớt từ 0,2581 xuống 0,0469 ở NDCG@10; vì vậy điểm không thể đọc riêng mà không nêu tên cách chia." Kèm trích IEEE theo đúng bài nguồn đã dùng trong báo cáo.
- Nêu cách trích IEEE: số thứ tự trong ngoặc vuông, danh mục ở cuối, trích ngay câu có số hoặc ý mượn. Giữ `\bibliographystyle{ieeetr}`.
- Thêm 1 câu thường: trước khi gửi báo cáo, nhớ ba việc - nghĩ lại có cần trích không, kiểm tra nguồn đã đọc chưa, rồi mới nộp (Think-Check-Submit). Đây là thói quen liêm chính, không phải tên mô hình hay thủ tục nộp bài.
- Công bố trung thực: ghi đúng số đã chạy, ghi rõ giới hạn `1` seed, `local[4]`, Nemenyi chưa chạy; không dùng số stale, không viết kết quả chưa có.
- Kết bằng 1 câu cam kết: báo cáo này tự viết, mọi ý và số mượn đều có trích IEEE, không dùng công cụ tạo đoạn rồi trình bày như của mình.

#### Đạo đức dữ liệu

- Hướng dẫn mẫu nói về dữ liệu doanh nghiệp có NDA. Đề tài dùng MovieLens nên viết rõ khác biệt: không có dữ liệu nội bộ, không ký thỏa thuận bảo mật với doanh nghiệp; dữ liệu công khai cho nghiên cứu, đã ẩn danh, có license. Trích Harper & Konstan, DOI `10.1145/2827872`. Không viết "xin phép doanh nghiệp" hay "ký NDA" cho đề tài này.
- Vẫn nêu nguyên tắc chung: xin phép/chấp nhận license trước khi dùng, chỉ lấy trường cần thiết, không đăng `userID` thô hay thông tin nhận dạng.
- Quyền riêng tư: người dùng trong dữ liệu đã ẩn danh; báo cáo chỉ dùng mã và số tổng hợp, không suy đoán danh tính.
- Giữ bốn loại rủi ro khi đọc kết quả, nhưng dùng tên thường: sai do dữ liệu/chia tập, sai do đo không đúng điều muốn hỏi, sai do chỉ đúng trên tập này, sai do ngẫu nhiên. Thuật ngữ internal/external/construct/statistical validity chỉ đứng sau ngoặc nếu thật sự cần. Không viết thành bảng riêng, không gọi đây là kết quả thực nghiệm.
- Kết bằng 1 câu cam kết riêng: khi trình bày kết quả, luôn nêu tên cách chia, số người và `seed` trước khi nói mô hình tốt hơn.

### 7. Tóm tắt chương

Giữ label `sec:tong_ket_c1`. Hướng dẫn yêu cầu đúng 3 nội dung + 1 câu chuyển sang Chương 2.

- Câu 1: chương này đi từ dữ liệu đến quyết định, lấy ví dụ bằng số của MovieLens và nêu đóng góp ở cấp quyết định.
- Câu 2: ba cách tư duy giải thích vì sao phải hỏi cách đo trước khi tin điểm; quy nạp là cách chính.
- Câu 3: quy trình vòng lặp và cách viết đúng được dùng làm nền cho các chương sau.
- Câu chuyển, viết theo ví dụ của đề tài: "Khung vừa hệ thống hóa sẽ được dùng để phân tích bài toán rò rỉ khi chia tập, bắt đầu bằng bảy câu hỏi: làm gì, ai làm, ở đâu, khi nào, vì sao, bằng cách nào, chênh bao nhiêu." Không dùng câu mẫu chung chung về "doanh nghiệp" của template; không viết "sáu câu hỏi".
- Không dùng label của Chương 2 trong Chương 1.

## Label phải giữ nguyên

Trong `chuong1.tex`:

- `sec:tri_thuc`, `subsec:dikw`, `subsec:tu_duy`
- `sec:quy_trinh_mo_hinh`, `subsec:quy_trinh`, `subsec:so_sanh_mo_hinh`
- `sec:dao_duc`, `subsec:dao_van`, `subsec:dao_duc_du_lieu`
- `sec:tong_ket_c1`
- `tab:tu_duy`, `tab:mo_hinh_nc`, `fig:quy_trinh_nc`

Không định nghĩa lại các label thuộc chương sau:

- `subsec:problem_statement`, `subsec:muc_tieu`, `subsec:rq`
- `subsec:thiet_ke`, `subsec:kq_ky_thuat`, `subsec:dong_gop_mo_rong`

Các label này đã được `tomtat.tex` và các chương sau tham chiếu.

## Quy trình thực hiện

### Pha 0 - Khóa baseline

1. Không mở/sửa bản Main và Base.
2. Ghi lại hash hiện tại của `chuong1.tex`, `main.tex` ở 3 bản nếu cần đối chiếu.
3. Mở việc trên Test.

### Pha 1 - Sửa bibliography trước

File: `MauBaoCao_Latex_Test/tailieuthamkhao.bib`.

1. Thêm entry thật cho tài liệu được trích dẫn trong Chương 1. Tối thiểu: MovieLens Harper & Konstan; tài liệu lý thuyết/quy trình nếu Chương 1 có cite.
2. Kiểm tra DOI/thông tin từ PDF hoặc bản ghi local có sẵn trong repo.
3. Giữ format IEEE, key ổn định.
4. Chưa xóa sample entry khi còn `\cite{vidu_...}`. Sau khi sửa xong Chương 1, xóa entry mẫu không dùng.

### Pha 2 - Viết Chương 1 trên Test

File: `MauBaoCao_Latex_Test/chuong1.tex`.

Viết theo thứ tự:

1. Mở đầu chương.
2. `subsec:dikw`.
3. `subsec:tu_duy` + `tab:tu_duy`.
4. `subsec:quy_trinh` + sơ đồ nếu cần.
5. `subsec:so_sanh_mo_hinh` + `tab:mo_hinh_nc`.
6. `subsec:dao_van`, `subsec:dao_duc_du_lieu`.
7. `sec:tong_ket_c1`.

Giữ label. Giữ cấu trúc section. Thay toàn bộ `Nội dung của phần này.` bằng nội dung thật. Viết xong một mục thì đọc lại: nếu câu cần giải thích thêm thuật ngữ, thêm định nghĩa ngắn ngay tại chỗ; nếu đoạn chỉ có khái niệm, thêm 1 ví dụ có số từ slide.

### Pha 3 - Dọn template

Trước khi compile cuối cùng trên Test:

1. Xóa mọi khối `\begin{huongdan} ... \end{huongdan}`.
2. Xóa mọi `[Học viên điền ví dụ từ đề tài]`, `[Có / Không]`.
3. Xóa mọi placeholder dạng mô tả hướng dẫn dư.
4. Kiểm tra không còn câu mẫu của template.

### Pha 4 - Kiểm tra Test

Chạy từ thư mục Test.

Kiểm tra văn bản:

- Không còn: `Nội dung của phần này`, `[Học viên`, `[Có / Không]`, `\begin{huongdan}`.
- Không còn giá trị bị cấm ở mục "Nguyên tắc cố định".
- Mọi `\cite{}` có entry trong `tailieuthamkhao.bib`.
- Mọi `\ref{}` trỏ đúng label tồn tại.
- Không định nghĩa trùng label.
- Đối chiếu bảng "Đọc lại hướng dẫn trong `chuong1.tex`": mỗi dòng có câu trả lời trong bản Test; không dòng nào chỉ có định nghĩa.
- Mỗi thuật ngữ viết tắt (`DIKW`, `SLI`, `W5H2`, `FINER`, `RQ`, `LOO`, `DSRM`) có định nghĩa ở lần đầu hoặc đã được bỏ.
- Mỗi phần chính có ít nhất 1 ví dụ có số; không đoạn nào chỉ có lý thuyết.
- Đọc to 1 lượt: câu nào nghe như slide nhưng thiếu giải thích thì thêm 1 câu; câu nào xếp quá 3 thuật ngữ thì tách.
- Đối chiếu mục "Cách diễn đạt trong báo cáo": câu thường đứng trước, thuật ngữ đứng sau; không còn `recsys`, `split`, `SOTA` khi chưa giải thích.

Kiểm tra compile XeLaTeX:

```powershell
cd "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test"
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\latexmk.exe" -xelatex -interaction=nonstopmode main.tex
```

Nếu không dùng `latexmk`:

```powershell
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\xelatex.exe" -interaction=nonstopmode main.tex
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\bibtex.exe" main
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\xelatex.exe" -interaction=nonstopmode main.tex
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\xelatex.exe" -interaction=nonstopmode main.tex
```

Nếu MiKTeX hỏi cài package: chỉ cài package cần thiết cho compile. Ghi lại lỗi nếu bị chặn. Không đổi cấu trúc tài liệu để né lỗi.

Kiểm tra PDF:

- `main.pdf` tạo thành công.
- Chương 1 dài khoảng `5-7` trang. Template ghi `5--10 trang`; comment `main.tex` ghi `4-6 trang`. Chọn mục tiêu `5-7`.
- Không có dòng `??` ở reference, citation, figure, table.
- Bảng `tab:tu_duy`, `tab:mo_hinh_nc` không tràn trang.

### Pha 5 - Sao chép sang Main

Chỉ thực hiện khi Pha 4 đạt hết.

```powershell
Copy-Item "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test\chuong1.tex" "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Main\chuong1.tex" -Force
Copy-Item "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test\tailieuthamkhao.bib" "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Main\tailieuthamkhao.bib" -Force
```

Không copy `main.tex`. Không copy Chương 2/3, Kết luận, Tóm tắt.

### Pha 6 - Kiểm tra Main

```powershell
cd "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Main"
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\latexmk.exe" -xelatex -interaction=nonstopmode main.tex
git diff --check
git status --short
```

Kết quả chấp nhận:

- Main compile thành công.
- Không placeholder, không banned value, không undefined cite/ref.
- Chỉ các file sau đổi trong đợt này: `chuong1.tex`, `tailieuthamkhao.bib`, `main.pdf` nếu PDF được regenerate.
- `Base` không đổi.
- Không commit file tạm, backup, reference ngoài phạm vi.

## Tiêu chí dừng

Dừng đợt này khi:

1. `Report_Completion.md` có đúng kế hoạch này, không mục bị mất, không mục bị lặp.
2. Chương 1 tồn tại trong Test, sạch placeholder, đúng label, đúng số liệu chuẩn.
3. Mỗi khối hướng dẫn trong `chuong1.tex` có câu trả lời cụ thể bằng ví dụ đề tài, không chỉ định nghĩa.
4. Giọng văn bám slide: câu ngắn, có số, có giải thích, không thuật ngữ chưa định nghĩa.
5. Test compile thành công bằng XeLaTeX.
6. Main chỉ được cập nhật sau Test pass.
7. Main compile thành công, `git diff --check` sạch.

Chưa làm trong đợt này: viết Chương 2/3, hoàn thiện 15-20 tài liệu cho toàn báo cáo, chỉnh slide, chỉnh code thí nghiệm.
