from pathlib import Path

p = Path(r"D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py")
raw = p.read_text(encoding="utf-8")
s = raw.replace("\r\n", "\n")
start = s.index("# ---- S15 ----")
end = s.index("# ---- S16 ----")

new = '''# ---- S15 ----
s = add_slide("Bộ độ đo: đúng, phủ, chi phí", "Theo bài 04 · số lấy từ 3 split")
metrics = [
    ("Xếp hạng", "MRR · NDCG@10 · Hit@10", [
        "MRR = trung bình 1/rank phim đúng đầu tiên.",
        "NDCG@10 = chiết khấu log2(rank+1).",
        "Hit@10 = có ít nhất 1 phim đúng trong top-10.",
    ], ACCENT, BLUE_PALE),
    ("Bổ sung", "Coverage · Novelty · Diversity", [
        "Coverage: phim trong catalog được đề xuất.",
        "Novelty: -log2(xác suất phim trong train).",
        "Diversity: 1 − Jaccard thể loại. Serendipity chưa đo.",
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
             kicker, title, lines, body_size=16, title_size=18,
             name="decor_metric_%d" % i)
add_banner(s, 0.55, 5.04, 12.15, 1.38,
           "Đã đo: NDCG/MRR/Hit@10, Coverage, Novelty, Diversity, "
           "SLI, số người, wall, RAM, VRAM, I/O, task.\\n"
           "Chưa đo: Precision/Recall/F1/AUC vì bài toán là top-k không phải "
           "phân loại; chưa đo Serendipity và FLOP.",
           fill=ORANGE_PALE, size=15, color=DARK, name="decor_metric_footer")
notes(s, "Bài 04 trang 11 liệt kê RecSys: MRR, NDCG@k, Diversity, Novelty, "
          "Serendipity. Bài 03 trang 25, 29, 57–58 yêu cầu F1/AUC/Latency/"
          "Throughput/VRAM khi phù hợp đề tài; ở đây thay bằng metric top-k "
          "và benchmark chi phí. SLI_u = |{(u,i,t) trong test(u): t < "
          "t_max(u)}| / |test(u)|; SLI = trung bình trên user. NDCG dùng "
          "log2(rank+1). Novelty@10 = trung bình -log2(pop_train(item)/"
          "positive_train_rows). Diversity@10 = trung bình 1 - Jaccard(bộ "
          "thể loại) trên tối đa 5000 người. Cột values nằm ở A1; chi phí "
          "nằm ở A3. Ngưỡng SAFE/WARN/BLOCK là đề tài tự đặt, không phải "
          "chuẩn TOIS 41(3).")

'''
s = s[:start] + new + s[end:]
p.write_bytes(s.replace("\n", "\r\n").encode("utf-8"))
print("applied S15 via slice")
