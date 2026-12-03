# Kế hoạch viết Kết luận: bản Test trước, bản chính sau

## Mục tiêu

Hoàn thành phần **KẾT LUẬN** trong `MauBaoCao_Latex_Test`. Giữ nguyên khung của `MauBaoCao_Latex_Base/ketluan.tex`: không đánh số chương, bốn mục đánh số `1.` đến `4.`, một bảng tự đánh giá, độ dài `1–2` trang. Chỉ sao chép sang `MauBaoCao_Latex_Main` sau khi bản Test đạt tiêu chí nghiệm thu và có xác nhận của user. Không đụng `MauBaoCao_Latex_Base`.

Kết luận không viết lại Chương 3. Phần này nhìn lại hành trình nghiên cứu, tự đánh giá trung thực theo nhịp báo cáo tham khảo `MAIVANTRONGNGHIA_MIT26206.pdf`, rồi nêu hướng đi tiếp. Số liệu chỉ lấy từ các kết quả đã chốt trong Chương 3 và các plan đã kiểm chứng. Không dùng số stale từ slide cũ khi slide mâu thuẫn với kết quả hiện tại.

## Đường dẫn làm việc

- Test: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test`
- Main: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Main`
- Base: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Base`
- File cần viết: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test\ketluan.tex`
- Kế hoạch này: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\Plans\Chapter_4\Conclusion_Implementation.md`
- Quy tắc trình bày: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Rules\Research Methods\report_writing_conventions.md`
- Mẫu cấu trúc: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Base\ketluan.tex`
- Báo cáo tham khảo: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\References\MAIVANTRONGNGHIA_MIT26206.pdf`
- Slide thuyết trình: `d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion.pptx`

## Nguyên tắc cố định

1. `Test -> verify -> Main`. Không đi tắt. Không commit khi chưa có yêu cầu.
2. Giữ nguyên phần mở đầu của Base: `\phantomsection`, `\addcontentsline{toc}{chapter}{KẾT LUẬN}`, `\chapter*{KẾT LUẬN}`, khối `\begin{spacing}{1.2}`, bộ đếm section/table. Không đổi tiêu đề chương.
3. Giữ nguyên bốn mục và thứ tự: `1. Tóm tắt kết quả đạt được`, `2. Tự đánh giá tính khả thi`, `3. Những hạn chế của đề cương hiện tại`, `4. Bài học kinh nghiệm và hướng nghiên cứu tương lai`.
4. Giữ nguyên nhãn: `sec:kl_tom_tat`, `sec:kl_kha_thi`, `tab:kha_thi`, `sec:kl_han_che`, `sec:kl_bai_hoc`. Không đổi caption `Tự đánh giá tính khả thi của đề cương`.
5. Giữ đúng một bảng `tab:kha_thi`, ba cột `Yếu tố | Tự đánh giá | Mức độ sẵn sàng`, bốn dòng `Dữ liệu | Kỹ năng kỹ thuật | Ngân sách | Thời gian`. Không thêm hình, không thêm bảng kết quả, không dán lại bảng Chương 3.
6. Xóa toàn bộ khối `huongdan` và các cụm `Nội dung của phần này`. Thay bằng thân báo cáo hoàn chỉnh. Không để lại lời hướng dẫn của người soạn.
7. Độ dài `1–2` trang. Bám nhịp báo cáo tham khảo: mỗi mục là đoạn văn đặc, không dùng bullet list; liệt kê bằng `Thứ nhất`, `Thứ hai`, `Thứ ba` trong cùng đoạn.
8. Câu dẫn bảng đứng ngay trước bảng. `\FloatBarrier` đứng ngay sau `\end{table}`. Kiểm tra vị trí trên PDF sau khi compile.
9. Không viết cú pháp LaTeX vào câu văn. Không dùng `trong repo`, `file`, `script`, `artifact`, `đường dẫn log`. Không nhắc tên tệp nội bộ. Nói bằng tên phép đo, giao thức, giới hạn và con số.
10. Dùng thuật ngữ đã chốt ở mục 10 của quy tắc: `MostPopular`, `Random`, `ALS`, `ItemKNN`, `SASRec + CE`, `CPU`, `GPU`, `VRAM`, `seed 42`, `local[4]`, `1 seed`, `CD`, `kiểm định hậu kiểm Nemenyi`. Không dùng `sàn`, `tầng kinh điển`, `mô hình phổ biến nhất`, `bộ xử lý trung tâm`, `kiểm định hậu định`, `khoảng cách tới nghĩa`, `t/g/c`.
11. Giữ giới hạn thật: `seed 42`, `local[4]`, `1 seed`. SASRec + CE chạy riêng trên GPU RTX 4050 Laptop 6 GB, tập đánh giá khác với bốn mô hình kia, không xếp chung bảng thứ hạng. Phép đo chi phí riêng không so trực tiếp với kết quả chất lượng.
12. Không dùng số stale: `0,2584`, `0,1364`, `0,0474`, `158.688`, `6.219`, `96.003`, `0,0163`, `0,0188`, `0,0067`, `3+ seed`, `9 bài CORE A*/A`, `14 bài`, `Không dùng GPU`, `Bộ nhớ chưa đo` nói chung. Slide cũ có `0,2584`, `0,2556`, `0,0474`, `0,0467`, `2 baseline`, `30k user`, `3 seed`, `EASE`; không chép vào Kết luận.
13. Mọi viết tắt định nghĩa đúng một lần bằng `\tvt{}{}` tại lần dùng đầu trong toàn báo cáo. Nếu viết tắt đã định nghĩa ở Chương 3 thì ở Kết luận dùng tên trần, không định nghĩa lại.
14. `\cite{}` chỉ dùng khi có khóa thật trong `tailieuthamkhao.bib`. Kết luận có thể không cần trích dẫn mới; nếu có thì đặt ngay câu có ý mượn.

## Trạng thái xuất phát

- `MauBaoCao_Latex_Base/ketluan.tex` và `MauBaoCao_Latex_Test/ketluan.tex` đều là khung `80` dòng, còn placeholder và bốn khối hướng dẫn. Chưa có thân Kết luận.
- `Plans/Chapter_4` hiện trống. Tạo mới `Conclusion_Implementation.md`.
- Báo cáo tham khảo `MAIVANTRONGNGHIA_MIT26206.pdf` có Kết luận khoảng `1,35` trang: bốn mục `1` đến `4`, một bảng `Bảng KL1` với bốn dòng, không có hình. Cách diễn đạt: nối Chương 1 → Chương 2 → Chương 3; nêu thẳng kết quả sơ bộ; tự đánh giá có bottlenecks; hạn chế kèm cách bù; hướng tương lai nối lại mục đóng góp.
- Slide phụ lục có bảng chất lượng, cặp kiểm định và chi phí, nhưng một số số đã cũ. Dùng số đã chốt trong `MauBaoCao_Latex_Test/chuong3.tex` làm nguồn chốt.
- Chương 3 Test hiện dài `15` trang, từ trang `20` đến trước KẾT LUẬN trang `35`. Kết luận hiện bắt đầu trang `35`. Sau khi viết, kiểm tra lại mục lục.

## Cấu trúc bắt buộc theo Base

Thứ tự không đổi:

1. Khung chương: `\phantomsection`, `\addcontentsline`, `\chapter*{KẾT LUẬN}`, `\begin{spacing}{1.2}`, bộ đếm.
2. `1. Tóm tắt kết quả đạt được`, label `sec:kl_tom_tat`. Không có float. Tối đa nửa trang.
3. `2. Tự đánh giá tính khả thi`, label `sec:kl_kha_thi`. Câu dẫn → `tab:kha_thi` → `\FloatBarrier` → một đoạn ngắn nối bottlenecks.
4. `3. Những hạn chế của đề cương hiện tại`, label `sec:kl_han_che`. Không có float. Ba hạn chế viết inline.
5. `4. Bài học kinh nghiệm và hướng nghiên cứu tương lai`, label `sec:kl_bai_hoc`. Không có float. Nối `mục~\ref{subsec:dong_gop_mo_rong}`.
6. `\end{spacing}`.

Không thêm mục `5`, không thêm bảng thứ hai, không thêm hình, không đổi nhãn.

## Yêu cầu nội dung từng mục

| Mục | Hướng dẫn Base yêu cầu | Phải ghi trong Test |
|---|---|---|
| Khung chương | Kết luận không đánh số chương, trọng số `5%`, `1–2` trang | Giữ nguyên lệnh mở đầu và bộ đếm của Base. Xóa toàn bộ khối hướng dẫn. Không thay `\chapter*{}` bằng `\chapter{}`. |
| `1. Tóm tắt kết quả đạt được` | Không quá nửa trang; mỗi chương hai đến ba câu; dùng ngôn ngữ kết nối, không liệt kê rời rạc | Đoạn 1: Chương 1 hệ thống hóa bốn nhóm rò rỉ, khung W5H2 và cơ sở tài liệu. Đoạn 2: Chương 2 chốt phát biểu vấn đề, mười bài liên quan cộng một tài liệu dữ liệu, chỉ ra gap: chưa có phép đo đồng thời rò rỉ, thiên lệch và chi phí trên cùng điều kiện chia tập. Đoạn 3: Chương 3 đề xuất SLI, thao tác đọc kết quả ba bước và năm mô hình đối chiếu; nối kết quả sơ bộ đã chốt. Không dán cả bảng Chương 3. |
| `2. Tự đánh giá tính khả thi` | Đánh giá bốn yếu tố; không nói tất cả ổn nếu có rủi ro; có bảng | Câu dẫn nêu trước tỷ lệ sẵn sàng và bottleneck. Bảng KL1 giữ ba cột và bốn dòng như Base, điền nội dung thật. Sau bảng một đoạn ngắn: dữ liệu và chi phí đã có, rủi ro nằm ở thời gian và độ ổn định một seed. |
| `3. Những hạn chế của đề cương hiện tại` | Hai đến ba hạn chế; giải thích vì sao chấp nhận được trong tiểu luận | Viết ba hạn chế inline. Mỗi hạn chế gồm thừa nhận + cách xử lý hoặc giới hạn kết luận. Chốt bằng câu các hạn chế chấp nhận được vì đã nêu cùng giới hạn và không làm sai câu hỏi lõi. Không tự hạ thấp đề tài quá mức. |
| `4. Bài học kinh nghiệm và hướng nghiên cứu tương lai` | Bài học phương pháp luận, bài học công cụ, hai đến ba hướng cụ thể, nối `subsec:dong_gop_mo_rong` | Bài học phương pháp: khóa định nghĩa và cấu hình trước khi đọc điểm; báo số người dùng cạnh điểm; kiểm định cặp và CD trước khi kết luận. Bài học công cụ: Zotero + LaTeX giữ trích dẫn và trình bày nhất quán; lưu vết cấu hình, checksum và kết quả giúp truy số. Ba hướng: thêm seed, đưa SASRec + CE về cùng tập đánh giá với ngân sách tinh chỉnh bằng nhau, thử miền dữ liệu khác có mốc thời gian. Nối mục~\ref{subsec:dong_gop_mo_rong}. |

## Số liệu đã chốt được phép dùng

Dùng tối đa `4` nhóm số trong mục `1`. Mỗi nhóm phải nối với câu hỏi hoặc tạo tác tương ứng. Không biến Kết luận thành bảng kết quả thứ hai.

1. **Quy mô dữ liệu và chia tập.** MovieLens ml-25m có `25.000.095` lượt chấm, `162.541` người dùng, `59.047` phim, trải từ `09/01/1995` đến `21/11/2019`. Ba cách chia: ngẫu nhiên `80/20`, theo mốc thời gian toàn cục, để lại tương tác mới nhất của mỗi người. Chỉ nêu nếu cần nối Chương 2 với dữ liệu thật; không lặp lại cả đoạn mô tả dữ liệu.
2. **Phản ví dụ rò rỉ.** Với cách để lại tương tác mới nhất, định nghĩa toàn cục gán `99,9988\%` rò rỉ, định nghĩa tương đối do đề tài đề xuất cho `0\%`. Với chia ngẫu nhiên, SLI tương đối là `98,9158\%`. Đây là bằng chứng cho SLI và RQ2.
3. **Độ lớn hiệu ứng.** Cùng ALS, NDCG@10 đi từ `0,2581` ở chia ngẫu nhiên xuống `0,1332` ở chia theo thời gian và `0,0469` ở cách để lại tương tác mới nhất; mức cuối thấp hơn mức đầu khoảng `5,5` lần. Số người dùng được đánh giá tương ứng `158.626`, `6.214`, `95.977`. Không viết tỷ lệ này như bằng chứng mô hình kém đi theo thời gian.
4. **Kiểm định và đối chuẩn.** Friedman và hậu kiểm Nemenyi chạy trên bốn mô hình cùng tập người dùng đánh giá, `CD = 0,0663` hạng trung bình; Random khác biệt có ý nghĩa thống kê với ba mô hình còn lại, ba mô hình đó không khác biệt có ý nghĩa thống kê. SASRec + CE là tham chiếu SOTA trên GPU RTX 4050 Laptop 6 GB, tập đánh giá khác nên không nằm trong phép thử chung.

Có thể nêu ngắn chi phí: tổng thời gian của bốn mô hình trên CPU là `15,3`, `111,1`, `286,7`, `499,7` giây; SASRec + CE có `1.269,70` giây ở phép đo riêng trên GPU. Chỉ dùng khi đoạn tự đánh giá cần bằng chứng chi phí. Không so trực tiếp hai nhóm thời gian này.

Không dùng trong Kết luận: danh sách đầy đủ NDCG/MRR/Coverage/Diversity của năm mô hình; mười cặp kiểm định; bảng RAM max, VRAM max và I/O đĩa; chi tiết hiệu ứng r từng cặp. Những nội dung đó đã nằm ở Chương 3.

## Nhịp viết theo báo cáo tham khảo

- Mục `1`: đi từ chương trước sang chương sau bằng các cụm `Chương 1 đặt đề tài vào ...`, `Trên khung đó, Chương 2 ...`, `Từ khoảng trống này, Chương 3 ...`. Sau đó thêm một câu kết quả sơ bộ theo dạng `Kết quả sơ bộ cho thấy ... nhưng cũng cho thấy ...`.
- Mục `2`: câu dẫn nêu tỷ lệ sẵn sàng và bottleneck trước khi nhắc bảng. Ví dụ cấu trúc: ba yếu tố đã sẵn sàng, thời gian ở mức trung bình; bottleneck nằm ở độ ổn định một seed và chuẩn hóa trình bày kiểm định. Sau bảng không lặp lại từng dòng.
- Mục `3`: dùng `Thứ nhất`, `Thứ hai`, `Thứ ba` trong cùng đoạn. Mỗi hạn chế có nguyên nhân và cách giới hạn kết luận. Câu chốt nêu rõ các hạn chế chấp nhận được trong phạm vi tiểu luận và không chặn RQ1, RQ2, RQ3, RQ4 ở mức khả thi.
- Mục `4`: tách `Về phương pháp luận`, `Về công cụ`, `Hướng tương lai`. Mỗi hướng là một mệnh lệnh ngắn, nối trực tiếp với `mục~\ref{subsec:dong_gop_mo_rong}`. Không viết lời hô hào.

## Bảng KL1 điền đề xuất

| Yếu tố | Nội dung đề xuất | Mức độ |
|---|---|---|
| Dữ liệu | Bộ MovieLens ml-25m công khai, đã nạp và lọc; ba cách chia đã sinh và có số người dùng được đánh giá đi kèm mỗi kết quả. | Cao |
| Kỹ năng kỹ thuật | PySpark, MapReduce Java, ALS, ItemKNN, SASRec + CE, Wilcoxon, Friedman và Nemenyi đã chạy; còn cần chuẩn hóa cách trình bày và kiểm tra độ ổn định nhiều seed. | Cao |
| Ngân sách | Máy cục bộ và phần mềm công khai đủ cho phạm vi đề cương; phép đo chi phí riêng đã ghi thời gian, RAM, VRAM và I/O đĩa nhưng không quy đổi thành tiền. | Cao |
| Thời gian | Kế hoạch đến `06/2027` khớp khung đã nộp; G1 và G2 vẫn có rủi ro vì mới dùng một seed và cần khóa cấu hình trước bảo vệ. | Trung bình |

Sau bảng, viết một đoạn ngắn nối ba yếu tố cao với bottleneck thời gian. Không dùng cụm `[Đã được cam kết cấp phép / Chưa xác nhận / Cần phương án dự phòng]` hay các placeholder khác của Base.

## Trạng thái và lỗi cần tránh

- Không viết `đề tài hoàn thiện tất cả`, `mọi yếu tố đều sẵn sàng`, `kết quả đã hội tụ`, `SOTA thắng cuộc`, `Nemenyi chưa chạy`, `serendipity chưa đo` nói chung.
- Không dùng số `0,2584`, `0,0474`, `158.688`, `6.219`, `96.003` dù slide cũ có. Dùng `0,2581`, `0,0469`, `158.626`, `6.214`, `95.977`.
- Không viết `ALS subsample 30k`, `2 baseline`, `3 seed`, `EASE`, `H100` trong Kết luận. Đây là nội dung slide cũ hoặc plan cũ, không phải trạng thái hiện tại.
- Không gọi `local[4]` là cụm phân tán. Không suy ra khả năng mở rộng từ xử lý `25.000.095` dòng.
- Không gộp chi phí CPU và chi phí GPU thành một bảng so sánh thứ hạng. Không dùng từ `tốt hơn` cho SASRec + CE khi tập đánh giá khác.
- Không lặp lại định nghĩa SLI, ba bước đọc kết quả, bốn nhóm rò rỉ hay toàn bộ bảng Chương 3. Kết luận chỉ nhắc tên tạo tác và một bằng chứng tiêu biểu.
- Không tự thêm ảnh chụp, sơ đồ hoặc bảng phụ lục. Báo cáo tham khảo có đúng một bảng trong Kết luận; giữ cấu trúc đó.

## Quy trình thực hiện

1. Sao chép nội dung khung từ `MauBaoCao_Latex_Base/ketluan.tex` sang Test nếu Test chưa có đủ khung. Không đổi lệnh mở đầu, nhãn và bộ đếm.
2. Xóa toàn bộ khối `\begin{huongdan}...\end{huongdan}` và bốn cụm `Nội dung của phần này`.
3. Viết mục `1` theo ba đoạn ngắn, nối Chương 1 → Chương 2 → Chương 3, rồi tối đa bốn nhóm số đã chốt.
4. Điền bảng KL1. Thêm câu dẫn trước bảng và `\FloatBarrier` sau bảng. Viết một đoạn sau bảng.
5. Viết mục `3` với ba hạn chế inline và câu chốt phạm vi tiểu luận.
6. Viết mục `4` với bài học phương pháp, bài học công cụ và ba hướng tương lai nối `mục~\ref{subsec:dong_gop_mo_rong}`.
7. Rà soát từng câu: chủ thể rõ, có tiền đề, không dùng từ khó hiểu hoặc tên tự đặt. Kiểm tra `seed 42`, `local[4]`, `1 seed`, CPU/GPU, Nemenyi, serendipity.
8. Compile Test. Mở PDF kiểm tra Kết luận nằm trong `1–2` trang, bảng KL1 không trôi qua mục khác, mục lục có `KẾT LUẬN`, không có `??`.
9. Chỉ copy sang Main sau khi user xác nhận.

## Kiểm tra sau khi viết

```powershell
Set-Location 'd:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test'
& 'C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\latexmk.exe' -xelatex -interaction=nonstopmode main.tex
Select-String -Path 'main.log' -Pattern '^! |Float too large|Overfull \\hbox|Overfull \\vbox|Underfull \\vbox|Output written on main.xdv' -Encoding UTF8
Select-String -Path 'main.toc' -Pattern 'KẾT LUẬN|Tóm tắt kết quả đạt được|Tự đánh giá tính khả thi|Những hạn chế|Bài học kinh nghiệm' -Encoding UTF8
Select-String -Path 'ketluan.aux' -Pattern '\?\?' -Encoding UTF8
git diff --check -- 'docs/Project/Main/report/Research_Methods/MauBaoCao_Latex_Test/ketluan.tex'
```

Tiêu chí nghiệm thu:

- `EXIT=0`, không có `^!`, không có `Float too large`, không có `Overfull/Underfull \vbox`, không có `??`.
- Kết luận có đúng bốn mục và một bảng `tab:kha_thi`; không còn `huongdan` hay `Nội dung của phần này`.
- Bảng KL1 có bốn dòng, ba cột, caption giữ nguyên; câu dẫn đứng trước, `\FloatBarrier` đứng sau.
- Độ dài `1–2` trang tính từ trang `KẾT LUẬN` đến hết tài liệu.
- Không có số stale, không có cụm bị cấm, không có tên tệp nội bộ trong thân báo cáo.
- `main.vt` không rỗng và không có tên viết tắt lặp do phần Kết luận thêm mới. Nếu Kết luận không định nghĩa viết tắt mới thì `main.vt` giữ nguyên như sau khi dịch Chương 3.
- `git diff --check` trả `DIFF=0`.
