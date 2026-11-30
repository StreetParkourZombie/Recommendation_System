from pathlib import Path

ROOT = Path(r"D:\Master Exers\Big Data\Recomendation_System")


def rep_in(rel, old, new, required=True):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    if old not in s:
        if new in s:
            print("skip applied:", rel, old[:60])
            return
        if required:
            raise AssertionError("MISSING in " + rel + ":\n" + old)
        return
    p.write_text(s.replace(old, new, 1), encoding="utf-8")
    print("applied:", rel, old[:60])


plan = "docs/Project/Main/Presentation/Plans/00_Slide_Plan.md"
rep_in(plan,
'''| W5H2 + chuỗi phát biểu vấn đề | 5 | ✅ |''',
'''| W5H2 + phát biểu vấn đề rõ (thực trạng → hậu quả → hạn chế → giải pháp) | 5 | ✅ |''')
rep_in(plan,
'''- **Hiệu quả dự kiến (định lượng):** giao thức audit chặn **3/3 cặp so sánh** không hợp lệ (tỷ lệ mẫu 25,5×/1,65×/15,4× > ngưỡng 1,2) → tránh kết luận sai trước khi công bố. SLI tính được trong ~2 phút cho split mới.
- **ROI:** chi phí = 1 laptop i7-13620H/32 GB/RTX 4050 6 GB, không cloud; đầu ra = 3 tạo tác (thước đo SLI, cách kiểm tra 3 bước, pipeline chạy lại được) — đạt yêu cầu Bài 03 "đóng góp dạng 2 + 3".''',
'''- **Hiệu quả thực tế (định lượng):** kiểm tra SLI + số người trên 25 triệu dòng mất **73 giây / 3 split**; chặn **3/3 cặp so sánh** lệch **1,65–25,5 lần** (> ngưỡng 1,20) trước khi công bố.
- **ROI thực tế:** chi phí = 1 laptop i7-13620H/32 GB/RTX 4050 6 GB, **0 đồng cloud**; tránh chạy lại pipeline ~55 phút trên cùng GPU; đầu ra = SLI + giao thức 3 bước + pipeline chạy lại được.''')
rep_in(plan,
'''| Giới hạn (nói thẳng) | `local[4]` không phải cụm; container đã gỡ; 5/5 model chạy (SASRec GPU, tập người con); không so CPU/GPU; 1 seed; không Mean±Std; không đo bộ nhớ; không so NDCG giữa split |
| Hướng mở rộng | Sang tập khác (Amazon/Steam); thêm seed; chỉnh SASRec; đo bộ nhớ; nếu có thời gian thêm Friedman/Nemenyi |''',
'''| Giới hạn (nói thẳng) | 1 seed; chưa Mean±Std; SASRec tuning = 0, đánh giá tập người con; `local[4]` không phải cụm; container đã gỡ; chưa Nemenyi; chưa đo "bất ngờ"; không so CPU/GPU ở bảng chất lượng |
| Hướng mở rộng | Sang tập khác (Amazon/Steam); thêm seed; chỉnh SASRec; đo thêm bộ nhớ; hậu kiểm Nemenyi |''')

# Plan.md là hardlink của 00_Slide_Plan.md — xác nhận không sửa riêng.

script = "docs/Project/Main/Presentation/Scripts/Script_ThuyetTrinh_15Slides.md"
rep_in(script,
'''Slide 5''',
'''Slide 5''', required=False)
rep_in(script,
'''- **W5H2:** hỏi đúng thì làm đúng.''',
'''- **W5H2:** phát biểu vấn đề theo thứ tự thực trạng → hậu quả → hạn chế tài liệu → giải pháp; đọc rõ WHAT/WHO/WHERE/WHEN/WHY/HOW MUCH/HOW.''', required=False)
rep_in(script,
'''- **Hiệu quả / ROI:** một phiếu mất khoảng 2 phút; 3/3 cặp chia lệch > 1,20 lần; ROI là tránh kết luận sai, không phải tối ưu điểm số.''',
'''- **Hiệu quả / ROI:** check SLI + số người mất 73 giây / 3 split; chặn 3/3 cặp lệch 1,65–25,5 lần; chi phí 0 đồng cloud, tránh chạy lại ~55 phút trên cùng GPU.''', required=False)

