from pathlib import Path

p = Path(r"D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py")
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")

old_a1 = '''# ---- A1 ----
s = appendix_slide("Bảng kết quả đầy đủ", "A1")
add_table(s, [
    ["Mô hình", "NDCG t", "NDCG g", "NDCG c", "MRR t", "MRR g", "MRR c",
     "Đa dạng t", "Đa dạng g", "Đa dạng c"],
    ["ItemKNN", "0,2679", "0,1409", "0,0461", "0,4604", "0,2644", "0,0330", "0,7878", "0,7921", "0,7891"],
    ["ALS", "0,2581", "0,1332", "0,0469", "0,4342", "0,2491", "0,0328", "0,7440", "0,7351", "0,7472"],
    ["SASRec + CE", "0,1570", "0,1596", "0,0904", "0,2979", "0,3041", "0,0672", "0,7190", "0,7564", "0,7221"],
    ["MostPopular", "0,0852", "0,0455", "0,0183", "0,1751", "0,0964", "0,0123", "0,7648", "0,7883", "0,7648"],
    ["Random", "0,0003", "0,0009", "0,0001", "0,0009", "0,0023", "0,0001", "0,8410", "0,8296", "0,8400"],
    ["ItemKNN − ALS", "+0,0098", "+0,0077", "−0,0008", "+0,0262", "+0,0153", "+0,0002", "+0,0438", "+0,0570", "+0,0419"],
], 0.35, 1.42, 12.62, 3.42,
    col_widths=[1.7, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.3, 1.3, 1.3],
    header_size=12, body_size=12, name="decor_a1_table")
add_banner(s, 0.35, 5.10, 12.62, 0.92,
           "t = trộn ngẫu nhiên · g = theo mốc thời gian · c = giữ lượt cuối. "
           "Đa dạng@10 = trung bình 1 − Jaccard(bộ thể loại) trên 5.000 "
           "người.\\nRandom có độ đa dạng cao nhất mà NDCG ≈ 0 → đa dạng "
           "không đồng nghĩa tốt. Bất ngờ (serendipity) chưa đo.",
           fill=PAPER, size=13, color=DARK, name="decor_a1_footer")
notes(s, "Nguồn runs/20261126_134605.../comparison.json, năm summary tương ứng "
          "(SASRec run 20261126_122314...). Mỗi split tính trên tập người đủ điều kiện "
          "riêng; không so chéo giữa các split như phép thử ghép cặp.")
'''

new_a1 = '''# ---- A1 ----
s = appendix_slide("Bảng kết quả đầy đủ", "A1")
add_table(s, [
    ["Mô hình", "NDCG t/g/c", "MRR t/g/c", "Hit t/g/c",
     "Cover t/g/c", "Novel t/g/c", "Div t/g/c"],
    ["ItemKNN", "0,2679/0,1409/0,0461", "0,4604/0,2644/0,0330", "0,7255/0,4817/0,0898", "0,036/0,016/0,028", "9,23/9,45/9,29", "0,788/0,792/0,789"],
    ["ALS", "0,2581/0,1332/0,0469", "0,4342/0,2491/0,0328", "0,7465/0,4911/0,0942", "0,042/0,058/0,047", "9,96/10,84/10,10", "0,744/0,735/0,747"],
    ["SASRec + CE", "0,1570/0,1596/0,0904", "0,2979/0,3041/0,0672", "0,6244/0,5787/0,1674", "0,102/0,073/0,089", "10,89/12,05/10,93", "0,719/0,756/0,722"],
    ["MostPopular", "0,0852/0,0455/0,0183", "0,1751/0,0964/0,0123", "0,4546/0,2425/0,0384", "0,0002/0,0003/0,0002", "8,49/8,42/8,49", "0,765/0,788/0,765"],
    ["Random", "0,0003/0,0009/0,0001", "0,0009/0,0023/0,0001", "—", "—", "20,92/20,18/21,08", "0,841/0,830/0,840"],
], 0.35, 1.40, 12.62, 3.24,
    col_widths=[1.8, 2.0, 2.0, 2.0, 1.9, 1.6, 1.6],
    header_size=11.5, body_size=10.5, name="decor_a1_table")
add_banner(s, 0.35, 4.76, 12.62, 1.30,
           "t = trộn ngẫu nhiên · g = theo mốc thời gian · c = giữ lượt cuối. "
           "Hit@10 = ít nhất một phim đúng; Coverage = phim trong catalog được đề xuất; "
           "Novelty@10 = -log2(xác suất phim trong train); Diversity@10 = 1 − Jaccard thể loại.\\n"
           "Random có Diversity cao nhất mà NDCG ≈ 0 → đa dạng không đồng nghĩa tốt. "
           "Serendipity chưa đo: cần recommender mốc mà đề tài không có.",
           fill=PAPER, size=12, color=DARK, name="decor_a1_footer")
notes(s, "Nguồn runs/20261126_134605.../comparison.json, năm summary tương ứng "
          "(SASRec run 20261126_122314...). Hit/Coverage/Novelty/Diversity lấy trực tiếp "
          "từ comparison.json. Random không có Hit/Coverage trong file, ghi '—'. "
          "Mỗi split tính trên tập người đủ điều kiện riêng; không so chéo giữa các split "
          "như phép thử ghép cặp.")
'''

if old_a1 not in s:
    raise SystemExit("MISSING A1 block")
s = s.replace(old_a1, new_a1, 1)

old_a3_note = '''          "Bảng dưới: benchmark_gpu_cost_20261125_224924, 15/15 COMPLETED, 5 mô hình × 3 split "
          "trên cùng RTX 4050. benchmark_wall_seconds = 1015,43 là thời gian session resume, "
          "không phải tổng 2 session. RAM lấy tại ranh giới phase; VRAM là peak allocated; "
          "4 baseline dùng implementation GPU mới chỉ để đo chi phí, ItemKNN dùng item-blocked "
          "sparse co-count block=2048, không phải scipy canonical. ndcg10_probe chỉ sanity "
          "check; NDCG canonical vẫn ở comparison.json. Không so bảng này với runtime CPU "
          "ở bảng trên.")'''

new_a3_note = '''          "Bảng dưới: benchmark_gpu_cost_20261125_224924, 15/15 COMPLETED, 5 mô hình × 3 split "
          "trên cùng RTX 4050. benchmark_wall_seconds = 1015,43 là thời gian session resume, "
          "không phải tổng 2 session. RAM lấy tại ranh giới phase; VRAM là peak allocated "
          "của model_total, thấp hơn đỉnh từng pha (ItemKNN fit LOO 13.272,09 MiB). "
          "Chưa có Latency P99, throughput chuẩn TPS/FPS và FLOP: file chỉ có wall/CPU/RAM/VRAM/I/O. "
          "Score phase bảng trên cho phép tính trung bình ms/người cho 4 baseline, riêng SASRec "
          "score ≈ 0 nên không suy throughput từ đó. 4 baseline dùng implementation GPU mới "
          "chỉ để đo chi phí, ItemKNN dùng item-blocked sparse co-count block=2048, không phải "
          "scipy canonical. ndcg10_probe chỉ sanity check; NDCG canonical vẫn ở comparison.json. "
          "Không so bảng này với runtime CPU ở bảng trên.")'''

if old_a3_note not in s:
    raise SystemExit("MISSING A3 notes block")
s = s.replace(old_a3_note, new_a3_note, 1)

p.write_bytes(s.replace("\n", "\r\n").encode("utf-8"))
print("patched A1 values and A3 caveat")

