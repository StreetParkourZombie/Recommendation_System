# Plan: Viết lại các phần trước Chương 1

Trạng thái: lập plan. Chưa triển khai sửa nội dung báo cáo.

## 1. Mục tiêu

Viết lại phần trước Chương 1 trong `docs/Project/Main/report/Research_Methods/MauBaoCao_Latex_Test` theo cách trình bày của bài mẫu `MAIVANTRONGNGHIA_MIT26206.pdf`, trang 3--7. Nội dung phải dùng số liệu hiện có của đề tài, không giữ placeholder, không thêm dữ liệu suy diễn.

Phạm vi nội dung gồm: lời cam đoan, lời cảm ơn, tóm tắt, danh mục từ viết tắt. Không viết lại thân báo cáo. Không chỉnh bìa.

## 2. Ranh giới cứng

- Chỉ sửa bản Test: `docs/Project/Main/report/Research_Methods/MauBaoCao_Latex_Test`.
- Không đụng trang bìa:
  - Không sửa `trangbia.docx`.
  - Không sửa `trangbia.pdf`.
  - Không đổi dòng `\includepdf[pages=-]{trangbia.pdf}` trong `main.tex`.
  - Không thay bìa LaTeX bằng `titlepage`.
  - Không chạy lại script Word COM hoặc PyMuPDF từng dùng để sửa bìa.
- Không commit.
- Không đổi cấu trúc, label, heading, thứ tự chương hiện có.
- `nhanxet.tex` giữ trống theo đúng mục đích trang nhận xét của giảng viên hướng dẫn.
- Không sửa tay `danhmuckyhieu.tex`; bảng từ viết tắt tạo tự động qua `\dstuvt`.

## 3. Nguồn đối chiếu

- `docs/About/Reseach_Method_Submission.md`: tên đề tài, tên học viên `Trần Khôi Nguyên`, `MSHV: MIT26004`, lớp `IT252STRM`; baseline `Random`, `MostPopular`, `ALS`, `ItemKNN cosine`, `SASRec kết hợp cross-entropy`.
- `docs/Project/Main/report/Research_Methods/References/MAIVANTRONGNGHIA_MIT26206.pdf`, trang 3--7: văn phong lời cam đoan, lời cảm ơn, tóm tắt, bảng từ viết tắt.
- `docs/Project/Main/Rules/Research Methods/report_writing_conventions.md`: conventions viết báo cáo.
- Các file hiện tại trong Test: `loicamdoan.tex`, `loicamon.tex`, `tomtat.tex`, `danhmuckyhieu.tex`, `main.vt`, `main.tex`.
- Slide `PPNCKH_DeCuong_15slides_Self-Adjustion.pptx` và artifact kết quả hiện có: đối chiếu số liệu khi cần.

Thông tin tác giả: `Trần Khôi Nguyên`, `MIT26004`, `IT252STRM`. Tên giảng viên hướng dẫn lấy thống nhất với bìa hiện tại: `TS. Trần Minh Thái`.

## 4. Cấu trúc giữ nguyên

Giữ thứ tự phần trước Chương 1 hiện có trong `main.tex`:

`nhanxet` → `loicamdoan` → `loicamon` → `tomtat` → danh mục từ viết tắt/danh mục bảng/danh mục hình/mục lục.

Giữ các lệnh điều khiển đã có: `\phantomsection`, `\addcontentsline{toc}{chapter}{...}`, `\chapter*{...}`, môi trường `spacing`. Chỉ thay nội dung nằm trong các môi trường đó.

## 5. Yêu cầu theo file

### `loicamdoan.tex`

Thay đoạn placeholder `Nội dung của phần này.` bằng lời cam đoan hoàn chỉnh, một hoặc hai đoạn liền mạch, ngôi thứ nhất, giống mẫu trang 3.

Nội dung bắt buộc:

- Học viên `Trần Khôi Nguyên`, `MSHV MIT26004`, lớp `IT252STRM`, chịu trách nhiệm về báo cáo dưới hướng dẫn của `TS. Trần Minh Thái`.
- Cam đoan trích dẫn theo chuẩn IEEE mọi ý tưởng, kết quả, dữ liệu, kết luận không phải của mình.
- Cam đoan dùng dữ liệu MovieLens 25M/GroupLens đúng điều kiện bản quyền và ghi nguồn.
- Cam đoan mọi con số trong báo cáo truy được về artifact thực nghiệm hiện có.
- Cam đoan trình bày thẳng kết quả ban đầu/âm nếu có; không phóng đại kết quả.
- Dòng nơi và tháng/năm theo mẫu. Không tự ghi ngày cụ thể nếu nguồn không có.

Không dùng gạch đầu dòng, không thêm trích dẫn BibTeX trong lời cam đoan.

### `loicamon.tex`

Thay placeholder bằng lời cảm ơn ngắn, khoảng 3 đoạn, giống mẫu trang 4.

Nội dung bắt buộc:

- Cảm ơn `TS. Trần Minh Thái` và môn Research Methods vì hướng dẫn, nhận xét, định hướng phương pháp.
- Cảm ơn GroupLens/MovieLens vì bộ dữ liệu và giấy phép sử dụng; cảm ơn cộng đồng học thuật vì các nguồn tham khảo được trích dẫn trong báo cáo.
- Cảm ơn bạn cùng lớp/`IT252STRM` vì trao đổi, phản biện trong quá trình làm đề tài.
- Có thể nhắc Spark, HDFS, PySpark, MongoDB như công cụ hỗ trợ; không viết như thể công cụ là người được cảm ơn.

Không thêm các đoạn cảm ơn dài, không liệt kê người không có trong nguồn.

### `tomtat.tex`

Xóa hoàn toàn khối `huongdan` và placeholder `Nội dung của phần này.`. Thay bằng tóm tắt 250--300 từ, một hoặc hai đoạn liền mạch, giống mẫu trang 5.

Cấu trúc bắt buộc, đi theo trình tự:

1. Bối cảnh và vấn đề: hệ thống gợi ý, rò rỉ dữ liệu, thiên lệch phổ biến, động lực kiểm toán chiến lược chia tập.
2. Mục tiêu và câu hỏi nghiên cứu: phân tích rò rỉ, thiên lệch, đánh giá tác động của chiến lược chia tập.
3. Phương pháp và phạm vi: MovieLens 25M, Spark/HDFS/PySpark/MongoDB, baseline và cấu hình thử nghiệm, `LOO`, `NDCG@10`, `seed 42`, `local[4]`.
4. Kết quả: dùng số liệu đã xác minh, nêu rõ kết quả dương và âm.
5. Đóng góp: giao thức kiểm toán chiến lược chia tập, chỉ số/shortlist cho phép so sánh leakage và popularity bias, hướng mở rộng.

Quy tắc:

- Không dùng trích dẫn tài liệu trong tóm tắt.
- Không dùng gạch đầu dòng.
- Không viết "kết quả dự kiến"; đây là tóm tắt kết quả đã có.
- Giữ các `\ref` tới mục hiện có nếu cần; kiểm tra không có undefined reference sau biên dịch.
- Không thêm nhãn/label mới chỉ để phục vụ tóm tắt.

### `main.vt`

Chuẩn hóa danh mục từ viết tắt dùng bởi `\dstuvt`.

- Giữ các định nghĩa `\tvt{...}{...}` hiện có còn đúng.
- Bổ sung định nghĩa cho thuật ngữ xuất hiện trong phần trước Chương 1 và toàn báo cáo nếu đang thiếu; mỗi thuật ngữ một định nghĩa, không trùng lặp.
- Phần giải thích viết tiếng Việt, rõ nghĩa, khớp cách dùng trong báo cáo.
- Không đưa vào từ viết tắt không xuất hiện trong nội dung.
- Không xóa định nghĩa đang được chương khác dùng.
- Nếu `\dstuvt` không tự sắp xếp, sắp xếp mục theo bảng chữ cái để khớp mẫu trang 6--7.

Không chỉnh nội dung bảng trong `danhmuckyhieu.tex`.

## 6. Số liệu: danh sách được phép dùng

Chỉ dùng giá trị đã đối chiếu trong artifact/slide. Giữ nguyên chữ số và dấu phẩy thập phân.

- Tập dữ liệu MovieLens 25M: `25.000.095`, `162.541`, `59.047`.
- Khoảng thời gian: `1995-01-09` đến `2019-11-21`.
- Ba tỷ lệ/giá trị kiểm toán: `98,9158%`, `0%`, `99,9988%`.
- Bộ giá trị `25,5 / 1,65 / 15,4`; ngưỡng `1,2`.
- Bộ giá trị `0,2581 / 0,1332 / 0,0469`.
- `CD = 0,0663`.
- Tên baseline chuẩn: `Random`, `MostPopular`, `ALS`, `ItemKNN`, `SASRec + CE`.
- Cấu hình/đo lường chuẩn: `CPU`, `GPU`, `VRAM`, `seed 42`, `local[4]`, `NDCG@10`, `LOO`.

Nếu cần con số ngoài danh sách này, dừng và hỏi; không tự suy.

## 7. Số liệu/ cách nói cấm dùng

Không dùng các giá trị cũ sau: `0,2584`, `0,1364`, `0,0474`, `158.688`, `6.219`, `96.003`, `0,0163`, `0,0188`, `0,0067`, `96,1%`, `0,2556`, `0,0467`.

Không dùng các cách nói cũ/sai:

- `3 seed`, `3+ seed`.
- `Không dùng GPU`.
- `Bộ nhớ chưa đo` nói chung.
- "kết quả dự kiến", "sẽ đạt được", "dự kiến đóng góp" trong tóm tắt.

## 8. Không làm lại

Các hướng từng gây lỗi và bị rollback, không dùng lại:

- Đổi `\includepdf[pages=-]{trangbia.pdf}` thành `titlepage` LaTeX.
- Mở `trangbia.docx` bằng Word COM để sửa rồi export PDF.
- Dùng PyMuPDF redaction trên `trangbia.pdf`.
- Ghi đè thủ công các ký tự tiếng Việt trên bìa; lần trước tạo chuỗi `Đ` lặp và làm hỏng PDF.

Nếu bìa có vấn đề, báo lại; không tự sửa.

## 9. Luồng triển khai sau khi plan được duyệt

1. Làm việc trong `docs/Project/Main/report/Research_Methods/MauBaoCao_Latex_Test`.
2. Sửa lần lượt: `loicamdoan.tex`, `loicamon.tex`, `tomtat.tex`, `main.vt`.
3. Giữ nguyên `main.tex`, `nhanxet.tex`, `danhmuckyhieu.tex`, `trangbia.docx`, `trangbia.pdf`.
4. Biên dịch tuần tự một lần bằng MiKTeX:

   ```powershell
   latexmk -xelatex -interaction=nonstopmode main.tex
   ```

5. Kiểm tra log: không có undefined reference, undefined citation do phần trước Chương 1 gây ra; không có lỗi LaTeX mới.
6. Kiểm tra PDF: các trang trước Chương 1 có đủ `LỜI CAM ĐOAN`, `LỜI CẢM ƠN`, `TÓM TẮT`, `DANH MỤC TỪ VIẾT TẮT`; không còn `Nội dung của phần này.` hay khối hướng dẫn hiển thị.
7. Kiểm tra bảng từ viết tắt: có nội dung, không lỗi ký tự, không dòng trống do thiếu định nghĩa.
8. Chạy `git diff --check` cho các file đã sửa.
9. Không commit; báo danh sách file đã đổi để người dùng tự review.

## 10. Tiêu chí nghiệm thu

- Bìa không đổi nội dung, không phát sinh diff trên `trangbia.docx`/`trangbia.pdf`.
- Thân báo cáo, label, heading, thứ tự chương không đổi.
- Phần trước Chương 1 có nội dung thật, văn phong bám sát bài mẫu, không placeholder.
- Tóm tắt dùng số liệu whitelist, tuyệt đối không dùng blacklist.
- `nhanxet.tex` vẫn trống.
- `danhmuckyhieu.tex` vẫn điều khiển bởi `\dstuvt`.
- Biên dịch PDF thành công; phần trước Chương 1 hiển thị đúng trong mục lục.

Ghi chú: file `.aux`, `.toc`, `.lot`, `.lof`, `.out`, `.log` có thể đổi sau biên dịch; đây là artifact sinh ra, không tính là nội dung viết lại.
