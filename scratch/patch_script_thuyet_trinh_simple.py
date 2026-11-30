from pathlib import Path

ROOT = Path(r"D:\Master Exers\Big Data\Recomendation_System")


def rep(rel, old, new):
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    if old not in s:
        if new in s:
            print("skip applied:", rel, old[:70])
            return
        raise AssertionError("MISSING in " + rel + ":\n" + old)
    p.write_text(s.replace(old, new, 1), encoding="utf-8")
    print("applied:", rel, old[:70])


script = "docs/Project/Main/Presentation/Scripts/Script_ThuyetTrinh_15Slides.md"
rep(script,
'''## Slide 5 — Sáu câu hỏi W5H2

**Nói:** "**What**: 3 cách chia tác động đến tín hiệu đo và thiên lệch. **Who**: người đọc kết quả; user xem ít phim dễ bị che. **Where/When**: Spark trên máy cá nhân, phim 1995–2019. **Why**: chia sai → rò rỉ → kết luận sai → chọn sai mô hình. **How much**: ALS 0,2581 khi trộn ngẫu nhiên, 0,0469 khi giữ lượt cuối, chênh 5,5 lần. **How**: 3 cách chia × 5 mô hình × 6 nhóm chỉ số, đọc SLI → số người → điểm."

**Khái niệm:** W5H2 khóa phạm vi, tránh câu hỏi mồ côi. "6 nhóm chỉ số", không phải "6 chỉ số".''',
'''## Slide 5 — Phát biểu vấn đề: 6 câu hỏi W5H2

**Nói:** "**Thực trạng → hậu quả → hạn chế → giải pháp.** What: 3 cách chia đổi tín hiệu đo và thiên lệch. Who: người đọc kết quả; phim ít người chấm bị che. Where/When: Spark cục bộ, MovieLens 25M, phim 1995–2019. Why: chia sai → rò rỉ → kết luận sai. How much: ALS 0,2581 khi trộn, 0,0469 khi giữ cuối, chênh 5,5 lần. How: 3 cách chia × 5 mô hình, đọc SLI → số người → điểm."

**Khái niệm:** W5H2 khóa phạm vi; phát biểu vấn đề đi theo 4 bước. "6 nhóm chỉ số", không phải "6 chỉ số".''')
rep(script,
'''**Nói:** "Cách làm chặn sai sớm: một phiếu mất khoảng 2 phút; 3/3 cặp chia lệch quá 1,20 lần; chỉ được nói 'điểm cao hơn trên mẫu khác'. Kết quả gồm SLI, giao thức 3 bước và pipeline chạy lại được. Rủi ro có dự phòng: mới 1 seed thì nói rõ giới hạn, hạ tầng lỗi thì giữ Spark trên máy, thiếu thời gian thì bỏ RQ5. Kế hoạch: 11/2026 xong 5 mô hình; 01/2027 xong kiểm định; 02/2027 nháp báo cáo; 03/2027 phản biện; 06/2027 bảo vệ."

**Khái niệm:** Ngưỡng 1,20 = max(n1,n2)/min(n1,n2) > 1,20 thì cấm so trực tiếp. ROI ở đây là lợi ích giải thích trên mỗi phút tính. Máy: i7-13620H, 32 GB, RTX 4050 6 GB, không cloud.''',
'''**Nói:** "ROI tính bằng thời gian: kiểm tra SLI + số người mất 73 giây cho 3 split. Chặn 3/3 cặp lệch 1,65–25,5 lần, ngưỡng 1,20 — tránh chạy lại pipeline ~55 phút trên cùng GPU. Chi phí tiền: 0 đồng cloud, dùng laptop i7/32 GB/RTX 4050 6 GB có sẵn. Đầu ra: SLI, giao thức 3 bước, pipeline chạy lại được. Rủi ro có dự phòng: 1 seed thì nói rõ giới hạn, hạ tầng lỗi thì giữ Spark trên máy, thiếu thời gian thì bỏ RQ5. Kế hoạch 5 mốc đến 06/2027."

**Khái niệm:** Ngưỡng 1,20 = max(n1,n2)/min(n1,n2) > 1,20 thì cấm so trực tiếp. ROI ở đây là lợi ích kiểm toán trên mỗi phút tính, không phải tối ưu điểm số.''')
rep(script,
'''**Nói:** "Hợp lệ: dữ liệu ẩn danh, có nguồn, kiểm tra sha256. Chạy thật: PySpark, MapReduce, MongoDB, R, Streamlit. Rõ ràng: RTX 4050 6 GB, G1–G5 đến 06/2027. Giới hạn nói thẳng: local[4] không phải cụm, container MapReduce đã gỡ, mới 1 seed, không báo Mean±Std, không so thời gian CPU với GPU, không đo bộ nhớ, không chạy Nemenyi, chưa đo 'bất ngờ' vì thiếu mô hình mốc."

**Khái niệm:** Bốn nhóm an toàn: dữ liệu, thiết kế, đo lường, thống kê — mới đáp ứng một phần. SASRec đã reproduce 3 split với 1 seed; không có bản nhiều seed.''',
'''**Nói:** "Tự đánh giá 4 nhóm: dữ liệu hợp lệ, năng lực chạy thật, nguồn lực rõ, giới hạn nói thẳng. Giới hạn: 1 seed, chưa Mean±Std; SASRec tuning = 0 và đánh giá tập người con; local[4] không phải cụm; container đã gỡ; chưa Nemenyi; chưa đo 'bất ngờ'; không so CPU/GPU ở bảng chất lượng; không nhận tái lập SOTA đầy đủ. Hướng thêm: nhiều seed, thêm tập, chỉnh SASRec."

**Khái niệm:** SASRec đã chạy 3 split với 1 seed; không có bản nhiều seed. RAM/VRAM/đĩa/task đã đo ở benchmark riêng nhưng không suy ra độ ổn định.''')

