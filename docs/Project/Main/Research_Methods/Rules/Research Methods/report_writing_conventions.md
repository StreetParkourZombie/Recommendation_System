# Quy tắc trình bày báo cáo

Áp dụng cho báo cáo LaTeX trong `docs/Project/Main/report/Research_Methods`.

## 1. Ngôn ngữ

- Viết tiếng Việt tự nhiên, dễ hiểu, gần với slide đã thuyết trình.
- Câu ngắn trước, thuật ngữ sau. Giải thích viết tắt tại lần dùng đầu.
- Dùng `hệ thống gợi ý phim`, `cách chia tập`, `bảng kiểm SLI`.
- Tránh dùng `recsys`, `split`, `validity` khi chưa cần thuật ngữ chuyên môn.
- Không dùng từ academic suông, không viết để gây ấn tượng. Mỗi khái niệm phải gắn với việc làm cụ thể trong đề tài.
- Không viết khái niệm chung khi yêu cầu ghi đầu ra. Đầu ra phải là tên file, bảng, log, câu hỏi, hoặc con số cụ thể.

## 2. Cấu trúc và nhãn

- Giữ nguyên nhãn đã có khi chỉnh nội dung:
  - `ch:chuong1`
  - `sec:tri_thuc`, `subsec:dikw`, `subsec:tu_duy`
  - `sec:quy_trinh_mo_hinh`, `subsec:quy_trinh`, `subsec:so_sanh_mo_hinh`
  - `fig:quy_trinh_nc`
  - `tab:tu_duy`, `tab:quy_trinh_anh_xa`, `tab:mo_hinh_nc`
  - `sec:dao_duc`, `subsec:dao_van`, `subsec:dao_duc_du_lieu`
  - `sec:tong_ket_c1`
- Không đổi nhãn khi chỉ đổi câu chữ hoặc thứ tự float.
- Mọi `\ref{...}` phải có `\label{...}` tương ứng.
- Mọi `\cite{...}` phải có khóa trong `tailieuthamkhao.bib`.

## 3. Bảng, hình và tham chiếu chéo

- Câu dẫn phải đứng ngay trước bảng hoặc hình được dẫn.
- Không viết `Bảng~\ref{...}` ở đoạn trước khi bảng chưa xuất hiện.
- Không viết `Hình~\ref{...}` ở đoạn trước khi hình chưa xuất hiện nếu làm người đọc phải tìm ngược.
- Kiểm tra thứ tự trên PDF đã compile, không chỉ kiểm tra trong `.tex`.

### Quy tắc riêng cho sơ đồ 7 bước và bảng ánh xạ

Thứ tự bắt buộc:

1. Câu mở đầu chỉ nhắc `Hình~\ref{fig:quy_trinh_nc}`.
2. `\begin{figure}` chứa `fig:quy_trinh_nc`.
3. `\FloatBarrier`.
4. Câu dẫn `Bảng~\ref{tab:quy_trinh_anh_xa}`.
5. `\begin{table}` chứa `tab:quy_trinh_anh_xa`.
6. `\FloatBarrier`.
7. Đoạn phân tích bước dễ sai.

Lý do: giữ Hình 1.1 trước, Bảng 1.2 sau; tránh câu dẫn bảng đứng ở trang trước khi bảng nằm ở trang sau.

### Chống float trôi

- `main.tex` đã nạp `placeins`; dùng `\FloatBarrier`.
- Không dùng `[H]` khi chưa nạp gói `float`.
- Nếu bảng hoặc hình vẫn trôi qua mục khác, sửa thứ tự nguồn rồi dùng `\FloatBarrier`.
- Bảng có đoạn văn ngay sau thì phải chèn `\FloatBarrier` ngay sau `\end{table}`. Không có barrier, đoạn "sau bảng" bị in ở trang trước và bảng nhảy sang trang sau; người đọc thấy đoạn tóm tắt đứng trước bảng. Kiểm bằng `pdftotext -layout` trên PDF: số trang và dòng `Bảng X.Y` phải nằm trước đoạn tóm tắt.
- Không đổi cấu trúc tài liệu chỉ để ép float khi rearrange đủ.
- Bảng cao gần bằng trang (bảng W5H2, ma trận tổng hợp) phải dùng `longtable`, không dùng `table` + `tabularx`. `table` là float một khối, cao quá trang thì LaTeX không cắt được, chỉ in cảnh báo `Float too large for page` rồi đẩy bảng tràn ra ngoài lề dưới và mất nội dung. `longtable` cắt trang được và tự lặp lại dòng tiêu đề qua `\endfirsthead` / `\endhead`.
- Dựng `longtable` theo mẫu: `\begingroup`, `\renewcommand{\arraystretch}{...}`, `\fontsize{...}{...}\selectfont`, `\setlength{\tabcolsep}{4pt}`, `\begin{longtable}{...}`, `\caption{...}\label{...}\\`, `\hline` + dòng tiêu đề, `\endfirsthead`, phần tiêu đề lặp với `\multicolumn{...}{\textit{Bảng \thetable{} (tiếp theo)}}`, `\endhead`, `\hline\endfoot`, `\hline\endlastfoot`, các dòng dữ liệu, `\end{longtable}`, `\endgroup`.
- `longtable` không phải float nên **không** đặt trong `table`; `\FloatBarrier` sau `\end{longtable}` vẫn hợp lệ để chặn các float khác trôi qua.
- Cột cuối dùng `p{\dimexpr\textwidth-<tổng cột cố định>-6\tabcolsep-4\arrayrulewidth\relax}` thay cho `X`, vì `X` chỉ có trong `tabularx`.
- Bảng phải vừa đúng một trang. Nếu tràn sang trang thứ hai chỉ vì vài dòng: giảm `\arraystretch` về `1.15`, `\fontsize` về `11pt`/`12.5pt`, giữ `\tabcolsep` `4pt`. Nếu vẫn tràn, chèn `\clearpage` ngay trước `\begingroup` để bảng bắt đầu ở đầu trang.
- Sau khi đổi bảng sang `longtable`, đếm lại trang chương: bảng gọn hơn có thể làm chương tụt dưới ngưỡng 10 trang.

## 4. Số liệu và trạng thái

Chỉ dùng số liệu đã kiểm chứng trong đề tài. Không ghi lại các giá trị stale sau:

- `0,2584`, `0,1364`, `0,0474`
- `158.688`, `6.219`, `96.003`
- `0,0163`, `0,0188`, `0,0067`
- `3+ seed`
- `9 bài CORE A*/A`
- `14 bài`
- `Không dùng GPU`
- `Bộ nhớ chưa đo` nói chung

### Độ dài chương

- Chương 2 của bản Test phải đạt `10–15` trang, không tính ảnh chụp màn hình.
- Cách đếm: lấy trang bắt đầu chương và trang bắt đầu chương sau trong `main.toc`; nếu chương cuối thì lấy trang bắt đầu phần tiếp theo. Hiện Chương 2 bắt đầu trang `8`, Chương 3 bắt đầu trang `18`, vậy Chương 2 dài `10` trang.
- Ảnh placeholder `tikzpicture` không được tính là ảnh chụp minh chứng. Không thêm đoạn chỉ để đạt số trang.

### Vị trí đoạn văn quanh bảng

- Phần mô tả dữ liệu, hạ tầng và quy mô đặt **trước** bảng. Bảng chỉ tóm tắt, không phải nơi duy nhất chứa thông tin.
- Sau bảng chỉ giữ **một** đoạn khoảng 100 từ, nối các dòng trong bảng và nêu điều bảng chưa nói. Không dồn ba bốn đoạn dài sau bảng.
- Các đoạn giải thích khái niệm (nhóm rò rỉ, hai phép đo, định nghĩa chỉ số) chuyển xuống mục con phù hợp, không nhét hết vào mục tổng quan.
- Đoạn dài quá 120 từ thì tách theo ý, không cắt giữa câu.

### Mục có bảng W5H2

- Cấu trúc theo mẫu Base: một đoạn dẫn, bảng, `\FloatBarrier`, một đoạn ngắn sau bảng. Không viết chuỗi đoạn văn dài trước bảng.
- Bảng là nơi trả lời từng chiều. Mỗi ô "Phân tích chi tiết" phải hai đến ba câu và có số liệu định lượng, đúng yêu cầu của mẫu Base; không đặt một câu chung rồi dồn số liệu sang đoạn văn.
- Chiều WHY phải chỉ nguyên nhân gốc rễ, không dừng ở triệu chứng "điểm tăng".
- Đoạn dẫn chỉ nêu khung là gì, dùng trước khi đọc điểm, và câu dẫn vào bảng. Đoạn sau bảng nối bốn nhóm rò rỉ của Chương 1 thành bốn câu hỏi kiểm, nêu hệ quả cách đọc điểm, và nối sang chương sau.
- Không đặt hai phép đo, chỉ số rò rỉ, hay danh sách chỉ số chưa đo thành đoạn văn riêng trong mục này; các chi tiết đó nằm trong ô bảng hoặc ở mục phát biểu vấn đề.
- Không lặp câu dẫn kiểu `Bảng~\ref{...} ghi bảy chiều và số liệu tương ứng` sau khi đoạn dẫn đã nói cùng ý.

### Mục phát biểu vấn đề (`subsec:problem_statement`)

- Viết **một đoạn duy nhất**, không chia nhiều đoạn và không mở bằng câu mô tả cách viết. Câu mở kiểu "Phát biểu vấn đề được giữ ở năm phần" là lời dẫn của người soạn, không phải nội dung báo cáo.
- Đoạn phải lần lượt trả lời sáu vế: bối cảnh và quy mô, vấn đề cụ thể, hậu quả đo được kèm con số, giải pháp hiện tại cùng con số hạn chế, khoảng trống, đề xuất.
- Mọi số trong đoạn lấy lại từ `2.1.1` hoặc `2.1.2`, kèm tên chỉ số. Không thêm số mới.
- Không lặp lại nội dung bảng W5H2; không nhắc `Nemenyi`, `serendipity`, Latency P99, FLOP như đã có kết quả.
- Không dùng mẫu `[Tên doanh nghiệp], một [loại hình]...` khi đề tài không có doanh nghiệp nội bộ.
- Khi nêu hậu quả, giữ đủ ba mốc của phép đo chất lượng: `0,2581` ở chia ngẫu nhiên, `0,1332` ở chia theo thời gian toàn cục, `0,0469` ở cách để lại tương tác mới nhất. Chỉ nêu hai mốc đầu và cuối là bỏ mất mốc giữa.
- Không tự tách "phép đo chất lượng chính thức" và "phép đo chi phí riêng" thành hai câu riêng trong đoạn này nếu chúng không phục vụ vế khoảng trống; chi tiết hai phép đo thuộc `2.1.2` và Chương 3.
Giữ các giới hạn sau:

- `seed 42`
- `local[4]`
- `1 seed`
- Chưa chạy Nemenyi thì viết `chưa chạy Nemenyi`, không viết như kết quả.
- Phép đo chi phí riêng đã ghi thời gian chạy, RAM, VRAM và I/O đĩa. Khi nhắc đến nhóm số này, ghi rõ giao thức và giới hạn đo bằng lời, không dán định danh nội bộ hay đường dẫn tệp log.
- Chỉ số chưa có log thì viết đúng tên chỉ số đó là `chưa đo`, không nói chung cả nhóm. Ví dụ: `chưa có trace bộ nhớ liên tục`, `chưa đo Latency P99`, `chưa đo FLOP`.
- Với `serendipity`, phân biệt hai định nghĩa. Định nghĩa hẹp của đề tài (novelty TB của item vừa top-K vừa relevant, `reports/serendipity@10.json`) đã đo; định nghĩa đầy đủ của bài giảng cần model nguyên thuỷ làm mốc thì **chưa đo**. Không viết chung "`serendipity` chưa đo" khi trích định nghĩa hẹp.
- Friedman và Nemenyi đã chạy 2026-12-01 (`reports/nemenyi_posthoc.json`). Khi nhắc đến Nemenyi, ghi CD = 0,0663 hạng TB và kết luận đúng: Random khác có nghĩa với ba mô hình kia, ba mô hình không khác có nghĩa.
- Không gộp kết quả chất lượng chính thức với phép đo chi phí riêng. Hai nhóm này khác mục đích, khác cài đặt và khác phần cứng.
- Khi slide và log địa phương mâu thuẫn, dùng artifact hoặc log mới nhất làm nguồn chốt. Slide cũ chỉ dùng để đối chiếu nhịp diễn đạt.

### Phạm vi dữ liệu và cách gọi tên

- Không nêu bộ dữ liệu ngoài phạm vi. Không đưa bộ dữ liệu khác (ví dụ Amazon Reviews, `All_Beauty`) vào phần bối cảnh nếu đề tài không dùng. Lý do chọn dữ liệu phải tự đứng được bằng chính dữ liệu đang dùng.
- Số nhóm rò rỉ phải khớp giữa các chương. Chương 1 nêu bốn nhóm; mọi chương sau phải nêu đủ bốn nhóm với cùng cách gọi tên: rò rỉ do tiền xử lý, rò rỉ theo thời gian, rò rỉ do cùng một người dùng xuất hiện ở cả hai tập, rò rỉ do cùng một nhóm người dùng được chia lệch. Không rút gọn còn ba, không đổi tên nhóm.
- Không dùng `canonical` trong văn phong giải thích. Viết `phép đo chất lượng`, `kết quả chất lượng chính thức`, hoặc `bộ kết quả dùng để so sánh`.
- Không để lộ định danh nội bộ máy sinh. Không đưa `benchmark_id`, đường dẫn tệp log/JSON, hoặc chuỗi `snake_case` dài vào thân báo cáo. Chỉ giữ thông tin người đọc cần: phép đo nào, giao thức nào, giới hạn nào, số nào.

## 5. Trích dẫn

- Dùng chuẩn IEEE số trong ngoặc vuông.
- Giữ `\bibliographystyle{ieeetr}`.
- Đặt `\cite{...}` ngay câu có ý hoặc số mượn.
- Không dồn trích dẫn vào cuối đoạn.
- Với đề tài này, chỉ dùng nguồn đã kiểm chứng trong kho tài liệu địa phương.
- Không thêm nguồn bên ngoài khi chưa được yêu cầu.

## 6. Quy trình chỉnh sửa

- Chỉnh bản Test trước: `MauBaoCao_Latex_Test`.
- Base và Main giữ nguyên cho đến khi Test kiểm tra xong.
- Không sửa Chương 2/3 khi yêu cầu chỉ nhắm Chương 1.

Sau mỗi lần sửa:

1. Kiểm tra placeholder, instruction text, stale values.
2. Kiểm tra nhãn, `\ref{}`, `\cite{}`.
3. Compile:

   ```powershell
   cd "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test"
   & "C:\Users\PC\AppData\Local\Programs\MiKTeX\miktex\bin\x64\latexmk.exe" -xelatex -interaction=nonstopmode main.tex
   ```

4. Mở PDF, kiểm tra vị trí bảng/hình và thứ tự câu dẫn.
5. Chỉ sao chép sang bản chính sau khi tất cả kiểm tra đạt.

## 7. Nhịp câu và giọng văn

Mục tiêu: câu chảy tự nhiên nhưng vẫn chặt. Đọc lên thấy như người viết đang giải thích, không phải đang tụng văn mẫu.

### Độ dài câu

- Câu trung bình 20–35 tiếng. Câu quá 50 tiếng thì tách.
- Trong một đoạn nên có câu ngắn và câu dài xen nhau. Ba câu dài liên tiếp làm người đọc mệt.
- Câu ngắn dùng để chốt ý: "Quy luật nằm ở cách chia tập." Câu dài dùng để giải thích nhân quả.
- Không mở đầu quá nhiều câu bằng "Vì vậy", "Do đó", "Tuy nhiên". Nếu ba câu liên tiếp cùng mở đầu như vậy thì đổi cấu trúc.

### Trật tự thông tin trong câu

- Đặt cái dễ hiểu trước, cái mới sau. Người đọc bám vào phần đầu câu để hiểu phần sau.
- Hạn chế danh từ hóa. Viết "khi đổi cách chia tập thì điểm đổi" thay vì "việc thay đổi cách chia tập dẫn đến sự biến đổi của điểm số".
- Chủ thể hành động phải rõ. Tránh câu bị động không cần thiết: "điểm được đọc" thành "người đọc đọc điểm" hoặc "ta đọc điểm".
- Câu so sánh phải đủ hai vế. Không viết "điểm cao hơn" mà bỏ mất "cao hơn cái gì, trong điều kiện nào".

### Vế song song

- Khi liệt kê ba ý, giữ cùng cấu trúc ngữ pháp ở cả ba vế.
- Ví dụ đúng: "tri thức định hướng câu hỏi, quy trình kiểm chứng câu trả lời, đạo đức giữ cho cách trình bày trung thực".
- Ví dụ sai: "tri thức giúp đặt câu hỏi, quy trình giúp kiểm chứng, và đạo đức giúp công bố kết quả không làm sai lệch người đọc" — vế thứ ba dài đột ngột và lặp "giúp".

### Từ nối và từ đệm

- Bỏ những từ không mang thông tin: "thì", "mà", "rằng", "việc", "các", "những" khi không cần.
- Bỏ "vô cùng", "hết sức", "cực kỳ", "rất" trước tính từ kỹ thuật. Con số tự nói mức độ.
- Bỏ "có thể thấy rằng", "như chúng ta đã biết", "điều này cho thấy rằng" ở đầu câu.
- Giữ "tuy nhiên", "vì thế", "ngược lại" khi thật sự có tương phản hoặc nhân quả.

### Giọng

- Giọng chủ động, nói thẳng việc đề tài làm.
- Không hô hào: bỏ "hết sức quan trọng", "không thể phủ nhận", "vô cùng cần thiết".
- Không tự khen: bỏ "đóng góp to lớn", "cách tiếp cận tiên tiến". Nêu việc làm rồi để số liệu chứng minh.
- Được dùng "đề tài" và "mình" khi giải thích lựa chọn. Không dùng "tác giả" để nói về chính mình.
- Câu thừa nhận giới hạn viết gọn, không rào đón. Viết đúng trạng thái từng phép đo: `đã đo RAM tại ranh giới phase`, `chưa có trace bộ nhớ liên tục`. Không viết gộp `bộ nhớ chưa đo` khi artifact đã có số RAM hoặc VRAM.
- Khi đoạn văn giải thích chỉ số do đề tài đề xuất (ví dụ SLI), ghi rõ ba thành phần trong cùng đoạn: nguồn tạo tác (`do đề tài đề xuất`, không gán cho bài báo), công thức hoặc cách tính bằng lời, và điều kiện hoặc ngưỡng đọc kết quả. Ngưỡng do đề tài chọn từ số liệu nội bộ phải ghi `ngưỡng nội bộ`, không gọi `ngưỡng chuẩn công bố`.
- Câu giải thích ba trục tìm kiếm phải nêu luật kết hợp: OR trong cùng trục, AND giữa các trục, kèm lý do tránh kết quả ngoài đề tài. Không chỉ ghi tên ba trục rồi để người đọc tự suy luận.
- Đoạn mô tả luồng lọc tài liệu phải phân biệt `số tệp tải về`, `số bài giữ lại`, `số tài liệu dữ liệu`, `phạm vi tổng quan của đề tài`. Không gọi luồng lọc nội bộ là `kết quả tìm kiếm toàn diện`.
- Đoạn nối sau bảng tổng hợp phải nêu cột nào xác định Known, cột nào xác định Critical Gap, và vì sao Proposed là quy trình đề xuất, không phải phát hiện mới. Không chèn đoạn nối trùng lặp với đoạn ngay trước hoặc ngay sau.
- Không đưa cú pháp nguồn LaTeX vào câu văn. Không viết `\textbackslash cite`, `\bibliographystyle{ieeetr}`, lệnh LaTeX hay tên lệnh trong ngoặc `\texttt{}` khi đang giải thích kết quả. Viết `trích dẫn`, `danh mục tài liệu tham khảo`, `chuẩn IEEE` bằng từ ngữ tự nhiên.
- Không kể lể cấu trúc tệp của dự án trong thân báo cáo. Cấm các cụm `được lưu trong thư mục`, `cùng chương này`, `trong repo`, `chưa có ảnh trong repo`, `file`, `script`, `artifact`, `dán vào Notepad`, `Quick Copy`. Với ảnh minh chứng, chỉ mô tả nội dung nhìn thấy và nói `ảnh chụp` hoặc `ảnh minh chứng`.
- Không dùng cụm "không phải khung minh họa dựng sẵn", "khẳng định đã tra cứu" hay các câu tự bào chữa về nguồn ảnh. Nếu ảnh chưa có thì ghi gọn trong caption: `ảnh minh chứng đang chờ bổ sung`.

## 8. Đoạn giới thiệu chương và mở đầu mục

Đoạn giới thiệu có nhiệm vụ dẫn đường, không phải trình bày nội dung. Vì vậy nó phải ngắn và không được dội chi tiết.

### Được đưa vào

- Vấn đề khiến chương này cần thiết, viết bằng một tình huống cụ thể.
- Câu hỏi mà từng mục sẽ trả lời.
- Mạch nối giữa các mục.
- Kết quả người đọc nắm được sau chương.

### Không đưa vào

- Con số chi tiết, tên bảng, tên hình. Những thứ này để cho phần thân.
- Định nghĩa khái niệm. Định nghĩa phải nằm ở mục tương ứng.
- Danh sách viết tắt.
- Kết quả nghiên cứu hoặc kết luận thay cho phần tổng kết.

### Cách viết từng phần

- Mở bài: nêu tình huống làm người đọc thấy cần đọc tiếp. Một tình huống, không ba.
- Phần giữa: nói mỗi mục trả lời câu hỏi nào. Dùng đúng một câu cho mỗi mục.
- Kết đoạn: nói người đọc nắm được gì. Đếm được bằng số: hai điều, ba điều.

### Mẫu câu nên tránh và nên dùng

| Tránh | Dùng |
|---|---|
| "Chương gồm ba phần. Mục 1.1 trình bày A. Mục 1.2 trình bày B. Mục 1.3 trình bày C." | "Mục 1.1 hỏi ... Mục 1.2 hỏi ... Mục 1.3 hỏi ..." |
| "Ba phần nối nhau: A giúp B, B giúp C, C giúp D." | "Ba phần gắn thành một mạch: A định hướng, B kiểm chứng, C giữ trung thực." |
| "phân biệt được dữ liệu, thông tin, tri thức và trí tuệ bằng chính dữ liệu MovieLens 25M có 25.000.095 dòng" | "phân biệt được bốn cấp của tri thức qua một ví dụ cụ thể" |
| "đạo đức giúp công bố kết quả không làm sai lệch người đọc" | "đạo đức giữ cho cách trình bày trung thực với người đọc" |

Lý do cho hai dòng cuối: đoạn giới thiệu chỉ cần chỉ ra sẽ học gì. Con số `25.000.095` thuộc Mục 1.1.1, đặt ở đây làm loãng lời dẫn và khiến người đọc tưởng đó là nội dung chính của chương.

## 9. Bảng kiểm trước khi nộp

Chạy lần lượt, đánh dấu từng dòng khi đã kiểm.

### Nội dung

- [ ] Mỗi đoạn có một ý chính, không nhồi hai ý trái nhau vào cùng đoạn.
- [ ] Không còn câu quá 50 tiếng mà chưa tách.
- [ ] Không còn ba câu liên tiếp mở đầu giống nhau.
- [ ] Mọi viết tắt được giải thích tại lần dùng đầu.
- [ ] Không có cụm Việt hóa quá mức liệt kê ở mục 10, trừ chỗ được dùng làm giải thích có chủ đích.
- [ ] Tên mô hình, cách chia, phép thử và phần cứng trong thân bài khớp với tên trong bảng kết quả.
- [ ] Đoạn giới thiệu chương không chứa con số chi tiết hoặc định nghĩa.

### Kỹ thuật

- [ ] `\ref{}` đều có `\label{}` tương ứng.
- [ ] `\cite{}` đều có khóa trong `tailieuthamkhao.bib`.
- [ ] Không có `[?]` trong phạm vi đã sửa.
- [ ] Câu dẫn `Bảng~\ref{}` và `Hình~\ref{}` đứng ngay trước float tương ứng.
- [ ] Thứ tự float trên PDF khớp với ý định trong `.tex`.

### Trạng thái

- [ ] Không có số liệu stale trong danh sách Mục 4.
- [ ] `seed 42`, `local[4]`, `1 seed` giữ đúng.
- [ ] Phép đo chưa có log được ghi đúng tên, không ghi như kết quả.
- [ ] Phép đo chi phí riêng được tách khỏi kết quả chất lượng; artifact và giới hạn đo được nêu rõ.

### Phạm vi

- [ ] Chỉ sửa file trong `MauBaoCao_Latex_Test`.
- [ ] Base và Main không bị đụng.
- [ ] Không sửa chương khác ngoài yêu cầu.

## 10. Thuật ngữ nhất quán

Một khái niệm chỉ mang một tên trong toàn báo cáo. Nếu chỗ đầu gọi "tập huấn luyện" mà chỗ sau gọi `train` thì người đọc phải tự đoán hai chỗ nói cùng một thứ.

### Cặp từ đã chốt

| Không dùng | Dùng |
|---|---|
| `train`, `training set` | `tập huấn luyện` |
| `test`, `test set` | `tập kiểm tra` |
| `split`, `data split` | `cách chia tập` |
| `fit`, `transform` | `tính tham số`, `áp dụng sang` |
| `public data` | `bộ dữ liệu công khai` |
| `validity` | `độ hiệu lực của phép đo` |
| `pipeline` | `quy trình xử lý` |
| `recsys`, `RecSys` | `hệ thống gợi ý` |
| `seed` | giữ `seed`, giải thích một lần là hạt giống ngẫu nhiên |
| `sàn`, `tầng kinh điển`, `đối chuẩn mô hình chuỗi` | `baseline`, `mô hình lọc cộng tác kinh điển`, `mô hình tham chiếu SOTA` |
| `mô hình phổ biến nhất`, `mô hình ngẫu nhiên`, `phân tích ma trận thưa`, `láng giềng mục tương tự` | `MostPopular`, `Random`, `ALS`, `ItemKNN` |
| `bộ xử lý trung tâm`, `thiết bị tăng tốc`, `bộ nhớ đồ họa` | `CPU`, `GPU`, `VRAM` |
| `cấu hình xử lý cục bộ bốn luồng`, `mười kết quả đầu tiên` | `Spark local[4]`, `top-10` |
| `kiểm định hậu định`, `khoảng cách tới nghĩa`, `khác có nghĩa` | `kiểm định hậu kiểm Nemenyi`, `khác biệt tới hạn CD`, `khác biệt có ý nghĩa thống kê` |
| `t/g/c` | `R/T/LOO`, có giải thích tương ứng Random / Temporal / Leave-One-Out |

### Tránh Việt hóa quá mức

- Giữ tên riêng, tên mô hình, tên chỉ số và tên phần cứng nếu đó là tên xuất hiện trong bảng kết quả, slide hoặc định danh chuẩn của ngành: `MostPopular`, `Random`, `ALS`, `ItemKNN`, `SASRec + CE`, `NDCG@10`, `MRR`, `Coverage`, `Diversity`, `CPU`, `GPU`, `VRAM`, `RAM max`, `local[4]`, `seed 42`.
- Không thay tên chuẩn bằng cụm thuần Việt dễ hiểu nhưng làm người đọc không đối chiếu được với bảng. Sai: `mô hình phổ biến nhất`, `bộ xử lý trung tâm`, `thiết bị tăng tốc`, `bộ nhớ đồ họa`. Đúng: `MostPopular`, `CPU`, `GPU`, `VRAM`.
- Cụm chuyên môn chỉ dịch khi có tên liệu hoặc định nghĩa rõ. Ví dụ dùng `mô hình lọc cộng tác kinh điển` cho nhóm ALS và ItemKNN; dùng `mô hình tuần tự` cho SASRec; không dùng `sàn`, `tầng kinh điển`, `đối chuẩn mô hình chuỗi`.
- Phép thử thống kê giữ tên phép thử: `Wilcoxon`, `Friedman`, `Nemenyi`, `CD`. Không dùng `kiểm định hậu định`, `khoảng cách tới nghĩa`, `khác có nghĩa`.
- Khi rút gọn trong bảng, câu dẫn ngay trước bảng phải giải thích ký hiệu. `R/T/LOO` phải được giải thích là Random / Temporal / Leave-One-Out trước khi dùng trong tiêu đề cột.
- Một cụm bị coi là Việt hóa quá mức nếu người đọc phải đoán nó ứng với tên mô hình, chỉ số, cách chia, phép thử hoặc thiết bị nào. Khi nghi ngờ, ghi tên chuẩn kèm giải thích ngắn thay vì tự đặt tên mới.

Ngoại lệ: giữ nguyên tên trường dữ liệu và tên riêng trong `\texttt{}` như `userID`, `movieId`, `rating`, `timestamp`, `local[4]`. Những chỗ này là định danh kỹ thuật, không phải từ diễn giải.

### Viết tắt chuyên môn

- Lần dùng đầu phải có tên đầy đủ: `\tvt{ALS}{Alternating Least Squares}`.
- Không viết tắt trần ở câu mở đầu chương khi người đọc chưa gặp khái niệm. Ví dụ ở phần giới thiệu chỉ nên viết "một chỉ số chất lượng", để định nghĩa `NDCG@10` xuất hiện ở mục nội dung.
- Sau khi đã định nghĩa thì dùng viết tắt cho gọn, không lặp lại tên đầy đủ.

### Cách kiểm

```powershell
Select-String -Path chuong1.tex -Pattern '\btrain\b|\btest\b|\bsplit\b|\bfit\b|\btransform\b|public data|validity|pipeline|RecSys'
```

Kết quả phải rỗng, trừ những chỗ nằm trong `\texttt{}` hoặc trong khối trích dẫn minh họa.

## 11. Câu phải khớp với tiền đề đứng trước

Lỗi hay gặp: câu sau kết luận về một thứ mà câu trước chưa hề nêu. Người đọc thấy câu đúng nhưng không biết nó nói về cái gì.

### Ba dạng lỗi

**Kết luận vượt tiền đề.** Trước đó chỉ liệt kê bốn trường của một dòng dữ liệu, rồi viết "con số này chưa cho biết có đáng tin không". "Con số" chưa từng xuất hiện, và "đáng tin" cũng chưa được đặt vấn đề. Sửa bằng cách nêu rõ cái gì chưa biết: "Bốn trường này mới mô tả một dòng được ghi những gì. Chúng chưa nói dòng đó có bị trùng không, hay phép đo dựng trên chúng có đáng tin không."

**Chủ thể mơ hồ.** Viết "Thấy ALS rớt từ 0,2581 xuống 0,0469" nhưng chưa nói ALS là mô hình gì và rớt ở chỉ số nào. Sửa thành: "Ở chỉ số NDCG@10, ALS rớt từ 0,2581 xuống 0,0469." Quy tắc: mỗi khi nêu một con số thay đổi, phải nói rõ **cái gì** thay đổi và **đo bằng gì**.

**Đại từ không có gốc.** "Con số này", "điều đó", "kết quả này" chỉ dùng khi danh từ gốc nằm ngay câu trước hoặc cùng câu. Nếu cách nhau một câu thì viết lại danh từ.

### Câu hỏi tự kiểm

Khi viết xong một câu có kết luận, tự hỏi:

1. Câu trước đã nêu đủ thứ mà câu này nói tới chưa?
2. Danh từ ở đầu câu này có xuất hiện ở câu trước không?
3. Nếu bỏ câu trước đi, câu này còn hiểu được không?

Nếu câu trả lời là "không" ở câu 1 hoặc 2, phải viết lại.

### Mẫu sửa

| Trước | Sau |
|---|---|
| "Mỗi dòng có bốn trường: ... Con số này chỉ cho biết "có gì", chưa cho biết "có đáng tin không"." | "Bốn trường này mới mô tả một dòng được ghi những gì. Chúng chưa nói dòng đó có bị trùng không, có dòng nào mang mốc thời gian bất thường không, hay phép đo dựng trên chúng có đáng tin không." |
| "Thấy ALS rớt từ 0,2581 xuống 0,0469." | "Ở chỉ số NDCG@10, mô hình ALS rớt từ 0,2581 xuống 0,0469." |
| "Nếu phép đo lọt vào tập tương lai thì điểm bị đội lên." | "Nếu một dòng chấm điểm ở tương lai lọt vào tập huấn luyện thì điểm đo được bị đội lên." |

## 12. Bảng phải tự đứng được

Bảng là chỗ dễ lọt lỗi nhất, vì câu dẫn thường bị cắt ngắn và ô bảng không có chỗ giải thích.

### Viết tắt trong ô bảng

- Không đặt viết tắt trần trong ô. Nếu bắt buộc phải có, câu dẫn ngay trước bảng phải giải thích đủ, mỗi tên một câu.
- Cách đúng: câu dẫn ghi "Trong bảng có bốn tên viết tắt, giải thích ngay tại đây", rồi lần lượt `\tvt{CORE}{...} là ...`, `\tvt{FINER}{...} là ...`.
- Không gom bốn định nghĩa vào một câu dài ngăn bằng dấu phẩy. Đọc lên không ai nhớ nổi tên nào ứng với nghĩa nào.
- Nếu một viết tắt đã được định nghĩa ở mục trước thì trong bảng chỉ ghi tên, không định nghĩa lại.

### Chữ trong ô phải là tiếng Việt

Ô bảng không được chứa thuật ngữ tiếng Anh trần trừ các loại đã chốt: tên riêng (`MovieLens`), định danh trong `\texttt{}` (`local[4]`), tên phương pháp đã định nghĩa (`Wilcoxon`, `Friedman`), và tên mô hình, chỉ số hoặc phần cứng đã chốt ở mục 10 (`MostPopular`, `Random`, `ALS`, `ItemKNN`, `SASRec + CE`, `NDCG`, `MRR`, `Coverage`, `Diversity`, `CPU`, `GPU`, `VRAM`, `RAM max`). Ký hiệu rút gọn như `R/T/LOO` hoặc `CD` chỉ đứng trong ô bảng sau khi câu dẫn đã giải thích.

Sai: `chia IID K-Fold`, `walk-forward theo thời gian`, `GroupKFold theo người dùng`.
Đúng: "chia ngẫu nhiên thành nhiều phần bằng nhau rồi lần lượt giữ một phần làm tập kiểm tra", "chia theo trục thời gian và trượt dần về phía trước", "gom toàn bộ tương tác của một người vào cùng một phía".

### Con số trong ô phải kèm điều kiện

Mỗi ô có số phải tự nói số đó đo cái gì, ở điều kiện nào. Không viết "0,2581 / 0,1332 / 0,0469" trần rồi để người đọc tự đoán thứ tự ứng với cách chia nào.

Sai: "So sánh ALS ở 0,2581 / 0,1332 / 0,0469 theo ba cách chia".
Đúng: "So sánh ALS ở cùng một chỉ số qua ba cách chia: ngẫu nhiên 80/20 được 0,2581, theo thời gian toàn cục được 0,1332, để lại tương tác mới nhất của mỗi người được 0,0469".

### Câu dẫn không được lặp lại trong ô

Nếu câu dẫn đã nói "cột cuối ghi đầu ra cụ thể", thì ô không cần mở đầu bằng "Đầu ra là...". Ô chỉ ghi nội dung.

### Câu dẫn hứa gì thì bảng phải có đúng cái đó

Câu dẫn kiểu "Bảng giữ đúng năm dòng tiêu chí" hoặc "cột cuối ghi đầu ra cụ thể" là một lời hứa kiểm được. Trước khi nộp, đếm lại: bảng có đúng năm dòng, cột cuối có phải đầu ra cụ thể, hay chỉ là khái niệm chung.

Sai: câu dẫn nói "nêu rõ đề tài chọn mô hình nào" nhưng dòng cuối ghi "Đề tài này dùng" — người đọc không biết hỏi cái gì.
Đúng: dòng cuối ghi "Đề tài này dùng mô hình nào?" và ba ô trả lời Không / Có / Không.

### Dòng ngoài nhóm chính phải được kể tên

Khi bảng chứa một dòng không thuộc nhóm mà câu dẫn vừa nêu, câu dẫn phải nói rõ tổng số dòng và gọi tên dòng đó. Caption cũng phải phản ánh cả hai nhóm. Không được để người đọc tự giải thích tại sao bảng có nhiều dòng hơn con số trong câu dẫn.

Sai: câu dẫn nói "10 bài báo" nhưng bảng có 11 dòng, trong đó dòng thứ năm là tài liệu mô tả bộ dữ liệu. Người đọc tưởng tác giả đếm nhầm.

Đúng: "Bảng gồm 11 dòng: 10 bài báo liên quan và một tài liệu mô tả bộ dữ liệu ở dòng [5]. Dòng [5] được thêm vào để trích dẫn nguồn dữ liệu; nó không tính vào 10 bài nghiên cứu liên quan." Caption viết "Đánh giá độ tin cậy và xếp hạng của 10 bài báo và tài liệu mô tả bộ dữ liệu".

Lý do phải ghi tên: số thứ tự trích dẫn do lệnh `\cite` sinh ra theo thứ tự xuất hiện trong văn bản. Bỏ dòng ngoài nhóm chính thì bảng bị hẩy số, ví dụ từ [4] sang [6]. Giữ dòng đó nhưng không giải thích thì bảng sai con số. Hai lỗi này chỉ tránh được khi câu dẫn kể tên dòng ngoại lệ ngay từ đầu.

## 13. Không khẳng định thay nguồn

Một câu chỉ được khẳng định đúng những gì nguồn hoặc log trong đề tài nói. Nếu nguồn chỉ nêu tên khung, không được tự thêm chi tiết về khung đó.

Ví dụ lỗi đã gặp: viết "đề tài đi qua sáu bước của khung và lặp lại ba chu kỳ trong đó". Sáu bước thì có trong bài giảng. Nhưng "ba chu kỳ" là suy ra, không có trong nguồn và cũng không có log nào đếm.

Cách sửa: chỉ giữ phần có nguồn, phần suy ra thì ghi rõ là cách diễn giải.

Đúng: "đề tài đi qua sáu bước của khung, và ba chu trình của khung đều có mặt: chu trình thực tế nằm ở câu hỏi lấy từ bài toán đọc điểm, chu trình thiết kế nằm ở vòng sửa cách chia tập, chu trình học thuật nằm ở phần đối chiếu tài liệu."

### Câu hỏi tự kiểm

1. Chi tiết này có trong bài giảng, trong plan, hoặc trong log không?
2. Nếu không, nó là suy luận của mình? Nếu là suy luận thì đã ghi rõ chưa?
3. Con số này có log đếm được không, hay chỉ là ước lượng bằng mắt?

### Trạng thái phép đo phải nói đúng

- Chỉ số chưa có dữ liệu: ghi đúng tên chỉ số đó là `chưa đo` hoặc `chưa có`.
- Không được gộp phép đo có trạng thái khác nhau thành một nhận định chung.
- Sai: `Thời gian chạy và bộ nhớ được đo ở phép đo riêng`; hoặc `Thời gian chạy có đo riêng; bộ nhớ thì chưa đo`.
- Đúng: `Phép đo chi phí riêng ghi thời gian chạy, RAM tại ranh giới phase, VRAM peak allocated và I/O đĩa; phép đo chất lượng chính thức ghi NDCG@10 và các chỉ số liên quan. Chưa có trace bộ nhớ liên tục, Latency P99, FLOP`; sau đó nêu giao thức và điều kiện đo bằng lời, không dán định danh nội bộ hay đường dẫn tệp.

## 14. Viết tắt chỉ được định nghĩa một lần

Lệnh `\tvt{VIẾT TẮT}{Nghĩa}` vừa in tên vừa ghi vào DANH MỤC TỪ VIẾT TẮT, và **chỉ lần gọi đầu tiên mới ghi nghĩa**. Vì vậy nghĩa phải đặt đúng một chỗ, đúng lần xuất hiện đầu tiên.

Ba lỗi đã gặp:

1. **Định nghĩa lặp trong thân bài.** Đã giải thích `SLI` ở câu dẫn bảng, xuống mục sau lại viết "bảng kiểm SLI (bảng kiểm các phép đo và câu hỏi kiểm tra trước khi đọc điểm)". Sai: nghĩa chỉ nêu một lần. Đúng: "bảng kiểm SLI và thao tác kiểm tra ba bước".

2. **Gọi `\tvt{}` hai lần cho cùng một tên.** Lần thứ hai chỉ in tên trần, nghĩa bị bỏ, câu thành ra `COREComputing Research...`. Cách đúng: định nghĩa ở câu dẫn, trong ô bảng chỉ ghi `CORE`.

3. **Danh mục từ viết tắt rỗng.** Nếu tệp `main.vt` không sinh ra thì trang DANH MỤC TỪ VIẾT TẮT chỉ còn dòng tiêu đề. Nguyên nhân đã gặp: khối sinh danh mục nằm sau `\makeatother`, nên `\if@filesw` bị đọc thành `\if` + chữ `@filesw` và luôn sai. Cách kiểm: sau khi dịch, mở `main.vt` xem có dòng không; nếu không có thì danh mục sẽ trống dù văn bản vẫn in đúng tên viết tắt.

### Bảng kiểm riêng cho viết tắt

1. Mỗi viết tắt có đúng một câu định nghĩa trong toàn chương không?
2. Câu định nghĩa đó có nằm ngay lần xuất hiện đầu tiên không?
3. Sau khi dịch xong, `main.vt` có đủ các tên đã dùng không, và có tên nào lặp hai dòng không?
