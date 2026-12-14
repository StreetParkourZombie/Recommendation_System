from pathlib import Path

p = Path(r"D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py")
s = p.read_text(encoding="utf-8").replace("\r\n", "\n")

s = s.replace(
'''             kicker, title, lines, body_size=16, title_size=18,
             name="decor_metric_%d" % i)''',
'''             kicker, title, lines, body_size=16, title_size=17,
             head_h=0.86, body_gap=0.12, body_space_after=4.0,
             name="decor_metric_%d" % i)''', 1)

s = s.replace(
'''        "Diversity: 1 − Jaccard thể loại. Serendipity chưa đo.",''',
'''        "Diversity: 1 − Jaccard thể loại.",
        "Serendipity: chưa đo, thiếu mô hình mốc.",''', 1)

p.write_bytes(s.replace("\n", "\r\n").encode("utf-8"))
print("adjusted S15 layout")

