from pathlib import Path

P = Path(r"D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py")
s = P.read_text(encoding="utf-8")


def rep(old, new):
    global s
    if old not in s:
        if new in s:
            print("skip applied:", old[:70])
            return
        raise AssertionError("MISSING:\n" + old)
    s = s.replace(old, new, 1)
    print("applied:", old[:70])


rep(
'''add_card(s, 0.55, 1.38, 6.05, 2.32, ACCENT, BLUE_PALE,
         "ROI thực tế", "Đổi chi phí lấy kết luận đúng", [
             "Chi phí: laptop RTX 4050, không cloud.",
             "Đo cùng GPU: SASRec 1.269,7 s; ALS 382,7 s.",
             "Đầu ra: SLI + giao thức + pipeline.",
             "Lợi: chặn 3/3 cặp lệch > 1,20 lần.",
         ], body_size=17, title_size=20, body_space_after=3.0,
         head_h=0.64, body_gap=0.10, name="decor_roi")
''',
'''add_card(s, 0.55, 1.38, 6.05, 2.32, ACCENT, BLUE_PALE,
         "ROI thực tế", "Kiểm tra 73 giây, chặn chạy sai", [
             "Check SLI + số người: 73 giây / 3 split.",
             "Tránh chạy lại 55 phút trên cùng GPU.",
             "Chặn 3/3 cặp lệch 1,65–25,5 lần.",
             "Chi phí: 1 laptop, 0 đồng cloud.",
         ], body_size=17, title_size=20, body_space_after=3.0,
         head_h=0.64, body_gap=0.10, name="decor_roi")
''')
rep(
'''notes(s, "ROI thực tế: chi phí là phần cứng có sẵn + thời gian chạy đo được "
         "trên cùng RTX 4050 (gpu_cost_20261125_224924): SASRec 1.269,7 s, "
         "ItemKNN 1.204,8 s, ALS 382,7 s, Random 441,1 s, MostPopular 0,91 s "
         "cho 3 split; RAM/VRAM/đĩa/task có trong A3. Lợi ích là chặn 3/3 cặp "
         "so người lệch > 1,20 lần, tránh công bố kết luận sai. Đây là ROI "
         "kiểm toán, không phải tối ưu điểm số hay tiết kiệm tiền. Kế hoạch "
         "5 mốc đến 06/2027; RQ5 sang tập khác, không cam kết trong đề cương.")
''',
'''notes(s, "ROI tính bằng thời gian: bước kiểm tra SLI + số người trên 25 triệu "
         "dòng mất 73 giây cho 3 split (manifest run 20261115_233616_05). Chặn "
         "3/3 cặp so người lệch 1,65–25,5 lần, ngưỡng 1,20 — tránh công bố "
         "kết luận sai và tránh chạy lại pipeline. Chạy lại 5 mô hình trên cùng "
         "RTX 4050 mất 3.299,28 s (~55 phút), trong đó SASRec 1.269,7 s, "
         "ItemKNN 1.204,8 s, ALS 382,7 s, Random 441,1 s, MostPopular 0,91 s "
         "(gpu_cost_20261125_224924). Chi phí tiền = 0 đồng cloud; phần cứng "
         "laptop i7/32 GB/RTX 4050 6 GB có sẵn. Đây là ROI kiểm toán, không "
         "phải tối ưu điểm số. Kế hoạch 5 mốc đến 06/2027; RQ5 sang tập khác.")
''')

P.write_text(s, encoding="utf-8")
print("WROTE", P)

