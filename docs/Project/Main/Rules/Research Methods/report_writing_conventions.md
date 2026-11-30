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
- Không đổi cấu trúc tài liệu chỉ để ép float khi rearrange đủ.

## 4. Số liệu và trạng thái

Chỉ dùng số liệu đã kiểm chứng trong đề tài. Không ghi lại các giá trị stale sau:

- `0,2584`, `0,1364`, `0,0474`
- `158.688`, `6.219`, `96.003`
- `0,0163`, `0,0188`, `0,0067`
- `3+ seed`
- `9 bài CORE A*/A`
- `14 bài`
- `Không dùng GPU`
- `chưa đo memory`

Giữ các giới hạn sau:

- `seed 42`
- `local[4]`
- `1 seed`
- Chưa chạy Nemenyi thì viết `chưa chạy Nemenyi`, không viết như kết quả.
- Chưa đo thời gian chạy hoặc bộ nhớ thì viết `chưa đo`, không suy từ NDCG@10.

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
- Câu thừa nhận giới hạn viết gọn, không rào đón: "chưa đo bộ nhớ" đủ, không cần "do điều kiện hạn chế nên tác giả chưa có điều kiện đo".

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
- [ ] Mọi khẳng định về số liệu đều có nguồn hoặc log trong đề tài.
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
- [ ] Phép đo chưa chạy được ghi là "chưa chạy", không ghi như kết quả.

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

Ô bảng không được chứa thuật ngữ tiếng Anh trần trừ ba loại: tên riêng (`MovieLens`), định danh trong `\texttt{}` (`local[4]`), và tên phương pháp đã định nghĩa (`Wilcoxon`, `Friedman`).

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

- Đo rồi: ghi số.
- Chưa đo: ghi "chưa đo".
- Không được gộp hai phép đo có trạng thái khác nhau vào một câu. Sai: "Thời gian chạy và bộ nhớ được đo ở phép đo riêng" — thực tế thời gian chạy có đo, bộ nhớ chưa đo. Đúng: "Thời gian chạy có đo riêng; bộ nhớ thì chưa đo".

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
