from pathlib import Path
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py')
s=p.read_text(encoding='utf-8').replace('\r\n','\n')
start=s.index('# ---- A1 ----')
end=s.index('# ---- A2 ----')
new='''# ---- A1 ----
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
p.write_bytes((s[:start]+new+s[end:]).replace('\n','\r\n').encode('utf-8'))
print('applied A1 by slice')

