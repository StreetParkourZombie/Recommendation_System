from pathlib import Path

ROOT = Path(r"D:\Master Exers\Big Data\Recomendation_System")
plan1 = ROOT / "docs/Project/Main/Presentation/Plans/00_Slide_Plan.md"
plan2 = ROOT / "docs/Project/Main/Presentation/Plans/Plan.md"
script = ROOT / "docs/Project/Main/Presentation/Scripts/Script_ThuyetTrinh_15Slides.md"

def rep(path, old, new):
    s = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if old not in s:
        if new in s:
            print("skip applied:", path.name, old[:50])
            return
        raise SystemExit("MISSING in " + str(path) + ": " + old[:80])
    path.write_bytes(s.replace(old, new, 1).replace("\n", "\r\n").encode("utf-8"))
    print("applied:", path.name, old[:50])

old_title = "| 15 | Cách đo rò rỉ và độ đúng — SLI + NDCG@10 | C3 45% | `08` §1, `Metrics.md` |"
new_title = "| 15 | Bộ độ đo: đúng/phủ/chi phí — MRR·NDCG·Hit, Coverage·Novelty·Diversity, SLI, wall/RAM/VRAM/I/O/task | C3 45% | `raw_04` §RecSys, `raw_03` §biến số, `Metrics.md` |"
for p in (plan1, plan2):
    rep(p, old_title, new_title)

old_a1 = "- **A1** — Bảng kết quả đầy đủ 5 mô hình × 3 split × 10 cột (NDCG/MRR/Đa dạng)."
new_a1 = "- **A1** — Bảng kết quả đầy đủ 5 mô hình × 3 split: NDCG/MRR/Hit/Coverage/Novelty/Diversity. Serendipity chưa đo."
for p in (plan1, plan2):
    rep(p, old_a1, new_a1)

old_old = "| 15 | Chỉ số: SLI + NDCG | 2 thẻ công thức, 3 ngưỡng SLI | 22 |"
new_old = "| 15 | Chỉ số: SLI + NDCG + MRR/Hit/Coverage/Novelty/Diversity + chi phí | 4 thẻ công thức, 3 ngưỡng SLI | 22 |"
for p in (plan1, plan2):
    rep(p, old_old, new_old)

rep(script,
'''## Slide 15 — Cách đo rò rỉ và độ đúng

**Nói:** "SLI tương đối lấy từng user: trong số dòng test của user đó, có bao nhiêu dòng cũ hơn lượt mới nhất mà mô hình từng thấy. Cùng timestamp thì không tính là rò rỉ; dùng dấu nhỏ hơn. Công thức: SLI_u = số dòng test rò rỉ của u chia số dòng test của u; SLI là trung bình trên mọi user. Ba ngưỡng: dưới 0,05 an toàn, 0,05 đến 0,30 nhẹ, từ 0,30 nặng. Độ đúng dùng NDCG@10 = DCG chia IDCG, chiết khấu log₂(rank+1)."

**Khái niệm:** Công thức toàn cục SLI_global lấy mốc T_max của toàn train, cho kết quả ngược ở giữ lượt cuối. Ngưỡng 0,05 / 0,30 do đề tài chọn từ số liệu đo được, không phải chuẩn công bố. TOIS 41(3) không đưa công thức SLI.''',
'''## Slide 15 — Bộ độ đo: đúng, phủ, chi phí

**Nói:** "Bốn nhóm. Xếp hạng: MRR là 1/rank phim đúng đầu tiên, NDCG@10 chiết khấu log₂(rank+1), Hit@10 là có phim đúng trong top-10. Bổ sung: Coverage là phim được đề xuất, Novelty là -log2(xác suất phim trong train), Diversity là 1 − Jaccard thể loại. Serendipity chưa đo vì thiếu mô hình mốc. Chi phí: wall, RAM, VRAM, I/O, task; Latency P99, throughput TPS/FPS và FLOP chưa đo. Kiểm toán: SLI lấy dòng test cũ hơn lượt mới nhất của chính người đó, ngưỡng 0,05 / 0,30 do đề tài đặt; số người lệch quá 1,20 lần thì dừng."

**Khái niệm:** Theo bài 04, RecSys cần MRR, NDCG@k, Diversity, Novelty, Serendipity; bài 03 thêm VRAM/CPU/thời gian khi phù hợp đề tài. Giá trị cụ thể nằm ở A1 và A3. Ngưỡng SLI là đề tài tự đặt, không phải chuẩn TOIS 41(3).''')

