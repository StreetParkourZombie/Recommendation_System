# Kế hoạch hoàn thành Chương 2: bản Test trước, bản chính sau

## Mục tiêu

Hoàn thành **Chương 2** trong `MauBaoCao_Latex_Test`. Kiểm tra đầy đủ. Chỉ sao chép sang `MauBaoCao_Latex_Main` sau khi bản Test đạt tiêu chí nghiệm thu.

Không viết Chương 2 vào bản Main ngay. Không đụng `MauBaoCao_Latex_Base`. Không sửa Chương 1, Chương 3, Kết luận, Tóm tắt trong đợt này. Không dùng web. Không tự tạo dữ liệu doanh nghiệp, ảnh chụp màn hình hoặc con số mới.

File kế hoạch này thay thế bản cũ. Bản cũ đang là bản sao của kế hoạch Chương 1, không dùng được cho Chương 2.

## Đường dẫn làm việc

- Test: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test`
- Main: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Main`
- Base: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Base`
- Kế hoạch này: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\Plans\Chapter_2\Chapter_2_Implementation.md`
- Quy tắc trình bày: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Rules\Research Methods\report_writing_conventions.md`

## Nguyên tắc cố định

1. `Test -> verify -> Main`. Không đi tắt.
2. Dùng nguồn local: template LaTeX, plans, docs, bài giảng, log và kết quả chạy có trong repo.
3. Không dùng web, ChatGPT share, trí nhớ hoặc kết luận ngoài repo làm nguồn chốt.
4. Giữ numbered citation IEEE. Giữ `\bibliographystyle{ieeetr}`. Mọi `\cite{}` phải có khóa trong `tailieuthamkhao.bib`.
5. Giữ cấu trúc 10 bài nghiên cứu + 1 tài liệu mô tả bộ dữ liệu MovieLens. Không viết `9 bài CORE A*/A`, không viết `14 bài`.
6. Bài RecSys '20 ghi đúng `CORE2020 B; CORE2023 xếp A`. Không gộp thành `CORE A` trần khi nói về năm 2020.
7. Không ghi các giá trị stale: `0,2584`, `0,1364`, `0,0474`, `158.688`, `6.219`, `96.003`, `0,0163`, `0,0188`, `0,0067`, `3+ seed`, `Không dùng GPU`, `Bộ nhớ chưa đo` nói chung. Không viết Nemenyi như phép đo chưa chạy; hiện đã có artifact `reports/nemenyi_posthoc.json`.
8. Giữ giới hạn thật: `seed 42`, `local[4]`, `1 seed`. Phép đo chi phí riêng đã có wall/RAM/VRAM/I/O; ghi đúng giao thức và giới hạn bằng lời, không dán định danh nội bộ hay đường dẫn tệp log. `serendipity@10` theo định nghĩa hẹp đã đo (`reports/serendipity@10.json`); định nghĩa đầy đủ của bài giảng cần model nguyên thuỷ làm mốc nên chưa đo. Friedman và Nemenyi đã chạy. Không gộp phép đo chi phí với kết quả chất lượng chính thức.
8b. Không nêu bộ dữ liệu ngoài phạm vi (Amazon Reviews, `All_Beauty`). Số nhóm rò rỉ phải khớp Chương 1: đủ bốn nhóm, đúng tên. Không dùng `canonical` trong văn phong giải thích.
9. Dùng `tập huấn luyện`, `tập kiểm tra`, `cách chia tập`, `tính tham số`, `áp dụng sang`, `bộ dữ liệu công khai`, `quy trình xử lý`. Không dùng `train`, `test`, `split`, `fit`, `transform`, `public data`, `pipeline` khi đang diễn giải.
10. Giữ nhãn cũ trong `chuong2.tex`. Không đổi nhãn khi chỉ sửa câu chữ hoặc thứ tự float.
11. Câu thường trước, thuật ngữ sau. Mỗi viết tắt định nghĩa đúng một lần tại lần dùng đầu trong toàn báo cáo bằng `\tvt{}{}`. Kiểm tra `main.vt` sau khi dịch.
12. Câu phải khớp tiền đề. Mỗi số thay đổi phải nêu rõ cái gì đổi, đo bằng chỉ số gì, trong điều kiện nào. Không dùng `con số này`, `điều đó` khi danh từ gốc không nằm ngay trước.
13. Bảng phải tự đứng được. Câu dẫn hứa bao nhiêu dòng thì bảng có bấy nhiêu dòng. Dòng ngoài nhóm chính phải được kể tên cả trong câu dẫn lẫn caption.
14. Đoạn giới thiệu chương chỉ dẫn đường. Không đưa số chi tiết, tên bảng, tên hình, định nghĩa hay kết luận vào đoạn này.
15. Không khẳng định thay nguồn. Phép đo nào chưa có log thì viết `chưa đo` hoặc `chưa chạy`, không suy từ NDCG@10.
16. Số `[1]`...`[10]` trong bảng do lệnh `\cite{}` sinh ra theo thứ tự xuất hiện đầu trong văn bản, không phải thứ tự trong `03_Tai_lieu_tham_khao.md` §0B. Dòng `[5]` hiện là Harper & Konstan; giữ cách này.
17. Xếp hạng tạp chí chỉ giữ khi có nguồn local xác nhận. `03_Tai_lieu_tham_khao.md` ghi TORS chưa kiểm chứng SJR và CORE không xếp tạp chí; không khẳng định `SJR Q1` cho TORS khi chưa có bằng chứng.

## Trạng thái xuất phát

- Branch hiện tại: `docs/chapter2-test-first`. HEAD: `5f9fc6b`. Working tree sạch sau commit.
- Commit trước khi lập plan: `docs: capture chapter 2 bibliography and caption fixes`.
- `Chapter_2_Implementation.md` hiện byte-identical với `Chapter_1_Implementation.md`. SHA256 cũ: `2D1C6B729769A89B4D3EDF0F88F264C433E4BCCE83D37BDE9AF6D82EBEE65F29`. Phải ghi đè, không chắp thêm.
- `MauBaoCao_Latex_Test/chuong2.tex` đã có phần thân `2.3.1`, `2.3.2`, `2.3.3`. Các chỗ còn placeholder: giới thiệu chương, `2.1.1`, `2.1.2`, `2.1.3`, `2.2.1`, `2.2.2`, `2.4`.
- Bảng `tab:danh_gia_xep_hang` và `tab:synthesis_matrix` đã được sửa thành 11 dòng: 10 bài + 1 tài liệu dữ liệu ở dòng `[5]`. Caption đã nêu cả hai nhóm. Giữ cách này.
- Còn khối `huongdan` với cụm `năm bài báo` ở các dòng khoảng `115`, `140`. Đây là hướng dẫn mẫu, phải xóa ở Pha 3. Không mang cụm `năm bài` vào thân báo cáo.
- Có hai khối ảnh placeholder dạng `tikzpicture` tại `fig:mendeley` và `fig:minh_chung_xep_hang`. Chưa có bằng chứng ảnh thật trong repo. Không tự nhận đã chụp.
- Compile Test gần đây nhất: `EXIT=0`, `Output written on main.xdv (40 pages, 709120 bytes)`. Chương 2 chạy từ trang 8 đến hết trang 17; Chương 3 bắt đầu trang 18. Còn cảnh báo `Citation 'vidu_tapchi' ... undefined`, `Citation 'vidu_website' ... undefined`, `Citation 'vidu_baocao' ... undefined` ở Chương 3. Đây là lỗi có trước, nằm ngoài phạm vi Chương 2; ghi nhận, không sửa Chương 3 trong đợt này.
- `Overfull \hbox (2.64212pt too wide) in paragraph at lines 26--27` còn trong log nhưng thuộc Chương 1, nằm ngoài phạm vi Chương 2. Không sửa Chương 1 trong đợt này.
- Độ dài Chương 2 đã đạt `10` trang theo `main.toc` (`8` đến `17`), nằm trong khoảng `10-15` trang. Ảnh chụp không được tính; khung placeholder `tikzpicture` không thay ảnh thật.

## Ánh xạ nguồn

| Nguồn | Dùng cho Chương 2 |
|---|---|
| `MauBaoCao_Latex_Test/chuong2.tex` | Cấu trúc, label, bảng, figure, khối hướng dẫn. Giữ label cũ. |
| `MauBaoCao_Latex_Test/main.tex` | XeLaTeX, `extreport 14pt`, Times New Roman, IEEE style, cơ chế `\tvt{}`. Không copy sang Main. |
| `docs/Project/Main/Rules/Research Methods/report_writing_conventions.md` | Quy tắc ngôn ngữ, số liệu, trích dẫn, bảng, tiền đề, từ viết tắt. Đọc trước khi viết và trước khi nghiệm thu. |
| `docs/Project/Main/Rules/Research Methods/raw_01_Tổng quan PPNCKH.txt` | W5H2 bảy câu hỏi, phát biểu vấn đề năm thành phần, Hướng A/Hướng B, đầu ra bảng W5H2. |
| `docs/Project/Main/Rules/Research Methods/raw_02_Tong Quan Tai Lieu.txt` | Boolean 3 trục, CRAAP, Think-Check-Submit/COPE, đọc ba lượt, ma trận tổng hợp, gap 3 phần, Zotero/IEEE. |
| `docs/Project/Main/Rules/Research Methods/raw_03_Phuong Phap Luan Thiet Ke NC.txt` | Artifact, thiết kế nghiên cứu, độ hiệu lực của phép đo, benchmark công bằng. Chỉ lấy phần phục vụ giải thích gap và đề xuất. |
| `docs/Project/Main/Rules/Research Methods/raw_04_Du_Lieu_Thuc_Nghiem_va_Danh_Gia.txt` | Rò rỉ thời gian, rò rỉ tiền xử lý, rò rỉ theo người/nhóm, bộ chỉ số đánh giá. |
| `docs/Project/Plans/Research/01_De_tai_va_Ke_hoach.md` | Bối cảnh đề tài, MovieLens 25M, W5H2, FINER/RQ, phần cứng, seed, giới hạn 1 seed. |
| `docs/Project/Plans/Research/02_Nguon_du_lieu_va_URL.md` | Nguồn MovieLens, license GroupLens, quyền dùng dữ liệu. |
| `docs/Project/Plans/Research/03_Tai_lieu_tham_khao.md` | Danh sách 10 bài Nhóm A, xếp hạng CORE/SJR, DOI, dataset Harper & Konstan. Không lấy rank cũ. |
| `docs/Project/Plans/Research/05_Ke_hoach_thuc_nghiem.md` | Ba cách chia, danh sách chỉ số, trạng thái đo/chưa đo, cấu hình ALS, FULL 162.541 người dùng. |
| `docs/Project/Plans/Research/07_Gap_3_phan_Known_CriticalGap_Proposed.md` | Bản gap 3 phần đã chốt. Dùng làm chuẩn nội dung, không viết lại từ đầu. |
| `docs/Project/Plans/Research/08_Tao_tac_SLI_va_giao_thuc_audit.md` | SLI, ngưỡng, quy trình kiểm toán 3 bước, artifact dạng quy trình đánh giá. |
| `docs/Project/Main/MetErrors` | Chỉ dùng để đối chiếu lỗi đã sửa. Không mang lỗi cũ vào thân báo cáo. |
| `docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_15slides_Self-Adjustion.pptx` | Chuẩn nhịp diễn đạt: câu ngắn, hỏi - giải thích - chốt. Không chép nguyên slide. Bản này cũ, có cụm `KHÔNG GPU` và `3+ seed`; không dùng làm nguồn trạng thái phép đo. |
| `docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_20slides.extracted.txt` | Slide 23: đối chiếu bảng chi phí wall/RAM/VRAM/I/O và ghi chú giới hạn phép đo. Dùng để kiểm tra cách diễn đạt, không thay artifact/log. |
| `docs/Project/Plans/Research/Implementation/05_Benchmark_Chi_Phi_Van_Hanh_RQ3.md` | Nguồn chốt cho phép đo chi phí riêng: 15/15 hoàn thành, 5 mô hình × 3 cách chia, RTX 4050 6 GB, `seed 42`, `K=10`, `rating >= 4.0`, `fit_scope = FULL all users in parquet`, RSS tại ranh giới phase, VRAM peak allocated/reserved, I/O đĩa, `benchmark_wall_seconds = 1015,43` là thời gian session resume. Không so với thời gian chạy CPU của phép đo chất lượng. |

## Đọc lại hướng dẫn trong `chuong2.tex`

Khối `\begin{huongdan}` là yêu cầu phải trả lời, không phải lời nhắc viết lý thuyết suông. Xóa khối sau khi đã chuyển toàn bộ yêu cầu vào thân.

| Vị trí | Hướng dẫn thực chất yêu cầu gì | Phải ghi rõ trong Chương 2 |
|---|---|---|
| `11-13` - Giới thiệu chương | Nêu ba mục, mạch nối, ba kết quả sau chương; không dội chi tiết | Ba mục `sec:bai_toan_dn`, `sec:cong_cu_tai_lieu`, `sec:synthesis`; mạch bài toán → công cụ và tài liệu → ma trận và gap; ba kết quả đạt được. Không nêu số `25.000.095`, không nêu `Bảng 2.3`. |
| `19-27` + bảng `31-47` + `51-53` - `2.1.1` | Trước bảng: bối cảnh, sáu tệp gốc, quy mô, mốc thời gian, hạ tầng. Bảng tóm tắt sáu tiêu chí. Sau bảng đúng một đoạn ~100 từ. | Không bịa doanh nghiệp hay NDA. Ghi rõ bộ dữ liệu công khai MovieLens. Số thật: `25.000.095`, `162.541`, `59.047`, `1995-2019`. Hạ tầng: HDFS, PySpark, MongoDB, R/Python, Streamlit, `local[4]`, GPU RTX 4050 Laptop 6 GB cho SASRec+CE. Đoạn sau bảng chỉ nối các dòng và nêu điều bảng chưa nói, không liệt kê lại ô. Nhóm rò rỉ và hai phép đo chuyển xuống `2.1.2`, không dồn vào `2.1.1`. |
| `57-89` - `2.1.2` | Một đoạn dẫn trước bảng (khung là gì, vì sao hỏi trước khi đọc điểm, chiều WHY phải chỉ nguyên nhân gốc rễ), bảng `tab:w5h2`, `\FloatBarrier`, một đoạn sau bảng nối bốn nhóm rò rỉ với bảng kiểm và Chương 3. | Bảng là nơi trả lời từng chiều, không phải đoạn văn. Mỗi ô "Phân tích chi tiết" phải hai đến ba câu và có số liệu định lượng: WHAT giữ `98,91%` và `96,1%`; WHO giữ `59.047` phim; WHERE giữ chuỗi HDFS/PySpark/MongoDB/R/Streamlit và `25.000.095`; WHEN giữ `1995-01-09` đến `2019-11-21` (24,8 năm); WHY nêu nguyên nhân gốc rễ là chia ngẫu nhiên bỏ trật tự thời gian, không dừng ở triệu chứng; HOW giữ ba cách chia và hai mốc `0,05`/`0,30`; HOW MUCH giữ `99,9988%`/`0%`, `0,91` đến `1269,70` giây, `1015,43` giây là phiên resume, và câu không quy đổi tiền. Trước bảng khoảng 100-120 từ; sau bảng khoảng 110-130 từ. Không viết `sáu chiều`; không đặt hai phép đo hay chỉ số rò rỉ thành đoạn văn riêng trước bảng. Cấm: câu `Riêng câu hỏi HOW MUCH...`, câu `Chất lượng và chi phí không phải một câu hỏi`, câu `Bảng~\ref{tab:w5h2} ghi bảy chiều và số liệu tương ứng` vì lặp ý đoạn dẫn. |
| `93-95` - `2.1.3` | Một đoạn súc tích theo mẫu Base: bối cảnh và quy mô, vấn đề, hậu quả đo được, giải pháp hiện tại cùng con số hạn chế, khoảng trống, đề xuất | Viết đúng một đoạn, không chia đoạn, không mở bằng câu mô tả cách viết. Đủ sáu vế theo mẫu Base. Số dùng lại từ `2.1.1` và `2.1.2`: `25.000.095`, `162.541`, `59.047`, `98,91%`, `96,1%`, `0,2581`, `0,1332`, `0,0469`. Không lặp bảng `tab:w5h2`, không thêm số mới, không hứa kết quả chưa đo, không dùng mẫu `[Tên doanh nghiệp]`. |
| `105-107` - `2.2.1` | Giới thiệu một công cụ cụ thể, lý do chọn, quy trình tìm - nhập - thẩm định - gắn thẻ - xuất IEEE | Chọn tên cụ thể (Mendeley hoặc Zotero) theo ảnh có thật. Ghi ACM DL, SpringerLink là nguồn đã dùng; chỉ nhắc Scopus/WoS/IEEE Xplore nếu thật sự tra cứu. Giải thích Think--Check--Submit và IEEE có `\cite{}` hoặc `\tvt{}` đúng chỗ. |
| `114-116` - `2.2.2` | Bốn ảnh màn hình, mỗi ảnh có câu dẫn ngay trước và 2-3 câu giải thích sau | Ảnh thứ nhất: thư viện 10 bài + dataset. Ảnh thứ hai: gắn thẻ chủ đề và xếp hạng. Ảnh thứ ba: metadata một bài có DOI. Ảnh thứ tư: xuất trích dẫn IEEE. Nếu ảnh không có, dừng và hỏi user; không đổi chữ placeholder thành nhận định đã làm. |
| `139-141` - `2.3.1` | Theo mẫu Base: đoạn dẫn → bảng `tab:danh_gia_xep_hang` → `\\FloatBarrier` → hình `fig:minh_chung_xep_hang` → `\\FloatBarrier` → đoạn phân tích. Bảng 2.3 phải nằm trong `2.3.1`. | Giữ 10 bài + 1 dataset. Nêu 5 bài tạp chí SJR Q1 và 5 bài hội thảo RecSys có CORE A hiện hành; RecSys '20 ghi `CORE2020 B; CORE2023 xếp A`. Không nhắc 14 tệp tải về, bốn bài Big Data bị loại, SIGIR '23, RecSys '23 tutorial, ESWA hay J. Big Data. Không dùng cụm `mười bốn tệp`. |
| `206-208` - `2.3.2` | Theo mẫu Base: câu dẫn `Bảng~\\ref{tab:synthesis_matrix}` ngay trước bảng, bảng `tab:synthesis_matrix`, `\\FloatBarrier`, một đoạn đọc theo cột. Bảng 2.4 phải nằm trong `2.3.2`. | Giữ `tab:synthesis_matrix` với 11 dòng. Dòng `[5]` là tài liệu mô tả MovieLens, không tính vào 10 bài. Mỗi số kèm tên chỉ số và điều kiện. Không nhắc bài Big Data bị loại. |
| `251-253` - `2.3.3` | Đoạn 200-250 từ, gồm Known / Critical Gap / Proposed và mạch cần thiết của đề tài | Dùng bản `07_Gap_3_phan...`. Đổi trích dẫn viết tay `[1]`, `[2]` thành `\cite{}`. Không tạo bối cảnh Việt Nam giả. Nêu `98,91%`, `96,1%`, ba cách chia, bộ chỉ số, và chốt đóng góp là quy trình kiểm tra, không phải mô hình mới. |
| `266-268` - `2.4` | Điểm lại ba nội dung, một câu chuyển sang Chương 3 | Ba câu bám đúng `sec:bai_toan_dn`, `sec:cong_cu_tai_lieu`, `sec:synthesis`. Câu chuyển nói sang thiết kế quy trình kiểm toán ở Chương 3. Không dùng câu mẫu chung chung về doanh nghiệp. |

Bảng này là bảng đối chiếu, không phải nội dung Chương 2. Thêm vào Pha 4: đối chiếu từng dòng trước khi compile.

## Cách diễn đạt trong báo cáo

- Viết tiếng Việt tự nhiên. Câu trung bình 20-35 tiếng. Câu quá 50 tiếng thì tách.
- Câu thường đứng trước, thuật ngữ đứng sau. Không mở đầu nhiều câu liên tiếp bằng `Vì vậy`, `Do đó`, `Tuy nhiên`.
- Giữ vế song song. Dùng: "bài toán định hướng, công cụ quản lý bằng chứng, ma trận xác lập khoảng trống". Không dùng kiểu vế cuối dài đột ngột và lặp chữ `giúp`.
- Dùng `tập huấn luyện`, `tập kiểm tra`, `cách chia tập`. Không dùng `train`, `test`, `split` làm từ diễn giải. Giữ nguyên `userID`, `movieId`, `rating`, `timestamp`, `local[4]` trong `\texttt{}`.
- `W5H2` là bảy câu hỏi: làm gì, ai làm, ở đâu, khi nào, vì sao, xử lý thế nào, chênh bao nhiêu. Không viết `sáu chiều`.
- Mỗi con số có chủ thể và chỉ số. Viết "Ở chỉ số NDCG@10, mô hình ALS rớt từ ... xuống ..." thay vì "Thấy ALS rớt ...".
- Đoạn giới thiệu chương không nêu con số chi tiết, tên bảng, tên hình hay định nghĩa. Con số `25.000.095` thuộc `2.1.1`, không thuộc đoạn mở đầu.
- Câu dẫn phải đứng ngay trước bảng/hình. Không viết `Bảng~\ref{...}` ở đoạn trước khi bảng xuất hiện.
- Bảng tự đứng được. Câu dẫn nói 11 dòng thì đếm lại 11 dòng. Dòng `[5]` phải được gọi tên.
- `\tvt{}` chỉ gọi một lần cho mỗi tên. Nếu Chương 1 đã định nghĩa `NDCG@10`, `ALS`, `IEEE` thì Chương 2 dùng tên trần, không định nghĩa lại. Nếu chưa có, định nghĩa tại lần đầu trong Chương 2.
- Không dùng từ mơ hồ như `hiệu quả tốt hơn`, `kết quả khả quan` khi chưa nêu tên cách chia, số người và `seed`.
- Không tự khen, không hô hào. Nêu đúng trạng thái phép đo: phép đo chi phí riêng có wall/RAM/VRAM/I/O; `serendipity@10` định nghĩa hẹp và Friedman/Nemenyi đã đo; định nghĩa đầy đủ của `serendipity`, trace bộ nhớ liên tục, Latency P99 và FLOP chưa có thì ghi đúng tên từng chỉ số. Không viết `bộ nhớ chưa đo` nói chung.

## Những gì Chương 2 phải có

### 1. Giới thiệu chương

Mở bằng một tình huống: cùng một mô hình nhưng điểm đổi khi đổi cách chia tập, nên cần xác lập bài toán và nền tài liệu trước khi thiết kế thực nghiệm.

Nêu ba mục bằng câu hỏi, một câu cho mỗi mục:

- `sec:bai_toan_dn`: bài toán được phân tích theo W5H2 và phát biểu lại thế nào cho đo lường được.
- `sec:cong_cu_tai_lieu`: dùng công cụ quản lý tài liệu và thẩm định nguồn ra sao.
- `sec:synthesis`: ma trận tổng hợp chỉ ra khoảng trống nào.

Mạch nối: bài toán định hướng, công cụ quản lý bằng chứng, ma trận xác lập khoảng trống. Ba kết quả sau chương: phân tích được bài toán bằng bảy câu hỏi có số liệu thật; có quy trình sàng lọc và trích dẫn IEEE cho 10 bài + 1 dataset; viết được gap 3 phần làm cơ sở cho Chương 3.

Không nêu `25.000.095`, không nêu `98,91%`, không nêu tên bảng hay hình.

### 2. Phần 2.1 - Phân tích bài toán

#### 2.1.1 Tổng quan bối cảnh

Giữ label `subsec:tong_quan_dn`, bảng `tab:thong_tin_dn`. Đổi nội dung cho trung thực:

- Không có doanh nghiệp nội bộ, không ký NDA. Đây là bối cảnh nghiên cứu dùng bộ dữ liệu công khai MovieLens.
- Caption/ô tiêu đề có thể đổi chữ `doanh nghiệp` thành `bối cảnh khảo sát` hoặc `bối cảnh mô phỏng`, nhưng giữ label.
- Điền các dòng bằng số thật: `25.000.095` lượt chấm, `162.541` người dùng, `59.047` phim, khoảng thời gian `1995-2019`.
- Hạ tầng: HDFS 5 container Hadoop 3.2.1, PySpark 4.2.0, MongoDB, R/Python, Streamlit; chạy Spark `local[4]`; SASRec+CE dùng GPU RTX 4050 Laptop 6 GB.
- Trường dữ liệu: `userID`, `movieId`, `rating`, `timestamp` trong `\texttt{}`. Giải thích một câu: bốn trường mô tả dòng được ghi, chưa nói dòng đó có rò rỉ thời gian hay không.
- Sau bảng, viết một đoạn khoảng 100 từ nối các dòng. Đoạn này cũng phải phân biệt phép đo chất lượng chính thức với phép đo chi phí riêng; nếu nêu RAM/VRAM/I/O thì gắn với giao thức đo và nêu giới hạn đo. Không liệt kê lại từng ô. Sửa hẳn `Overfull \hbox` ở đoạn này.

#### 2.1.2 W5H2

Giữ label `subsec:w5h2`, bảng `tab:w5h2`. Bảng phải có đủ bảy dòng:

| Chiều | Nội dung bắt buộc (hai đến ba câu, có số liệu) |
|---|---|
| WHAT | Rò rỉ và thiên lệch khi đánh giá ngoại tuyến làm sai kết luận gợi ý; giữ `98,91%` rò rỉ ở chia ngẫu nhiên và `96,1%` mẫu bị loại ở chia theo thời gian toàn cục. |
| WHO | Người dùng nhận gợi ý, nhất là nhóm đuôi dài giảm phơi bày trên `59.047` phim; thêm người đọc báo cáo; không bịa bộ phận doanh nghiệp. |
| WHERE | Quy trình xử lý dữ liệu lớn cục bộ: HDFS năm container, PySpark `4.2.0`, MongoDB, R, Streamlit; khâu tách `25.000.095` tương tác và tính chỉ số; Spark `local[4]`, SASRec+CE trên RTX 4050. |
| WHEN | Dữ liệu `1995-01-09` đến `2019-11-21` (24,8 năm); rò rỉ phát sinh lúc tách tập và lặp lại ba lần khi đổi chiến lược chia. |
| WHY | Nguyên nhân gốc rễ là chia ngẫu nhiên bỏ trật tự thời gian, không phải mô hình yếu; mẫu kiểm tra có thể cũ hơn lượt chấm mới nhất của chính người đó. Không dừng ở triệu chứng "điểm tăng". |
| HOW | Ba cách chia (ngẫu nhiên 80/20, theo thời gian toàn cục, để lại tương tác mới nhất); đo chỉ số rò rỉ trước khi đọc điểm với hai mốc `0,05`/`0,30`; phép đo chất lượng ghi NDCG@10 và bốn chỉ số phơi bày, phép đo chi phí chạy riêng. |
| HOW MUCH | `99,9988%` theo định nghĩa toàn cục so với `0%` theo định nghĩa tương đối; tổng thời gian ba cách chia của năm mô hình từ `0,91` đến `1269,70` giây; `1015,43` giây là phiên chạy tiếp sau khi phiên đầu bị hủy; không quy đổi thành tiền, không so chi phí GPU với thời gian CPU. |

Định nghĩa `\tvt{W5H2}{What, Who, Where, When, Why, How, How Much -- bảy câu hỏi phân tích vấn đề}` tại lần dùng đầu. Không định nghĩa lại ở chỗ khác.

Quy tắc viết `2.1.2`:

- Cấu trúc bắt buộc theo mẫu Base: một đoạn dẫn ngắn, bảng `tab:w5h2`, `\FloatBarrier`, một đoạn ngắn sau bảng. Không viết chuỗi đoạn văn dài trước bảng.
- Bảng `tab:w5h2` dùng `longtable`, không dùng `table` + `tabularx`: bảng cao hơn một trang thì `table` không cắt được, LaTeX báo `Float too large for page` và bảng bị khuất dưới lề. Giữ mẫu đang dùng: `\\clearpage` trước `\\begingroup`, `\\arraystretch{1.15}`, `\\fontsize{11}{12.5}\\selectfont`, `\\tabcolsep{4pt}`, cột cuối `p{\\dimexpr\\textwidth-6.4cm-6\\tabcolsep-4\\arrayrulewidth\\relax}`, `\\caption{...}\\label{tab:w5h2}\\\\`, `\\endfirsthead`/`\\endhead` lặp tiêu đề, `\\FloatBarrier` sau `\\end{longtable}`. Đây là mẫu đã cho PDF không tràn và Chương 2 vẫn đạt 10 trang.
- Đoạn dẫn (100-120 từ): khung W5H2 là gì, bảy chiều, dùng trước khi đọc điểm, và chiều WHY phải chỉ nguyên nhân gốc rễ chứ không dừng ở triệu chứng. Câu cuối dẫn vào bảng.
- Bảng là nơi trả lời từng chiều. Mỗi ô "Phân tích chi tiết" hai đến ba câu, có số liệu định lượng, đúng yêu cầu "ít nhất hai đến ba câu, có số liệu định lượng cụ thể" của mẫu Base.
- WHAT giữ `98,91%` và `96,1%`. WHO giữ `59.047` phim và nhóm đuôi dài. WHERE giữ chuỗi HDFS/PySpark/MongoDB/R/Streamlit và `25.000.095`. WHEN giữ `1995-01-09` đến `2019-11-21` và ba lần đổi chiến lược chia. WHY nêu nguyên nhân gốc rễ là chia ngẫu nhiên bỏ trật tự thời gian. HOW giữ ba cách chia và hai mốc `0,05`/`0,30`. HOW MUCH giữ `99,9988%`/`0%`, `0,91` đến `1269,70` giây, `1015,43` giây là phiên resume, và câu không quy đổi tiền.
- Đoạn sau bảng (110-130 từ): bốn nhóm rò rỉ của Chương 1 thành bốn câu hỏi kiểm, hệ quả cách đọc điểm, bảng kiểm bốn câu trả lời, nối sang Chương 3.
- Không viết `sáu chiều`. Không đặt hai phép đo, chỉ số rò rỉ, hay danh sách chưa đo thành đoạn văn riêng trước bảng; các chi tiết đó nằm trong ô bảng hoặc ở `2.1.3`.
- Cấm: câu `Riêng câu hỏi HOW MUCH...`, câu `Chất lượng và chi phí không phải một câu hỏi`, câu dẫn `Bảng~\ref{tab:w5h2} ghi bảy chiều và số liệu tương ứng` (lặp ý đoạn dẫn).

#### 2.1.3 Phát biểu vấn đề

Giữ label `subsec:problem_statement`. Viết **một đoạn duy nhất** theo mẫu Base, đủ sáu vế nối tiếp, mỗi vế một câu, không tách thành nhiều đoạn và không mở đầu bằng danh sách:

1. Bối cảnh: hệ thống gợi ý phim đánh giá ngoại tuyến trên bộ dữ liệu công khai MovieLens 25M, kèm `25.000.095` lượt chấm, `162.541` người dùng, `59.047` phim, giai đoạn 1995--2019.
2. Vấn đề: chia ngẫu nhiên bỏ trật tự thời gian nên `98,91%` tương tác kiểm tra rò rỉ theo lịch sử từng người; điểm cao có thể đến từ tương tác tương lai.
3. Hậu quả đo được: ở NDCG@10, ALS đạt `0,2581` khi chia ngẫu nhiên, `0,1332` khi chia theo thời gian toàn cục và `0,0469` khi để lại tương tác mới nhất, chênh khoảng `5,5` lần dù mô hình và dữ liệu giữ nguyên.
4. Hiện trạng: ba cách chia đã chạy trên cùng quy trình, nhưng chia theo thời gian toàn cục loại được rò rỉ lại bỏ `96,1%` mẫu đánh giá nên số người được đánh giá giảm mạnh; kết quả vẫn dễ đọc sai.
5. Khoảng trống: chưa có nghiên cứu đo đồng thời mức đảo thứ hạng, mức tồn tại của thiên lệch phổ biến và chi phí xử lý trên cùng quy trình quy mô lớn mà vẫn tách bạch phép đo chất lượng với phép đo chi phí.
6. Đề xuất: quy trình kiểm toán gồm chỉ số rò rỉ, số người được đánh giá và bộ chỉ số thống nhất, sao cho mỗi điểm NDCG@10 đọc kèm điều kiện tạo ra nó.

Ràng buộc:

- Đây là đoạn tổng hợp từ W5H2, không lặp lại bảng `tab:w5h2` và không thêm số mới ngoài các số đã dùng ở `2.1.1` và `2.1.2`.
- Không viết mẫu `[Tên doanh nghiệp], một [loại hình]...`. Đề tài không có doanh nghiệp nội bộ.
- Không mở bằng "Phát biểu vấn đề được giữ ở năm phần" hay bất kỳ câu mô tả cách viết; vào thẳng nội dung.
- Không hứa kết quả chưa đo. Không nhắc `serendipity` đầy đủ, Latency P99 hay FLOP như đã có kết quả; Friedman/Nemenyi và `serendipity@10` định nghĩa hẹp đã có artifact.
- Không dùng `pipeline`, `train/test`, `canonical`; dùng `quy trình xử lý`, `tập huấn luyện`, `tập kiểm tra`.

### 3. Phần 2.2 - Ứng dụng công cụ quản lý tài liệu

#### 2.2.1 Giới thiệu công cụ và lý do chọn

Giữ label `subsec:gioi_thieu_cong_cu`. Chọn một tên cụ thể theo ảnh minh chứng có thật: Mendeley hoặc Zotero. Tiêu đề chương giữ nguyên dạng `Mendeley/Zotero`, nhưng thân bài phải nói rõ mình dùng công cụ nào và lý do.

Nêu chuỗi: tìm trong ACM DL/SpringerLink → nhập thư viện → kiểm tra DOI và bản nhà xuất bản → gắn thẻ chủ đề và xếp hạng → xuất IEEE. Giải thích `Think--Check--Submit` bằng một câu thường trước khi viết tắt. Không nhắc Scopus, WoS hay IEEE Xplore như nguồn đã tra cứu nếu không có bằng chứng local.

#### 2.2.2 Minh chứng sử dụng công cụ

Giữ label `subsec:minh_chung_cong_cu`, `fig:mendeley`. Cần bốn ảnh thật:

1. Thư viện hiển thị 10 bài + tài liệu MovieLens với metadata đầy đủ.
2. Gắn thẻ phân loại chủ đề và xếp hạng học thuật.
3. Chi tiết metadata một bài, có DOI, tóm tắt, nguồn, ấn phẩm.
4. Thao tác xuất trích dẫn IEEE.

Mỗi ảnh có câu dẫn ngay trước, caption và 2-3 câu giải thích sau. Nếu chưa có ảnh: giữ placeholder rõ ràng, báo user; không viết "đã minh chứng". Không tự tạo ảnh giả bằng TikZ rồi gọi là ảnh chụp màn hình.

### 4. Phần 2.3.1 - Tiêu chí chọn lọc và độ tin cậy

Giữ label `subsec:tieu_chi_chon_bai`, bảng `tab:danh_gia_xep_hang`, hình `fig:minh_chung_xep_hang`. **Bảng 2.3 phải nằm trong mục `2.3.1`**, ngay sau câu dẫn; không dời sang đầu `2.3.2`.

- Viết chiến lược tìm kiếm: từ khóa theo ba trục, toán tử Boolean AND/OR, CSDL ACM DL và SpringerLink, số kết quả ở từng bước sàng lọc, lý do giữ lại 10 bài.
- Nêu tiêu chí vào và tiêu chí loại: thời gian gần đây, liên quan trực tiếp đến rò rỉ/chia tập/thiên lệch, phương pháp có bình duyệt, bản nhà xuất bản, không phải ấn phẩm săn mồi.
- Nhắc CRAAP và Think--Check--Submit nếu đã có trong bài giảng; không tự thêm chi tiết ngoài nguồn.
- Giữ cấu trúc 10 bài + 1 dataset: 5 bài tạp chí SJR Q1, 5 bài hội thảo RecSys có CORE A hiện hành. Riêng RecSys '20 ghi `CORE2020 B; CORE2023 xếp A`. Bài 2026 chỉ để mở rộng phạm vi, không làm bằng chứng định lượng chính.
- Bảng có 11 dòng. Câu dẫn nói rõ: 10 bài nghiên cứu + 1 tài liệu mô tả bộ dữ liệu ở dòng `[5]`. Dòng `[5]` trích Harper & Konstan theo license GroupLens, không tính vào 10 bài. Caption giữ dạng `Đánh giá độ tin cậy và xếp hạng của 10 bài báo và tài liệu mô tả bộ dữ liệu`.
- Không xóa dòng `[5]` để tránh số trích dẫn hẩy từ `[4]` sang `[6]`.
- Định nghĩa `SJR`, `CORE`, `DOI` đúng lần đầu bằng `\tvt{}` nếu Chương 1 chưa định nghĩa. Trong ô bảng chỉ ghi tên trần.
- Cấu trúc cố định trong `2.3.1`, theo mẫu Base và quy tắc "Câu dẫn phải đứng ngay trước bảng":

  1. Đoạn dẫn ngắn: chiến lược tìm, tiêu chí vào/loại, thẩm định, rồi câu cuối dẫn vào `Bảng~\\ref{tab:danh_gia_xep_hang}`.
  2. `\\begin{table}` chứa `tab:danh_gia_xep_hang` với 11 dòng.
  3. `\\FloatBarrier` ngay sau `\\end{table}`.
  4. Hình chờ `fig:minh_chung_xep_hang` và câu dẫn liên quan; giữ nguyên trạng thái chờ ảnh.

- Không kể lể danh sách bài bị loại. Cấm các cụm `Mười bốn tệp tải về`, `luồng lọc gồm mười bốn tệp`, `bốn tệp không dùng`, `Sàng lọc theo tiêu chí loại để lại bốn tệp`, `Số liệu này chỉ mô tả phạm vi tổng quan`, cùng tên SIGIR '23, RecSys '23 tutorial, J. Big Data 2019, ESWA 2023 và cụm `bản tải về bị chặn`. Chỉ báo cáo mười bài đã chọn và một tài liệu dữ liệu. Nếu cần nói tiêu chí loại thì viết một câu chung: `Loại ấn phẩm không có bản nhà xuất bản, không rõ bình duyệt hoặc không trực tiếp đo chia tập, rò rỉ và thiên lệch`.
- `\\FloatBarrier` sau bảng để đoạn giải thích không bị đẩy lên trước bảng. Kiểm lại bằng `pdftotext -layout`: dòng `Bảng 2.3` phải nằm trước đoạn sau bảng và trong phạm vi `2.3.1`.
- Nếu bảng vẫn trôi qua trang khác, sửa thứ tự nguồn trước; không đổi cấu trúc tài liệu chỉ để ép float.

### 5. Phần 2.3.2 - Ma trận tổng hợp

Giữ label `subsec:ma_tran`, bảng `tab:synthesis_matrix`. **Bảng 2.4 phải nằm trong mục `2.3.2`**, không trôi sang đầu `2.3.3`. Cấu trúc: một câu dẫn `Bảng~\ref{tab:synthesis_matrix}` đứng ngay trước `\\begin{table}`, `\\FloatBarrier` ngay sau `\\end{table}`, rồi một đoạn đọc ma trận theo cột và nối sang `2.3.3`. Kiểm bằng `pdftotext -layout`: dòng `Bảng 2.4` nằm trước đoạn phân tích và trong phạm vi `2.3.2`.

- Bảng có 11 dòng: 10 nghiên cứu liên quan + tài liệu MovieLens ở dòng `[5]`. Caption giữ dạng `Ma trận tổng hợp 10 bài báo và tài liệu mô tả bộ dữ liệu`.
- Cột đầu ghi số trích dẫn do `\cite{}` sinh ra, kèm xếp hạng. Không gõ tay `[1]`, `[5]`, `[10]` trong ô.
- Mỗi số trong ô phải kèm tên chỉ số và điều kiện. Sửa các ô kiểu `Beauty tăng từ 0,022 lên 0,040` và `NMF tăng từ 0,0879 lên 0,1811` bằng cách nêu rõ chỉ số được đo. `gấp khoảng 4 lần` phải nói đối tượng và chỉ số.
- Ô bảng dùng tiếng Việt. Ngoài tên riêng, định danh trong `\texttt{}` và tên phương pháp đã định nghĩa, không để thuật ngữ tiếng Anh trần.
- Hạn chế (GAP) phải nối được vào `2.3.3`; không dùng cụm chung chung `chưa có nghiên cứu` khi bài đã có phần tương tự.
- Đoạn sau bảng chỉ nói mười bài đã chọn. Không nhắc bốn bài Big Data bị loại, không viết `mười bốn tệp`, không kể lại lý do loại trừ đã bỏ ở `2.3.1`.
- Nếu bảng báo `Float too large for page`, chuyển sang `longtable` theo rule chống float trôi trong `report_writing_conventions.md`.

### 6. Phần 2.3.3 - Research Gap

Giữ label `subsec:research_gap`. Dùng bản đã chốt trong `07_Gap_3_phan_Known_CriticalGap_Proposed.md`, độ dài 200-250 từ.

- `Known`: ba điểm đồng thuận. Đổi `[1, 3, 10]`, `[5, 6]`, `[9]` thành lệnh `\cite{}` tương ứng.
- `Critical Gap`: chưa nghiên cứu nào đo đồng thời đảo thứ hạng, mức tồn tại của thiên lệch phổ biến, chi phí xử lý trên cùng quy trình dữ liệu lớn. Nêu thiếu định nghĩa rò rỉ tương đối theo lịch sử từng người.
- `Proposed`: ba cách chia ngẫu nhiên 80/20, theo thời gian toàn cục, để lại tương tác mới nhất của mỗi người; bộ chỉ số NDCG@10, độ phủ danh mục, độ phủ đuôi dài, Gini phơi bày, tỷ lệ thiên lệch phổ biến; baseline phổ biến và ALS; nền tảng Spark/HDFS/MapReduce.
- Số sơ bộ: `98,91%` rò rỉ ở chia ngẫu nhiên, `96,1%` mẫu bị loại ở chia thời gian toàn cục. Mỗi số kèm điều kiện.
- Không viết bối cảnh Việt Nam khi không có dữ liệu Việt Nam. Đặc thù đề tài là quy trình kiểm toán trên dữ liệu công khai quy mô lớn.
- Chốt: đóng góp là evaluation framework/quy trình kiểm tra trước khi đọc điểm, không phải thuật toán gợi ý mới.

### 7. Phần 2.4 - Tổng kết chương

Giữ label `sec:tong_ket_c2`. Ba câu tóm tắt, một đoạn giới hạn còn mở, một câu chuyển sang Chương 3:

1. Bài toán rò rỉ và thiên lệch đã được phân tích bằng W5H2 và phát biểu thành năm phần có số liệu nguồn thật.
2. Công cụ quản lý tài liệu và thẩm định nguồn đã tạo bộ 10 bài + 1 dataset có trích dẫn IEEE.
3. Ma trận tổng hợp đã tách Known, Critical Gap, Proposed; khoảng trống nằm ở phép đo đồng thời trên cùng quy trình dữ liệu lớn.

Sau ba câu tóm tắt, thêm một đoạn ngắn nêu đúng trạng thái hiện tại: bốn ảnh chụp Zotero vẫn là khung chờ; phép đo chất lượng dùng một seed 42 trên `local[4]`; Friedman và Nemenyi đã chạy trên bốn mô hình dùng chung tập user; `serendipity@10` theo định nghĩa hẹp đã đo, định nghĩa đầy đủ của bài giảng chưa đo; chưa có dấu vết bộ nhớ liên tục; phép đo chi phí chạy riêng với phép đo chất lượng.

Câu chuyển nối sang Chương 3: thiết kế quy trình kiểm toán và câu hỏi nghiên cứu. Không dùng câu mẫu `khoảng trống ... cơ sở vững chắc` nếu đọc lên như slide chung chung.

## Label phải giữ nguyên

Trong `chuong2.tex`:

- `ch:chuong2`
- `sec:bai_toan_dn`, `subsec:tong_quan_dn`, `tab:thong_tin_dn`
- `subsec:w5h2`, `tab:w5h2`, `subsec:problem_statement`
- `sec:cong_cu_tai_lieu`, `subsec:gioi_thieu_cong_cu`, `subsec:minh_chung_cong_cu`, `fig:mendeley`
- `sec:synthesis`, `subsec:tieu_chi_chon_bai`, `tab:danh_gia_xep_hang`, `fig:minh_chung_xep_hang`
- `subsec:ma_tran`, `tab:synthesis_matrix`, `subsec:research_gap`
- `sec:tong_ket_c2`

Không định nghĩa lại label của Chương 1, Chương 3, Tóm tắt, Kết luận. Nếu thêm figure cho bốn ảnh màn hình, dùng label mới, ổn định, và `\ref{}` đúng; không tái dùng `fig:mendeley` hay `fig:minh_chung_xep_hang` cho hai đối tượng khác nhau.

## Quy trình thực hiện

### Pha 0 - Khóa phạm vi

1. Xác nhận đang ở `docs/chapter2-test-first`.
2. Không mở/sửa bản Main và Base.
3. Ghi hash hiện tại của `chuong2.tex` và `tailieuthamkhao.bib` trong Test nếu cần đối chiếu.
4. Chỉ sửa `MauBaoCao_Latex_Test/chuong2.tex`; `tailieuthamkhao.bib` chỉ sửa khi có `\cite{}` mới thật sự cần.

### Pha 1 - Kiểm tra bibliography trước

File: `MauBaoCao_Latex_Test/tailieuthamkhao.bib`.

1. Hiện có 11 entry: 10 bài + Harper & Konstan. Giữ số này.
2. Kiểm tra mọi key dùng trong `chuong2.tex` có trong bib: `ji2023leakage`, `daniil2024bias`, `gusak2025split`, `parajuli2026validity`, `harper2015movielens`, `chen2023bias`, `klimashevskaia2024survey`, `meehan2025coldstart`, `shi2023relieving`, `tamm2021quality`, `meng2020splitting`.
3. Giữ `\bibliographystyle{ieeetr}`. Không đổi sang `plain` hay `unsrt`.
4. Không tự thêm ba bài gốc ItemKNN/ALS/SASRec từ slide. Nếu muốn thêm, làm đợt riêng vì sẽ đổi thứ tự trích dẫn và phải sửa lại cả hai bảng.

### Pha 2 - Viết Chương 2 trên Test

File: `MauBaoCao_Latex_Test/chuong2.tex`.

Viết theo thứ tự:

1. Giới thiệu chương.
2. `subsec:tong_quan_dn` + `tab:thong_tin_dn`.
3. `subsec:w5h2` + `tab:w5h2`.
4. `subsec:problem_statement`.
5. `subsec:gioi_thieu_cong_cu`, `subsec:minh_chung_cong_cu` + `fig:mendeley`.
6. `subsec:tieu_chi_chon_bai` + `tab:danh_gia_xep_hang` + `fig:minh_chung_xep_hang`.
7. `subsec:ma_tran` + `tab:synthesis_matrix`.
8. `subsec:research_gap`.
9. `sec:tong_ket_c2`.

Giữ label. Giữ cấu trúc section. Thay toàn bộ `Nội dung của phần này.` bằng nội dung thật. Đọc lại từng mục theo bảng "Đọc lại hướng dẫn" trước khi sang mục sau. Nếu câu cần giải thích thêm thuật ngữ thì thêm định nghĩa ngay tại chỗ, đúng một lần.

Phần `2.3.1`-`2.3.3` đã có thân: chỉ tinh chỉnh, không viết lại trừ khi phát hiện sai nguồn, sai số, sai điều kiện hoặc sai trích dẫn.

### Pha 3 - Dọn template

Trước khi compile cuối cùng trên Test:

1. Xóa mọi khối `\begin{huongdan} ... \end{huongdan}`.
2. Xóa `[Học viên điền]`, `[Tên chính thức hoặc tên giả nếu bảo mật]`, `[Chèn ảnh ...]`, `[Điền]` và mô tả hướng dẫn dư.
3. Xóa cụm `năm bài báo` trong thân. Con số đúng là 10 bài + 1 tài liệu dữ liệu.
4. Xử lý riêng hai figure placeholder: có ảnh thật thì cắm ảnh; không có thì dừng, báo user. Không biến placeholder thành câu khẳng định.
5. Kiểm tra lại ba mục `2.1`, `2.2`, `2.4` không còn câu mẫu của template.

### Pha 4 - Kiểm tra Test

Chạy từ thư mục Test. Kiểm tra văn bản:

```powershell
cd "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test"
Select-String -Path chuong2.tex -Pattern 'Nội dung của phần này|Học viên điền|Chèn ảnh|\\begin\{huongdan\}|Có / Không|năm bài báo'
Select-String -Path chuong2.tex -Pattern '0,2584|0,1364|0,0474|158\.688|6\.219|96\.003|0,0163|0,0188|0,0067|3 seed|9 bài CORE|14 bài|Không dùng GPU|chưa đo memory'
Select-String -Path chuong2.tex -Pattern '\btrain\b|\btest\b|\bsplit\b|\bfit\b|\btransform\b|public data|validity|pipeline|recsys'
```

Kết quả phải rỗng, trừ định danh trong `\texttt{}` hoặc câu trích dẫn có chủ đích.

Kiểm tra khác:

- Mỗi `\cite{}` có entry trong bib. Mỗi `\ref{}` có `\label{}` tương ứng. Không trùng label.
- Bảng `tab:danh_gia_xep_hang` và `tab:synthesis_matrix` có đúng 11 dòng; dòng `[5]` được câu dẫn và caption kể tên.
- Câu dẫn `Bảng~\ref{}` và `Hình~\ref{}` đứng ngay trước float tương ứng. Thứ tự float trên PDF khớp ý định trong `.tex`.
- Đối chiếu bảng "Đọc lại hướng dẫn": mỗi dòng có câu trả lời cụ thể trong bản Test.
- Mỗi viết tắt có đúng một định nghĩa bằng `\tvt{}`. Không gọi `\tvt{}` hai lần cho cùng tên.
- W5H2 có bảy dòng, không phải sáu. Problem statement có năm phần. Gap có Known/Critical Gap/Proposed.
- Bộ nhớ và `serendipity` ghi đúng trạng thái riêng. Phép đo chi phí riêng đã có RAM tại ranh giới phase và VRAM peak allocated/reserved; không viết `bộ nhớ chưa đo`. Nemenyi đã chạy; ghi CD 0,0663 hạng TB nếu có nhắc. `serendipity@10` định nghĩa hẹp đã đo; định nghĩa đầy đủ chưa đo. GPU không viết `Không dùng GPU`.
- Mỗi con số chi phí phải kèm artifact/giao thức hoặc được dẫn từ slide 20 bài; không so sánh trực tiếp chi phí GPU riêng với thời gian chạy CPU của phép đo chất lượng.
- Đọc to một lượt: câu nào nghe như slide thì thêm chủ ngữ - vị ngữ; câu nào quá 50 tiếng thì tách; vế song song phải cùng cấu trúc.

Compile:

```powershell
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\latexmk.exe" -xelatex -interaction=nonstopmode main.tex
```

Nếu cần bộ lệnh rời:

```powershell
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\xelatex.exe" -interaction=nonstopmode main.tex
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\bibtex.exe" main
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\xelatex.exe" -interaction=nonstopmode main.tex
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\xelatex.exe" -interaction=nonstopmode main.tex
```

Kiểm tra PDF và phụ trợ:

- `main.pdf` tạo thành công. Chương 2 dài `10-15` trang, không tính ảnh chụp màn hình theo lời giảng viên. Từ `main.toc`, chương 2 bắt đầu trang 8 và chương 3 bắt đầu trang 18, tức chương 2 dài 10 trang; đạt.
- Không có `??` ở citation, reference, figure, table trong phạm vi Chương 2.
- Không còn `Overfull \hbox` ở đoạn `2.1.1`.
- Bảng 2.3, 2.4 không tràn trang; 11 dòng; caption đúng.
- `main.vt` có nội dung, không rỗng, không tên lặp.
- Ba cảnh báo `vidu_*` ở Chương 3 nếu còn thì ghi vào biên bản kiểm tra. Không sửa Chương 3 trong đợt này.

### Pha 5 - Sao chép sang Main

Chỉ thực hiện khi Pha 4 đạt hết và user xác nhận sang bản chính.

```powershell
Copy-Item "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test\chuong2.tex" "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Main\chuong2.tex" -Force
Copy-Item "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test\tailieuthamkhao.bib" "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Main\tailieuthamkhao.bib" -Force
```

Không copy `main.tex`. Không copy Chương 1, Chương 3, Kết luận, Tóm tắt. Không đụng Base.

### Pha 6 - Kiểm tra Main

```powershell
cd "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Main"
& "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\latexmk.exe" -xelatex -interaction=nonstopmode main.tex
git diff --check
git status --short
```

Kết quả chấp nhận:

- Main compile thành công.
- Main vốn không có `main.vt`. Sau khi copy, chạy lại XeLaTeX rồi kiểm tra `main.vt` trong Main; nếu rỗng hoặc thiếu mục, dừng và báo user.
- Chương 2 sạch placeholder, không banned value, không undefined cite/ref trong phạm vi Chương 2.
- Chỉ các file sau đổi trong đợt này: `chuong2.tex`, `tailieuthamkhao.bib`, `main.pdf` nếu PDF được regenerate.
- Base không đổi.
- Không commit file tạm, backup, reference ngoài phạm vi.

## Tiêu chí dừng

Dừng đợt này khi:

1. `Chapter_2_Implementation.md` có đúng kế hoạch này, không còn câu của kế hoạch Chương 1.
2. Chương 2 trong Test sạch placeholder, đúng label, đúng 10 bài + 1 dataset, đúng số liệu chuẩn.
3. Mỗi khối hướng dẫn cũ có câu trả lời cụ thể trong thân; không khối `huongdan` nào còn lại.
4. W5H2 có bảy chiều; problem statement có năm phần; gap có Known/Critical Gap/Proposed.
5. Bảng 2.3 và 2.4 có 11 dòng; dòng `[5]` được giải thích; caption nêu cả hai nhóm.
6. Giọng văn khớp `report_writing_conventions.md`: câu thường trước, thuật ngữ sau, bảng tự đứng, số kèm điều kiện.
7. Test compile thành công bằng XeLaTeX; `main.vt` có nội dung; PDF không `??` trong phạm vi Chương 2.
8. Main chỉ được cập nhật sau Test pass và có xác nhận sang bản chính.
9. Main compile thành công, `git diff --check` sạch, Base nguyên vẹn.

Chưa làm trong đợt này: viết thân Chương 2, chèn ảnh thật nếu chưa có, sửa Chương 3, thêm ba bài gốc mô hình, commit file kế hoạch khi chưa được yêu cầu.
