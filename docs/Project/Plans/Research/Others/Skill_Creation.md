---
title: "Plan tạo skill report-writing dùng chung"
status: "planned"
created: "2026-12-25"
---

# Plan tạo skill `report-writing`

## 1. Mục tiêu

Tạo skill `skills/report-writing/SKILL.md` hướng dẫn xây dựng, rà soát và hoàn thiện báo cáo có căn cứ. Skill dùng lại được cho báo cáo nghiên cứu, kỹ thuật, dự án, phân tích dữ liệu, học thuật và báo cáo quản trị; không khóa vào một môn, một đề tài, rubric, hay định dạng tài liệu.

## 2. Phạm vi

### Trong phạm vi
- Làm rõ mục tiêu, độc giả, yêu cầu nộp, rubric và ràng buộc nguồn/dữ liệu.
- Chọn cấu trúc theo mục đích báo cáo; không ép mọi báo cáo theo một template.
- Hướng dẫn chức năng và cách viết từng phần phổ biến (mở đầu, nền tảng/literature review, câu hỏi, phương pháp, kết quả, thảo luận, kết luận, tóm tắt), kèm biến thể cho báo cáo không phải nghiên cứu.
- Mượn từ template Big Data các writing moves: mở chương định hướng và nêu đích; mỗi mục có nhiệm vụ rõ, cần bằng chứng/ví dụ và liên hệ mục tiêu; tổng quan tài liệu có tiêu chí tìm/chọn, bảng tổng hợp và đoạn synthesis nêu gap; methods/feasibility/plan/risks/expected outputs phải nối logic, có căn cứ; kết luận tổng hợp và chuyển ý; hình/bảng phải được diễn giải trong prose.
- Điều chỉnh xưng hô, giọng văn, mức thuật ngữ và độ tự nhiên theo độc giả/ngôn ngữ; tránh văn mẫu và jargon không cần thiết.
- Giảm chữ thừa, cân bằng prose/bảng/hình; không chuyển diễn giải hoặc lập luận thành bảng, không trực quan hóa quá mức.
- Lập chuỗi luận điểm–bằng chứng–diễn giải; quản lý bất định, giới hạn và kết quả âm.
- Kiểm tra trích dẫn, số liệu, bảng, hình, thuật ngữ, tính nhất quán và khả năng tái lập.
- Hướng dẫn đầu ra theo Markdown, LaTeX, Word hoặc định dạng khác khi người dùng yêu cầu.
- Rà soát cuối và nêu rõ lỗi chưa giải quyết.

### Ngoài phạm vi
- Tự tạo dữ kiện, nguồn, kết quả, rubric hoặc lời nhận xét.
- Cam kết điểm số, tính đúng học thuật thay cho tác giả, hoặc thay thế đánh giá chuyên môn.
- Ép một bố cục duy nhất cho mọi loại báo cáo.
- Sao chép nội dung dài từ báo cáo tham khảo; nguồn chỉ dùng để rút nguyên tắc và quan sát cấu trúc.

## 3. Nguồn tham khảo nội bộ

2. `skills/report-writing/assets/project-samples/Research_Methods/MauBaoCao_Latex_Test/main.tex` và `main.pdf`: quan sát cấu trúc, tổ chức phần đầu/cuối, LaTeX, hình/bảng và cách nối phương pháp với kết quả trong một báo cáo project.
3. `skills/report-writing/assets/project-samples/Research_Methods/References/MAIVANTRONGNGHIA_MIT26206.pdf`: đối chiếu cách trình bày một báo cáo tham khảo khác.
4. `skills/report-writing/assets/project-samples/Big_Data/MauBaoCao_Latex_Base/main.tex` cùng các file chương được `\\include` (đặc biệt `chuong1.tex`, `chuong2.tex`, `chuong3.tex`, `ketluan.tex`, `tomtat.tex`): nguồn trực tiếp cho các khung “Hướng dẫn viết mục này”. Các chỉ dẫn có trọng số, số trang, frameworks, công cụ và ngưỡng số lượng riêng cho bài tiểu luận Big Data; chỉ rút ra thao tác viết có thể chuyển giao, không biến yêu cầu môn học thành chuẩn chung.

Hai báo cáo được biết có điểm lần lượt 8 và 9, nhưng không có rubric/feedback đi kèm trong nguồn đã kiểm tra. Không suy luận nguyên nhân điểm hoặc biến đặc điểm riêng của chúng thành quy tắc phổ quát. Chỉ dùng nhận xét có thể xác minh trực tiếp từ tài liệu.

## 4. Thiết kế skill

Skill dự kiến gồm:
- YAML frontmatter `name`, `description`, `license`, `metadata.version`.
- Phạm vi và nguyên tắc: đúng sự thật, phù hợp độc giả, truy nguyên bằng chứng, cấu trúc theo mục tiêu.
- Khi dùng/không dùng.
- Intake: mục tiêu, độc giả, loại báo cáo, rubric, nguồn, định dạng, deadline và mức can thiệp.
- Chọn cấu trúc: đề xuất outline theo chức năng; phân biệt cấu trúc bắt buộc với tùy chọn.
- Hướng dẫn viết từng phần theo mục đích; đây là chức năng gợi ý, không phải thứ tự/chương bắt buộc.
- Hướng dẫn mở chương, mở mục, chuyển ý và tổng kết; map subsection thành câu hỏi/nhiệm vụ viết.
- Nhánh proposal/literature review: chuỗi problem → evidence/root cause → gap → objectives/questions → methods/measures → feasibility → outputs; search protocol và synthesis chỉ yêu cầu khi brief cần.
- Nhánh feasibility/plan/risk/expected results/ethics/limitations: phân biệt sự thật, kế hoạch và dự kiến; nêu ràng buộc, bằng chứng, contingency và giới hạn diễn giải.
- Quy tắc giới hạn template: không phổ quát hóa page count, tỷ trọng điểm, frameworks, công cụ, citation style hay ngưỡng nguồn riêng của Big Data.
- Giọng văn: chọn xưng hô theo ngữ cảnh, dùng từ tự nhiên và chính xác, tránh lạm dụng thuật ngữ học thuật, boilerplate và giọng máy; giữ nguyên ý và độ chắc chắn của tác giả.
- Độ gọn và trực quan: cắt lặp/thừa nhưng giữ lập luận; dùng prose cho giải thích/diễn giải, bảng cho dữ liệu so sánh có cấu trúc, hình/sơ đồ khi làm rõ quan hệ/quy trình; tránh bảng dài như đoạn văn và hình lặp thông tin.
- Viết: luận điểm, bằng chứng, phương pháp, kết quả, diễn giải, giới hạn và khuyến nghị.
- Kiểm chứng: claim-source, con số, citation, bảng/hình, đơn vị, thuật ngữ, thời gian và phiên bản.
- Nhánh định dạng: Markdown, LaTeX, Word; chỉ áp dụng yêu cầu định dạng khi có nguồn/brief xác nhận.
- QA và bàn giao: checklist, danh sách vấn đề, file/link, không tuyên bố đã kiểm tra nếu chưa chạy.

## 5. Quy trình thực hiện

1. Đọc skill mẫu và ghi nhận quy ước cấu trúc, frontmatter, cách điều hướng.
2. Kiểm tra file plan, thư mục skill và nguồn báo cáo; giữ nguyên mọi thay đổi sẵn có.
3. Trích xuất cấu trúc `main.tex`; đọc văn bản PDF để đối chiếu nội dung hiển thị. Đọc PDF tham khảo để nhận diện điểm chung/khác, không coi điểm số là bằng chứng nhân quả.
4. Đọc tất cả khung “Hướng dẫn viết mục này” trong các file TeX được `main.tex` include; phân loại thành writing moves dùng chung và ràng buộc riêng của bài Big Data.
5. Viết skill tổng quát, tách nguyên tắc bất biến khỏi ví dụ/nhánh định dạng; thêm hướng dẫn chức năng từng phần, giọng văn/xưng hô, độ gọn, prose/bảng/hình, mở-chuyển-kết mục, literature synthesis, feasibility và plan.
6. Viết plan này để ghi rõ phạm vi, nguồn, quyết định thiết kế, rủi ro và tiêu chí hoàn thành.
7. Kiểm tra frontmatter, Markdown, link/path, tính tái sử dụng, không bịa nguồn, không có khẳng định dựa trên rubric không có; rà soát section guide và checklist trình bày.

## 6. Tự chứa skill trong assets

Đóng gói nguồn tham khảo cần dùng dưới `skills/report-writing/assets/`, để toàn bộ skill còn dùng được khi người dùng xóa/move project gốc:

- Lưu bản local của `main.tex`/PDF mẫu Research Methods và PDF tham khảo.
- Lưu TeX chapter + bibliography của Big Data để khung hướng dẫn được tra cứu ngoại tuyến; loại artifact build như `.aux`, `.log`, `.synctex.gz`, thư mục tạm/config cục bộ.
- Lưu bản chẩn đoán `Deep_Learning/chuong1.tex`; không sửa/copy văn xuôi vào reference.
- Skill và plan chỉ trỏ bằng path tương đối trong skill folder. Không để đường dẫn ổ đĩa hay repo gốc làm dependency thực thi. Ghi nguồn gốc và giới hạn sử dụng trong `assets/README.md`; plan lưu trong repo cũng chỉ dùng path tương đối trong `skills/report-writing/assets/` cho nguồn tham khảo.


Tạo `skills/report-writing/references/` thành thư viện hướng dẫn ngắn, nạp theo nhu cầu thay vì nhồi mọi chi tiết vào `SKILL.md`:

- `section-guide.md`: chức năng và câu hỏi của từng phần, biến thể theo loại báo cáo, cách lập page budget từ brief/rubric; không áp giới hạn trang phổ quát khi không có căn cứ.
- `paragraph-patterns.md`: mẫu nguyên bản có chú giải cho mở đầu, vấn đề, mục tiêu, tổng quan tài liệu, phương pháp, kết quả/thảo luận, giới hạn, khuyến nghị, kết luận, chuyển chương; ví dụ yếu để chẩn đoán lỗi. Placeholder phải rõ; không bịa dữ liệu/nguồn.
- `review-checklist.md`: rà cấu trúc, bằng chứng, giọng văn/xưng hô, prose so với bảng/hình, định dạng và bàn giao.

Dùng bản nội bộ `skills/report-writing/assets/diagnostic-samples/Deep_Learning/chuong1.tex` làm đầu vào chẩn đoán cách tổ chức, không sao chép câu chữ. Chỉ gọi điểm yếu khi có dấu hiệu cụ thể; giữ điểm mạnh nếu có. Tham khảo mẫu project và bài tham khảo để nhận diện pattern, không suy luận rubric hay nhân quả từ điểm 8/9. Mọi ví dụ trong reference phải được viết mới, tổng quát và không giả làm kết quả thật.


- Có `skills/report-writing/SKILL.md` hợp lệ, có frontmatter và hướng dẫn thực thi.
- Có workflow từ intake tới bàn giao; mỗi bước nêu rõ quyết định hoặc kiểm tra cần làm.
- Có quy tắc đủ độ sâu: coverage matrix, thin-section audit, mapping objective→evidence/output; không lấy độ dài ví dụ khác làm page target.
- Có thư viện reference riêng cho chức năng từng phần, mẫu đoạn văn có chú giải và checklist QA; skill chỉ dẫn nạp đúng reference theo tác vụ.
- Page budget dựa trên brief/rubric hoặc được ghi rõ là ước lượng có điều kiện; không áp số trang phổ quát.
- Có mẫu phân biệt kết quả với diễn giải, giọng tự nhiên/xưng hô nhất quán, và quy tắc không nhét lập luận vào bảng.
- Có hướng dẫn riêng cho các phần báo cáo phổ biến và biến thể theo loại báo cáo; không biến outline tham khảo thành template bắt buộc.
- Có hướng dẫn riêng cho mục cấu trúc báo cáo/chapter map: mô tả đúng cấu trúc thực tế, vai trò từng chương và mạch nối; không lặp mục lục hoặc hứa nội dung chưa có.
- Có quy tắc cho mở chương/mục, chuyển ý, kết chương; literature synthesis; proposal logic; feasibility/risk/expected results; ethics/limitations; tích hợp và diễn giải bảng/hình.
- Các ngưỡng/khung riêng trong template Big Data không bị trình bày như chuẩn áp dụng cho mọi báo cáo.
- Có quy tắc xưng hô/giọng văn tự nhiên, độ dài, lựa chọn prose/bảng/hình, tránh jargon và trình bày trực quan quá mức.
- Skill hỗ trợ nhiều lĩnh vực và định dạng; không chứa tên môn/đề tài làm mặc định.
- Nêu rõ xử lý khi thiếu rubric, dữ liệu, nguồn hoặc yêu cầu định dạng.
- Không diễn giải điểm 8/9 thành quan hệ nhân quả.
- Tham chiếu nguồn bằng đường dẫn tương đối chính xác; không có link nội bộ hỏng.
- Nội dung tiếng Việt, thuật ngữ/identifier giữ nguyên khi cần.
- Không sửa các file ngoài phạm vi, không commit.

## Rà soát độ sâu từ hai ví dụ

So sánh bản `skills/report-writing/assets/diagnostic-samples/Deep_Learning/chuong1.tex` với báo cáo HUFLIT được người dùng cung cấp. Đánh giá coverage và explanatory depth, không lấy số trang/điểm làm chuẩn. PDF sinh viên là ví dụ tham khảo, không phải rubric; kiểm tra nguồn trước khi mô phỏng tuyên bố/số liệu. Giữ lại điểm mạnh của Deep Learning (câu hỏi thực nghiệm, giới hạn, minh bạch trạng thái file) đồng thời bổ sung coverage matrix, thin-section audit, cách mở rộng bằng bằng chứng/lập luận thay vì padding. Không sửa file ngoài repo.
## 7. Rủi ro và cách giảm

| Rủi ro | Cách giảm |
|---|---|
| Skill quá chung, khó dùng | Dùng hướng dẫn thao tác cho từng phần và checklist trình bày, nhưng giữ quyền thích nghi theo brief. |
| Giọng văn thành khuôn hoặc quá học thuật | Khớp độc giả/ngôn ngữ, tránh boilerplate/jargon, giữ ý tác giả; rà lại như văn bản tự nhiên. |
| Lạm dụng bảng/hình hoặc nhét diễn giải vào bảng | Chọn hình thức theo chức năng; prose cho lập luận/diễn giải, bảng cho dữ liệu có cấu trúc; kiểm tra trực quan dư thừa. |
| Skill thiên lệch theo một báo cáo | Dùng hai nguồn để quan sát; phân loại chi tiết thành ví dụ tùy chọn, không thành luật. |
| Suy đoán tiêu chí chấm | Ghi rõ không có rubric/feedback; chỉ đối chiếu nội dung quan sát được. |
| Bịa hoặc làm tròn dữ liệu | Yêu cầu truy nguồn số liệu, đơn vị, phạm vi và trạng thái đo. |
| Quy tắc định dạng lỗi thời | Ưu tiên template/rubric của người dùng; không áp dụng mặc định nếu chưa xác nhận. |
| Phá hỏng file hiện hữu | Đọc trước; chỉ ghi đúng plan và file skill đích; kiểm tra diff sau ghi. |

## 8. Trạng thái

- [x] Xác nhận hai PDF và `main.tex` tồn tại; trích xuất nội dung PDF và cấu trúc nguồn.
- [x] Ghi plan.
- [x] Tạo skill dùng chung, gồm hướng dẫn viết từng phần, giọng văn/xưng hô, độ gọn và cân bằng bảng/hình.
- [x] Rà soát skill theo yêu cầu bổ sung; không suy luận điểm từ hai báo cáo tham khảo.
- [x] Kiểm tra frontmatter, cấu trúc mục, đường dẫn nguồn và `git diff --check`; không có lỗi whitespace.
- [x] Đối chiếu tiêu chí: hướng dẫn từng phần, giọng văn/xưng hô, gọn chữ, chọn prose/bảng/hình, format workflow và giới hạn suy luận điểm.
- [x] Tạo `references/section-guide.md`, `references/paragraph-patterns.md`, `references/review-checklist.md` với nội dung nguyên bản và hướng dẫn không bịa dữ liệu/nguồn.
- [x] Nối thư viện reference vào `SKILL.md`; phân biệt ví dụ minh họa với luật áp dụng.
- [x] Đọc `skills/report-writing/assets/diagnostic-samples/Deep_Learning/chuong1.tex` làm đầu vào chẩn đoán; không sửa nguồn ngoài phạm vi.
- [x] Kiểm tra liên kết tương đối của ba reference, UTF-8 đọc được, không có NUL/trailing whitespace; `git diff --check` sạch cho file tracked.
- [x] Đóng gói nguồn tham khảo vào `skills/report-writing/assets/`; loại artifact build và path tuyệt đối khỏi dependency skill.
- [x] Kiểm tra asset manifest (19/19 hash khớp), TeX dependency và path tương đối tự chứa.
- [x] Thêm comparative-depth review và cập nhật depth gate vào skill/reference; không sửa file ngoài repo.
- [x] Kiểm tra path nội bộ, manifest và whitespace sau các cập nhật mới nhất.
- [x] Hoàn tất; chưa commit.
