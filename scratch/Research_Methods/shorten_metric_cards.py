from pathlib import Path

p = Path(r"D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py")
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")

old = '''    ("Xếp hạng", "MRR · NDCG@10 · Hit@10", [
        "MRR = trung bình 1/rank phim đúng đầu tiên.",
        "NDCG@10 = chiết khấu log2(rank+1).",
        "Hit@10 = có ít nhất 1 phim đúng trong top-10.",
    ], ACCENT, BLUE_PALE),
    ("Bổ sung", "Coverage · Novelty · Diversity", [
        "Coverage: phim trong catalog được đề xuất.",
        "Novelty: -log2(xác suất phim trong train).",
        "Diversity: 1 − Jaccard thể loại.",
        "Serendipity: chưa đo, thiếu mô hình mốc.",
    ], TEAL, TEAL_PALE),
    ("Chi phí", "Wall · RAM · VRAM · I/O · task", [
        "Wall = thời gian chạy; RAM = đỉnh tại ranh đổi pha.",
        "VRAM = peak allocated; I/O = đọc/ghi đĩa.",
        "Task = số tác vụ fit/score/eval. FLOP chưa đo.",
    ], ORANGE, ORANGE_PALE),
    ("Kiểm toán", "SLI · số người", [
        "SLI = dòng test cũ hơn lượt mới nhất / dòng test.",
        "Ngưỡng 0,05 / 0,30 do đề tài đặt.",
        "Số người lệch > 1,20 lần thì cấm so điểm.",
    ], NAVY, PAPER),
]
for i, (kicker, title, lines, accent, pale) in enumerate(metrics):
    add_card(s, 0.55 + i * 3.10, 1.42, 2.90, 3.52, accent, pale,
             kicker, title, lines, body_size=16, title_size=17,
             head_h=0.86, body_gap=0.12, body_space_after=4.0,
             name="decor_metric_%d" % i)'''

new = '''    ("Xếp hạng", "MRR · NDCG · Hit", [
        "MRR = 1/rank phim đúng đầu tiên.",
        "NDCG@10 = chiết khấu log2(rank+1).",
        "Hit@10 = có phim đúng trong top-10.",
    ], ACCENT, BLUE_PALE),
    ("Bổ sung", "Coverage · Novelty · Diversity", [
        "Coverage = phim được đề xuất.",
        "Novelty = -log2(xác suất trong train).",
        "Diversity = 1 − Jaccard thể loại.",
        "Serendipity chưa đo.",
    ], TEAL, TEAL_PALE),
    ("Chi phí", "Wall · RAM · VRAM · I/O", [
        "Wall = thời gian chạy.",
        "RAM/VRAM = đỉnh đo được.",
        "I/O = đọc/ghi đĩa; task đếm riêng.",
    ], ORANGE, ORANGE_PALE),
    ("Kiểm toán", "SLI · số người", [
        "SLI = dòng test cũ hơn lượt mới.",
        "Ngưỡng 0,05 / 0,30 do đề tài đặt.",
        "Số người lệch > 1,20 lần thì dừng.",
    ], NAVY, PAPER),
]
for i, (kicker, title, lines, accent, pale) in enumerate(metrics):
    add_card(s, 0.55 + i * 3.10, 1.42, 2.90, 3.52, accent, pale,
             kicker, title, lines, body_size=16, title_size=16,
             head_h=0.86, body_gap=0.12, body_space_after=3.0,
             name="decor_metric_%d" % i)'''

if old not in s:
    raise SystemExit("MISSING metric cards")
p.write_bytes(s.replace(old, new, 1).replace("\n", "\r\n").encode("utf-8"))
print("shortened metric cards")

