# Plan viết lại các phần trước Chương 1

## 1. Mục tiêu

Viết lại phần trước Chương 1 trong bản `MauBaoCao_Latex_Test` theo cách trình bày của `MAIVANTRONGNGHIA_MIT26206.pdf`, trang 3--7, đồng thời tuân `report_writing_conventions.md`. Chỉ lập plan ở bước này; chưa sửa thân nội dung.

## 2. Ranh giới cứng

- Không đụng trang bìa. Không sửa `trangbia.docx`, `trangbia.pdf`, khung cover trong `main.tex`, hoặc hai script cập nhật bìa.
- Không sửa `nhanxet.tex`.
- Không reset/checkout broadly. Giữ nguyên thay đổi hiện tại của user ở `docs/About/Reseach_Method_Submission.md` và file bìa.
- Chỉ thao tác trong `docs/Project/Main/report/Research_Methods/MauBaoCao_Latex_Test`. Không đụng `MauBaoCao_Latex_Base`.
- Không commit. Không dùng web. Không tự tạo số liệu, tên tổ chức, license, ngày tháng, hay bibkey mới.

## 3. Phạm vi file

| File | Việc cần làm |
| --- | --- |
| `MauBaoCao_Latex_Test/loicamdoan.tex` | Thay `Nội dung của phần này.` bằng 2 đoạn cam đoan. Giữ heading, `spacing`, khung ký tên. Điền tên `Trần Khôi Nguyên`; không tự tạo ngày cụ thể. |
| `MauBaoCao_Latex_Test/loicamon.tex` | Thay `Nội dung của phần này.` bằng 3 đoạn, tối đa 1/2 trang. |
| `MauBaoCao_Latex_Test/tomtat.tex` | Xóa khung `huongdan`; thay `Nội dung của phần này.` bằng 250--300 từ, 1 đoạn liền mạch, không trích dẫn. |
| `MauBaoCao_Latex_Test/main.vt` | Chỉ sửa wording nếu thuật ngữ chưa đúng. Giữ bảng tự sinh, thứ tự alphabet. |
| `MauBaoCao_Latex_Test/danhmuckyhieu.tex` | Không sửa tay; dùng `\dstuvt`. |

Không viết lại thân Chương 1--4 trong bước này.

## 4. Nguồn đối chiếu

- `docs/About/Reseach_Method_Submission.md`: tên đề tài, baselines, học viên, MSHV, lớp.
- `docs/Project/Main/report/Research_Methods/References/MAIVANTRONGNGHIA_MIT26206.pdf`, trang 3--7: style Lời cam đoan, Lời cảm ơn, Tóm tắt, Danh mục từ viết tắt.
- `docs/Project/Main/Rules/Research Methods/report_writing_conventions.md`: ngôn ngữ, nhãn, float, cấm số liệu cũ, thuật ngữ.
- Current front matter trong `MauBaoCao_Latex_Test`: `loicamdoan.tex`, `loicamon.tex`, `tomtat.tex`, `main.vt`, `danhmuckyhieu.tex`.

## 5. Style theo bài mẫu

### Lời cam đoan

- 2 đoạn.
- Đoạn 1: nêu tên đề tài, GVHD `TS. Trần Minh Thái`, liêm chính học thuật, không đạo văn, trích dẫn IEEE.
- Đoạn 2: nguồn dữ liệu/license được xác nhận, số liệu truy nguồn được, kết quả âm tính/tránh nhiễu, chịu trách nhiệm học thuật.
- Giữ ký tên và dòng ngày/tháng/năm dạng placeholder; không tự chèn ngày.

### Lời cảm ơn

- Tối đa 1/2 trang; 3 đoạn.
- Đoạn 1: cảm ơn GVHD và giáo viên hướng dẫn học phần.
- Đoạn 2: cảm ơn đơn vị cung cấp dữ liệu/license; nêu đúng nguồn đã kiểm chứng, không bịa tổ chức.
- Đoạn 3: cảm ơn bạn cùng lớp `IT252STRM`; ngắn gọn, không liệt kê tên không có nguồn.

### Tóm tắt

- 250--300 từ; 1 đoạn dense; không bullet; không `\cite{}`.
- Trình tự: bối cảnh/vấn đề → mục tiêu/câu hỏi nghiên cứu → phương pháp/phạm vi → kết quả → đóng góp.
- Không đưa path file, script, hay thuật ngữ nội bộ vào văn bản.

### Danh mục từ viết tắt

- Giữ bảng alphabet tự sinh.
- Chỉ sửa wording khi entry chưa đúng; hiện có `Nemenyi` và `SLI` dùng được.

## 6. Số liệu được phép dùng

Metadata:

- Đề tài: `Phân tích rò rỉ, thiên lệch phổ biến trong hệ thống gợi ý bằng kiểm toán chiến lược chia tập trên Spark`.
- Học viên: `Trần Khôi Nguyên`; MSHV `MIT26004`; lớp `IT252STRM`.
- GVHD: `TS. Trần Minh Thái`.
- Baselines: `Random`, `MostPopular`, `ALS`, `ItemKNN cosine`, `SASRec kết hợp cross-entropy`.

Dữ liệu:

- `25.000.095`, `162.541`, `59.047`.
- Khoảng thời gian `1995-01-09` đến `2019-11-21`.

SLI:

- Random `98,9158%`.
- temporal/LOO `0%`.
- LOO global `99,9988%`.

Hiệu năng:

- ALS NDCG@10: `0,2581 / 0,1332 / 0,0469`.
- Eval users: `158.626 / 6.214 / 95.977`.
- Sample ratios: `25,5 / 1,65 / 15,4`; threshold `1,2`.
- Nemenyi: `CD = 0,0663`; Random khác 3 mô hình còn lại; 3 mô hình còn lại không khác biệt có ý nghĩa thống kê.

Cấu hình/thời gian:

- `seed 42`, `local[4]`, `1 seed`.
- CPU: `15,3 / 111,1 / 286,7 / 499,7` giây.
- SASRec + CE `1.269,70` giây trên RTX 4050 Laptop 6 GB.

## 7. Giá trị cấm

Không dùng: `0,2584`, `0,1364`, `0,0474`, `158.688`, `6.219`, `96.003`, `0,0163`, `0,0188`, `0,0067`, `3+ seed`, `9 bài CORE A*/A`, `14 bài`, `Không dùng GPU`, `Bộ nhớ chưa đo` nói chung.

Không đổi tên chuẩn: `MostPopular`, `Random`, `ALS`, `ItemKNN`, `SASRec + CE`, `CPU`, `GPU`, `VRAM`, `NDCG`, `LOO`, `CD`, `kiểm định hậu kiểm Nemenyi`, `khác biệt có ý nghĩa thống kê`.

Không đưa raw LaTeX syntax vào prose. Mọi `\ref{}` cần `\label{}`. Mọi `\cite{}` cần bibkey tồn tại. Tóm tắt không dùng `\cite{}`.

## 8. Quy trình

1. Giữ plan này làm test spec; mọi con số phải nằm mục 6 hoặc có nguồn mục 4.
2. Sửa `loicamdoan.tex`: thay placeholder bằng 2 đoạn; giữ khung ký tên/date.
3. Sửa `loicamon.tex`: thay placeholder bằng 3 đoạn; kiểm tra không quá 1/2 trang.
4. Sửa `tomtat.tex`: xóa `huongdan`; viết 1 đoạn 250--300 từ theo trình tự mục 5.
5. Chỉ sửa `main.vt` khi wording entry sai; không thêm entry mới trừ khi có nguồn mục 4.
6. Compile tuần tự một lần bằng lệnh/build của project; ghi `EXIT`. Kiểm tra log không có undefined reference/citation.
7. Kiểm tra PDF các trang front matter ii--iv và trang danh mục từ viết tắt; đảm bảo không trống, không placeholder, không lỗi font.
8. Chạy `git diff --check` cho các file Test đã sửa; ghi `DIFF`.

## 9. Acceptance criteria

- Không còn `Nội dung của phần này.` trong `loicamdoan.tex`, `loicamon.tex`, `tomtat.tex`.
- Không còn `huongdan` trong `tomtat.tex`.
- Không có file bìa, script bìa, `nhanxet.tex`, hoặc khung cover trong `main.tex` bị đổi.
- Không có thay đổi ở `MauBaoCao_Latex_Base`.
- Không có `\ref{}` thiếu `\label{}`; không có `\cite{}` thiếu bibkey; tóm tắt không có `\cite{}`.
- Compile: `EXIT=0`.
- Whitespace check: `DIFF=0`.
- Không commit.

## 10. Lệnh kiểm tra plan

```powershell
Set-Location 'd:\Master Exers\Big Data\Recomendation_System'
git diff --check -- 'docs/Project/Main/report/Research_Methods/Plans/FrontMatter_Implementation.md'
"DIFF=$LASTEXITCODE"
```

Vì file plan mới chưa tracked, nếu `git diff --check` không quét được whitespace, kiểm tra riêng file này bằng PowerShell: không tab, không trailing whitespace, có dòng mới cuối file.
