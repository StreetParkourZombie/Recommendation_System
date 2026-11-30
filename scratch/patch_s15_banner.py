from pathlib import Path
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py')
s=p.read_text(encoding='utf-8').replace('\r\n','\n')
old='"Chưa đo: Precision/Recall/F1/AUC vì bài toán là top-k không phải "\n           "phân loại; chưa đo Serendipity và FLOP.",'
new='"Chưa đo: Precision/Recall/F1/AUC, Latency P99, TPS/FPS, FLOP; "\n           "Serendipity thiếu mô hình mốc.",'
if old not in s: raise SystemExit('MISSING banner text')
p.write_bytes(s.replace(old,new,1).replace('\n','\r\n').encode('utf-8'))
print('patched S15 banner')

