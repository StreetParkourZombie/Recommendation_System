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


# ---- S5: them phát biểu vấn đề theo đúng tựa bài HD slide 5 ----
rep(
'''s = add_slide("6 câu hỏi của bài toán", "Hỏi đúng thì làm đúng")
questions = [
    ("Cái gì?", "Chia dữ liệu", ["Trộn, cắt theo thời gian,", "giữ lượt cuối."], ACCENT, BLUE_PALE),
    ("Ai?", "Ai bị ảnh hưởng", ["Người đọc kết quả gợi ý.", "Người có ít phim dễ bị che."], TEAL, TEAL_PALE),
    ("Khi nào?", "Phạm vi", ["Phim 1995–2019, chạy Spark.", "Nghiên cứu 11/2026–06/2027."], ORANGE, ORANGE_PALE),
    ("Vì sao?", "Lý do", ["Chia sai thì điểm phóng đại.", "Chọn nhầm mô hình."], NAVY, PAPER),
    ("Bao nhiêu?", "Mức chênh", ["ALS 0,2581 → 0,0469.", "Giảm 5,5 lần."], ACCENT, BLUE_PALE),
    ("Làm sao?", "Cách kiểm tra", ["Rò rỉ → số người → điểm số.", "3 cách chia × 5 mô hình."], TEAL, TEAL_PALE),
]
''',
'''s = add_slide("Phát biểu vấn đề: 6 câu hỏi", "Thực trạng → hậu quả → hạn chế → giải pháp")
questions = [
    ("Cái gì? · WHAT", "Chia dữ liệu", ["Trộn, cắt theo thời gian,", "giữ lượt cuối."], ACCENT, BLUE_PALE),
    ("Ai? · WHO", "Ai bị ảnh hưởng", ["Người đọc kết quả gợi ý.", "Người có ít phim dễ bị che."], TEAL, TEAL_PALE),
    ("Ở đâu / khi nào? · WHERE/WHEN", "Phạm vi", ["Phim 1995–2019, chạy Spark.", "Nghiên cứu 11/2026–06/2027."], ORANGE, ORANGE_PALE),
    ("Vì sao? · WHY", "Nguyên nhân", ["Chia sai thì điểm phóng đại.", "Chọn nhầm mô hình."], NAVY, PAPER),
    ("Bao nhiêu? · HOW MUCH", "Thiệt hại định lượng", ["ALS 0,2581 → 0,0469.", "Giảm 5,5 lần."], ACCENT, BLUE_PALE),
    ("Làm sao? · HOW", "Giải pháp", ["Rò rỉ → số người → điểm số.", "3 cách chia × 5 mô hình."], TEAL, TEAL_PALE),
]
''')
rep(
'''add_banner(s, 0.55, 6.02, 12.15, 0.56,
           "Chuỗi câu chuyện: thực trạng → hậu quả → tài liệu chưa giải quyết "
           "→ đề tài làm gì.",
           fill=PAPER, size=15, color=GREY, name="decor_problem_banner")
notes(s, "W5H2. Thực trạng: đa số bài dùng random hoặc giữ cuối. Hậu quả: "
         "điểm phóng đại và thứ hạng có thể đảo. Giải pháp: phiếu chẩn đoán "
         "gồm SLI + số người + kết luận.")
''',
'''add_banner(s, 0.55, 6.02, 12.15, 0.56,
           "Phát biểu vấn đề: thực trạng → hậu quả → hạn chế của tài liệu "
           "→ giải pháp: phiếu chẩn đoán SLI + số người + kết luận.",
           fill=PAPER, size=15, color=GREY, name="decor_problem_banner")
notes(s, "W5H2 + phát biểu vấn đề theo HD. Thực trạng: random chiếm đa số, "
         "giữ cuối vẫn bị đọc nhầm. Hậu quả: ALS 0,2581 xuống 0,0469 khi đổi "
         "cách chia (5,5 lần); thứ hạng có thể đảo. Hạn chế tài liệu: chưa có "
         "SLI theo từng người trên Big Data. Giải pháp: phiếu chẩn đoán gồm "
         "SLI + số người + kết luận.")
''')

# ---- S18: ROI thực tế bằng chi phí đo được, bỏ cảm giác '2 phút' ----
rep(
'''add_card(s, 0.55, 1.38, 6.05, 2.32, ACCENT, BLUE_PALE,
         "Hiệu quả", "Cách làm chặn sai sớm", [
             "Một phiếu mất khoảng 2 phút.",
             "3/3 cặp chia lệch > 1,20 lần.",
             "Có 3 kết quả: SLI, giao thức, pipeline.",
             "Chỉ nói 'điểm cao hơn trên mẫu khác'.",
         ], body_size=17, title_size=20, body_space_after=3.0,
         head_h=0.64, body_gap=0.10, name="decor_roi")
''',
'''add_card(s, 0.55, 1.38, 6.05, 2.32, ACCENT, BLUE_PALE,
         "ROI thực tế", "Đổi chi phí lấy kết luận đúng", [
             "Đầu vào: 1 laptop i7 / 32 GB / RTX 4050 6 GB, không cloud.",
             "Đo cùng GPU: SASRec 1.269,7 s · ItemKNN 1.204,8 s · ALS 382,7 s.",
             "Đầu ra: SLI + giao thức 3 bước + pipeline chạy lại được.",
             "Chặn 3/3 cặp chia lệch > 1,20 lần trước khi công bố.",
         ], body_size=17, title_size=20, body_space_after=3.0,
         head_h=0.64, body_gap=0.10, name="decor_roi")
''')
rep(
'''notes(s, "ROI ở đây là tránh kết luận sai, không phải tối ưu điểm số. "
         "Kế hoạch 5 mốc đến 06/2027. RQ5 sang tập khác để mở rộng, không "
         "cam kết trong đề cương.")
''',
'''notes(s, "ROI thực tế: chi phí là phần cứng có sẵn + thời gian chạy đo được "
         "trên cùng RTX 4050 (gpu_cost_20261125_224924): SASRec 1.269,7 s, "
         "ItemKNN 1.204,8 s, ALS 382,7 s, Random 441,1 s, MostPopular 0,91 s "
         "cho 3 split; RAM/VRAM/đĩa/task có trong A3. Lợi ích là chặn 3/3 cặp "
         "so người lệch > 1,20 lần, tránh công bố kết luận sai. Đây là ROI "
         "kiểm toán, không phải tối ưu điểm số hay tiết kiệm tiền. Kế hoạch "
         "5 mốc đến 06/2027; RQ5 sang tập khác, không cam kết trong đề cương.")
''')

# ---- S19: hạn chế ngắn, đúng 4 nhóm HD trang 11 ----
rep(
'''s = add_slide("Tự đánh giá và giới hạn", "Nói thẳng điều đã làm và chưa làm")
status = [
    ("Dữ liệu", "Hợp lệ", ["Ẩn danh, có nguồn.", "Kiểm tra sha256."], ACCENT, BLUE_PALE),
    ("Kỹ thuật", "Chạy thật", ["PySpark + MapReduce.", "MongoDB + R + Streamlit."], TEAL, TEAL_PALE),
    ("Máy & thời gian", "Rõ ràng", ["RTX 4050 6 GB.", "G1–G5 đến 06/2027."], ORANGE, ORANGE_PALE),
    ("Hướng thêm", "Còn việc", ["Thêm seed, thêm tập.", "Chỉnh SASRec, thêm so sánh."], NAVY, PAPER),
]
''',
'''s = add_slide("Tự đánh giá và giới hạn", "Dữ liệu · kỹ thuật · nguồn lực · phạm vi")
status = [
    ("Dữ liệu", "Hợp lệ", ["MovieLens 25M, ẩn danh.", "Có DOI, kiểm tra sha256."], ACCENT, BLUE_PALE),
    ("Năng lực", "Chạy thật", ["PySpark + MapReduce Java.", "MongoDB + R + Streamlit."], TEAL, TEAL_PALE),
    ("Nguồn lực", "Rõ ràng", ["i7 / 32 GB / RTX 4050, không cloud.", "G1–G5 đến 06/2027."], ORANGE, ORANGE_PALE),
    ("Giới hạn & mở rộng", "Nói thẳng", ["1 seed; local[4] không phải cụm.", "Thêm seed, thêm tập, chỉnh SASRec."], NAVY, PAPER),
]
''')
rep(
'''add_banner(s, 0.55, 3.96, 12.15, 1.72,
           "Giới hạn nói thẳng: local[4] không phải cụm; container MapReduce "
           "đã gỡ; mới 1 seed; không báo Mean±Std.\\n"
           "Không so thời gian CPU với GPU ở bảng chất lượng; đã có benchmark "
           "chi phí riêng trên cùng GPU. Chưa chạy Nemenyi; chưa đo 'bất ngờ' "
           "vì thiếu mô hình mốc.\\n"
           "Không nhận tái lập SOTA đầy đủ. Muốn chắc hơn thì thêm seed, thêm "
           "tập dữ liệu, đo thêm bộ nhớ.",
           fill=ORANGE_PALE, size=15, color=DARK, name="decor_limit_banner")
add_banner(s, 0.55, 5.90, 12.15, 0.58,
           "Bốn nhóm an toàn: dữ liệu · thiết kế · đo lường · thống kê — "
           "mới đáp ứng một phần, cách giảm rủi ro ghi ngay dòng trên.",
           fill=PAPER, size=14, color=GREY, name="decor_validity_banner")
notes(s, "Đưa giới hạn trước khi hội đồng hỏi. Đã đo RAM/VRAM/đĩa ở benchmark "
         "chi phí riêng, nhưng vẫn không overclaim về ổn định hay SOTA "
         "replication.")
''',
'''add_banner(s, 0.55, 3.96, 12.15, 1.72,
           "Giới hạn: 1 seed, chưa báo Mean±Std; SASRec tuning = 0 và chỉ "
           "đánh giá trên tập người con.\\n"
           "local[4] không phải cụm; container MapReduce đã gỡ; chưa chạy "
           "Nemenyi; chưa đo 'bất ngờ' vì thiếu mô hình mốc.\\n"
           "Chỉ so chi phí trên cùng GPU, không so CPU/GPU ở bảng chất lượng; "
           "không nhận tái lập SOTA đầy đủ.",
           fill=ORANGE_PALE, size=15, color=DARK, name="decor_limit_banner")
add_banner(s, 0.55, 5.90, 12.15, 0.58,
           "Cách giảm: thêm seed, thêm tập dữ liệu, đo thêm bộ nhớ; hướng "
           "mở rộng là cross-domain với protocol đã kiểm tra.",
           fill=PAPER, size=14, color=GREY, name="decor_validity_banner")
notes(s, "Tự đánh giá theo đúng 4 ô HD trang 11: dữ liệu hợp lệ, năng lực "
         "chạy thật, nguồn lực rõ, giới hạn nói thẳng. Các con số chi phí có "
         "A3 (cùng RTX 4050); RAM/VRAM/đĩa/task đã đo nhưng không suy ra "
         "độ ổn định hay SOTA replication. Nemenyi chưa chạy, 'bất ngờ' chưa "
         "đo, cross-domain để giai đoạn sau.")
''')

P.write_text(s, encoding="utf-8")
print("WROTE", P)

