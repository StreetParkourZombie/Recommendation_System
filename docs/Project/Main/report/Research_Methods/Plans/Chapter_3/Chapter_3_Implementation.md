# Kế hoạch triển khai Chương 3

Trạng thái: chưa triển khai. Bước này chỉ lập plan; chưa sửa `MauBaoCao_Latex_Test/chuong3.tex`.

## 1. Mục tiêu

Viết Chương 3 vào bản Test theo đúng thứ tự của `MauBaoCao_Latex_Base/chuong3.tex`. Giữ nguyên nhãn, mục, vị trí bảng/hình/công thức. Chặn lỗi đã gặp ở Chương 2: câu dẫn trôi khỏi float, bảng sang mục khác, cú pháp LaTeX thô trong câu văn, lời lẽ nội bộ, số liệu stale.

## 2. Phạm vi

- File đích khi triển khai: `docs/Project/Main/report/Research_Methods/MauBaoCao_Latex_Test/chuong3.tex`.
- Không sửa `MauBaoCao_Latex_Base`, không sửa `MauBaoCao_Latex_Main`, chưa commit.
- Nguồn được phép: Base Chương 3, `report_writing_conventions.md`, slide `PPNCKH_DeCuong_15slides_Self-Adjustion.pptx` và bản trích xuất, docs/plans trong `docs/Project/Plans/Research`, `docs/Project/Main/Metrics.md`, các JSON kết quả trong `reports/`. Không dùng web, không tự bịa số liệu hay nhãn.

## 3. Thứ tự cố định theo Base

Không dời float giữa các mục. Mỗi float có câu dẫn ngay trước, `\FloatBarrier` ngay sau.

| Mục | Nhãn | Float | Nội dung bắt buộc |
| --- | --- | --- | --- |
| Giới thiệu chương | không có | không float | Thay khối hướng dẫn và placeholder bằng 2–3 câu dẫn vào chương. Không bảng, không hình. |
| 3.1 | `sec:tieu_de_muc_tieu` | — | Tiêu đề và mục tiêu nghiên cứu. |
| 3.1.1 | `subsec:tieu_de` | không float | Tên đề tài bám `RQ1`–`RQ4` và SLI. Không bảng, không hình. |
| 3.1.2 | `subsec:muc_tieu` | `tab:muc_tieu` | Câu dẫn rồi bảng. Cột `Mục tiêu | Nội dung | Chỉ số đo lường`. Dòng `GO`, `SO1`, `SO2`, `SO3`. |
| 3.2 | `sec:rq_finer` | — | Câu hỏi nghiên cứu và khung FINER. |
| 3.2.1 | `subsec:rq` | `tab:rq` | Câu dẫn rồi bảng. Cột `Câu hỏi | Nội dung | Phương pháp trả lời | Kết quả kỳ vọng`. Dòng `MRQ`, `RQ1`, `RQ2`, `RQ3`, `RQ4`. `RQ5` chỉ ở 3.5.3. |
| 3.2.2 | `subsec:finer` | `tab:finer` | Câu dẫn rồi bảng. Cột `Tiêu chí | Câu hỏi đánh giá | Bằng chứng cụ thể`. Dòng `F`, `I`, `N`, `E`, `R`. |
| 3.3 | `sec:phuong_phap_nc` | — | Phương pháp nghiên cứu. |
| 3.3.1 | `subsec:thiet_ke` | `fig:thiet_ke_nc` | Câu dẫn rồi sơ đồ. Tikz 5 bước: Thu thập dữ liệu → Tiền xử lý → Xây dựng giải pháp → Đánh giá → Triển khai. Không dời sang 3.3.2 hay 3.4. |
| 3.3.2 | `subsec:thu_thap_du_lieu` | không float | Nguồn dữ liệu, hợp pháp, tiền xử lý. Không bảng, không hình, không công thức. |
| 3.3.3 | `subsec:phan_tich_cong_nghe` | `eq:sli`, `eq:ndcg10` | Công thức đặt tại chỗ. Xóa `eq:accuracy_vd`, `eq:mape_vd`, `LSTM`, `TensorFlow/Keras`, `vidu_tapchi`, `vidu_website`. |
| 3.4 | `sec:ke_hoach` | — | Kế hoạch triển khai. |
| 3.4.1 | `subsec:timeline` | `tab:timeline` | Câu dẫn rồi bảng. Cột `Giai đoạn | Thời gian | Hoạt động chi tiết | Kết quả đầu ra`. 5 dòng `G1`–`G5`. |
| 3.4.2 | `subsec:rui_ro` | `tab:rui_ro` | Câu dẫn rồi bảng. Cột `Rủi ro | Xác suất | Ảnh hưởng | Phương án ứng phó cụ thể`. 5 dòng rủi ro. |
| 3.5 | `sec:ket_qua_du_kien` | — | Kết quả dự kiến. |
| 3.5.1 | `subsec:kq_ky_thuat` | `tab:kq_du_kien` | Câu dẫn rồi bảng. Cột `Chỉ số | Hiện trạng (baseline) | Mục tiêu (target) | Cơ sở khoa học`. 3 dòng chỉ số. |
| 3.5.2 | `subsec:business_impact` | không float | Giữ `\tvt{ROI}`. Viết bằng lời, không bịa tiền VNĐ. |
| 3.5.3 | `subsec:dong_gop_mo_rong` | không float | 2–3 hướng mở rộng. Đặt `RQ5` tại đây, không cam kết trong `tab:rq`. |
| 3.6 | `sec:tong_ket_c3` | không float | 3 câu tóm tắt + 1 câu chuyển sang Chương tiếp theo. |

## 4. Quy tắc viết từng mục

### 3.1 Tiêu đề và mục tiêu

- `3.1.1`: viết tên đề tài sát nội dung đã chốt; không thêm bảng, hình, công thức.
- `3.1.2`: lấy dòng bảng từ `01_De_tai_va_Ke_hoach.md` và `05_Ke_hoach_thuc_nghiem.md`.
  - `GO`: pipeline đề xuất cho hệ gợi ý dữ liệu lớn, kiểm soát rò rỉ và chi phí.
  - `SO1`: chuẩn bị dữ liệu MovieLens 25M và giao thức audit.
  - `SO2`: triển khai baseline và giải pháp dựa trên SLI.
  - `SO3`: đánh giá chất lượng, chi phí, kiểm định thống kê.
- Chỉ số đo lường lấy từ `Metrics.md`: NDCG@10, SLI, RAM/VRAM/I/O, Friedman/Nemenyi, serendipity hẹp. Không thêm mục tiêu mới ngoài nguồn.

### 3.2 Câu hỏi nghiên cứu và FINER

- `tab:rq`: đối chiếu `RQ1`–`RQ5` trong `01_De_tai_va_Ke_hoach.md`. `MRQ` giữ vai trò câu hỏi tổng. `RQ5` chỉ xuất hiện ở `3.5.3`.
- `tab:finer`: điền năm dòng `F/I/N/E/R` bằng bằng chứng local.
  - `F`: dữ liệu và môi trường Spark/HDFS đã chạy được.
  - `I`: khớp đề cương môn và slide đã thuyết trình.
  - `N`: SLI + giao thức audit 3 bước; liên kết `subsec:research_gap`.
  - `E`: dữ liệu GroupLens research-use, trích Harper và Konstan.
  - `R`: liên kết `subsec:problem_statement`.
- Chỉ dùng `\ref` khi nhãn đích tồn tại trong bản Test. Nếu thiếu nhãn, diễn đạt bằng câu văn, không chèn `\ref` mới.

### 3.3 Phương pháp nghiên cứu

- `3.3.1`: giữ `fig:thiet_ke_nc` đúng mục. Câu dẫn ngay trước môi trường `figure`; caption ngắn; `\label{fig:thiet_ke_nc}`; `\FloatBarrier` sau. Mọi lệnh Tikz node/edge phải kết thúc bằng `;` để tránh lỗi `Giving up on this path. Did you forget a semicolon?`. Không viết `được lưu trong thư mục figures` hay `cùng chương này`.
- `3.3.2`: viết 1–2 đoạn về MovieLens 25M, dữ liệu ratings/tags/movies, tiền xử lý bằng PySpark, lưu dạng Parquet trên HDFS, truy vấn mẫu bằng MongoDB, trực quan bằng R/Streamlit. Trích `harper2015movielens`. Không nêu đường dẫn tệp, log, script, artifact.
- `3.3.3`: xóa công thức mẫu Accuracy/MAPE và mọi ví dụ `LSTM`, `TensorFlow/Keras`, `vidu_*`.
  - `eq:sli`: viết theo định nghĩa SLI đã chốt trong `08_Tao_tac_SLI_va_giao_thuc_audit.md` và `Metrics.md`; dùng `\eqref{eq:sli}` trong đoạn giải thích audit. Không chép số stale.
  - `eq:ndcg10`: giữ dạng chuẩn `\mathrm{NDCG@10}=\frac{1}{|U|}\sum_{u\in U}\frac{\mathrm{DCG@10}_u}{\mathrm{IDCG@10}_u}` với `\mathrm{DCG@10}_u=\sum_{i=1}^{10}\frac{rel_{ui}}{\log_2(i+1)}`; dùng `\eqref{eq:ndcg10}` trước khi sang 3.5.1.
- Trích dẫn chỉ dùng khóa có trong `tailieuthamkhao.bib` của Test: `harper2015movielens`, `ji2023leakage`, `daniil2024bias`, `gusak2025split`, `parajuli2026validity`, `chen2023bias`, `klimashevskaia2024survey`, `meehan2025coldstart`, `shi2023relieving`, `tamm2021quality`, `meng2020splitting`. Cấm `vidu_tapchi`, `vidu_website`, `vidu_baocao`.

### 3.4 Kế hoạch triển khai

- `tab:timeline`: giữ 5 dòng `G1`–`G5` và mốc thời gian từ slide, nhưng cập nhật nội dung theo artifact hiện có.
  1. `G1 | 12/2026`: chốt thực nghiệm 3 split, 4 baseline, SLI, phép đo chi phí, Friedman/Nemenyi, serendipity hẹp.
  2. `G2 | 01/2027`: viết Chương 3, rà nhãn, câu dẫn, thứ tự float.
  3. `G3 | 02/2027`: hoàn thiện báo cáo và demo dashboard.
  4. `G4 | 03/2027`: phản biện nội bộ và sửa lỗi trình tự, placeholder.
  5. `G5 | 06/2027`: bảo vệ cuối kỳ, slide và demo.
- Không chép `thêm 3 seed`, `EASE`, `CI + Wilcoxon cho mọi cặp`, `fig9` thành việc cần làm lại; các mục này đã xong hoặc chưa cam kết. `EASE` chỉ được nhắc như hướng mở rộng ở 3.5.3.
- `tab:rui_ro`: giữ 5 dòng, giá trị `Xác suất` và `Ảnh hưởng` dùng `Thấp | Trung bình | Cao`.
  1. Rò rỉ split: `Trung bình | Cao`; ứng phó bằng audit 3 bước và SLI; trích `ji2023leakage`, `gusak2025split`.
  2. Cold-start: `Cao | Trung bình`; đối chiếu Random và MostPopular; trích `meehan2025coldstart`, `shi2023relieving`.
  3. Thiếu phép đo Latency P99 và FLOP: `Trung bình | Trung bình`; giữ RAM/VRAM/I/O đo riêng, nêu giới hạn rõ, không gộp với chất lượng.
  4. Hiểu sai xếp hạng giữa các baseline: `Thấp | Cao`; dùng Friedman/Nemenyi với CD `0,0663`, không viết Wilcoxon cho mọi cặp.
  5. Phản biện đạo đức và phạm vi: `Thấp | Trung bình`; dùng dữ liệu GroupLens research-use và trích Harper, không vượt quá dữ liệu công khai.

### 3.5 Kết quả dự kiến

- `tab:kq_du_kien` giữ đúng 3 dòng:
  1. `NDCG@10`: hiện trạng `random80_20 0,2581`, `temporal_global 0,1332`, `leave_one_out 0,0469`; mục tiêu bằng hoặc vượt baseline trong ít nhất một split, kèm kiểm định; cơ sở từ NDCG chuẩn và Friedman/Nemenyi.
  2. `SLI tương đối`: hiện trạng `98,91% / 0% / 0%` theo thứ tự ba split; mục tiêu giữ mức đo được và luôn kèm audit 3 bước; trích `ji2023leakage`, `gusak2025split`.
  3. `Chi phí/độ trễ`: hiện trạng RAM/VRAM/I/O đã đo riêng, Latency P99 và FLOP chưa đo; mục tiêu bổ sung phép đo hoặc nêu giới hạn; không trộn với chỉ số chất lượng.
- `3.5.2`: giữ `\tvt{ROI}`. Viết rằng giá trị nằm ở giảm thời gian thử nghiệm split và tránh quyết định sai do rò rỉ. Không quy đổi thành số tiền khi chưa có dữ liệu.
- `3.5.3`: 2–3 hướng: cross-domain/SOTA, lặp thêm seed để ước lượng độ tin cậy, mở rộng định nghĩa serendipity đầy đủ. Gắn `RQ5` vào đây; nếu nhắc EASE, chỉ coi là hướng tương lai.

### 3.6 Tóm tắt chương

Viết đúng 3 câu tóm tắt: mục tiêu và câu hỏi đã khóa; phương pháp, kế hoạch, kết quả dự kiến đã trình bày theo thứ tự Base; giới hạn đo lường được nêu rõ, không suy diễn thành kết quả. Thêm 1 câu chuyển sang Chương tiếp theo.

## 5. Bộ lọc chống lỗi

- Float: câu dẫn ngay trước mỗi float, `\FloatBarrier` ngay sau, tối đa 1 đoạn ngắn sau float. Không dùng `[H]`. Dùng `longtable` nếu bảng vượt một trang. `\clearpage` chỉ khi đã gom câu dẫn mà float vẫn trôi.
- Cú pháp: cấm đưa raw `\bibliographystyle{ieeetr}`, `\begin{table}`, `\label{...}` vào câu văn. Cấm `canonical`, `benchmark_id`, đường dẫn log/JSON, tên biến dạng snake_case dài.
- Giọng: cấm `được lưu trong thư mục`, `cùng chương này`, `trong repo`, `Quick Copy`, `dán vào Notepad`, `không phải khung minh họa dựng sẵn`, `khẳng định đã tra cứu`.
- Số stale: cấm `0,2584`, `0,1364`, `0,0474`, `0,2556`, `0,1311`, `0,0467`, `158.688`, `158.692`, `6.219`, `96.003`, `0,0163`, `0,0188`, `0,0067`, `3+ seed`, `9 bài CORE A*/A`, `14 bài`, `Không dùng GPU`, `Bộ nhớ chưa đo`, `30k`, `2 baseline` khi viết hiện trạng.
- Nhãn và trích dẫn: mọi `\ref` phải có `\label`; mọi `\cite` phải có khóa trong danh sách mục 3.3.3; giữ nguyên nhãn Base, không đổi nhãn khi chỉ sửa câu chữ hoặc thứ tự float.

## 6. Quy trình kiểm tra

1. Sau khi sửa Test, chạy:

```powershell
cd "d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test"
latexmk -xelatex -interaction=nonstopmode main.tex
```

2. Log phải `EXIT=0`; không có `aux??`.
3. `main.toc`: kiểm `3.1` → `3.6` và các mục con đúng thứ tự như mục 3 của plan này.
4. `pdftotext -layout main.pdf main.layout.txt`: với mỗi float, câu dẫn, caption và nội dung phải nằm cùng trang, đúng mục. Kiểm `tab:muc_tieu` trong 3.1.2; `tab:rq` và `tab:finer` trong 3.2; `fig:thiet_ke_nc` trong 3.3.1; `tab:timeline` và `tab:rui_ro` trong 3.4; `tab:kq_du_kien` trong 3.5.1.
5. Kiểm chuỗi bị cấm ở mục 5 bằng `Select-String`; kết quả phải `0`, kể cả `vidu_*` và cú pháp LaTeX thô trong câu văn.
6. Chạy `git diff --check`; kết quả sạch. Xác nhận Base/Main không đổi.

## 7. Tiêu chí dừng

- Compile Test thành công, không `aux??`.
- Thứ tự float trên PDF khớp mục 3; không bảng/hình/công thức trôi mục.
- Mọi `\ref`, `\cite`, `\eqref` có đích; không placeholder, không stale value, không lời lẽ nội bộ.
- `git diff --check` sạch; Base/Main nguyên vẹn; chưa commit.
