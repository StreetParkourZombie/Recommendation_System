# -*- coding: utf-8 -*-
from io import open
from pathlib import Path

P = Path(r"D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py")
text = P.read_text(encoding="utf-8")

REPLACEMENTS = [
    (
        'notes(s, "Số NDCG lấy từ',
        'kiểm định ở A2.")',
        'notes(s, "Số NDCG lấy từ runs/20261126_134605.../comparison.json (SASRec sau sửa target: "\n'
        '          "run 20261126_122314...). Mỗi split tính trên đúng tập người đủ điều kiện của "\n'
        '          "split đó, nên không được coi là so sánh ghép cặp giữa các split. ItemKNN dẫn "\n'
        '          "random, SASRec dẫn temporal và LOO; ALS vs ItemKNN LOO p = 0,153, CI chứa 0. "\n'
        '          "Mới 1 seed, tuning 0, eval subset; không báo Mean±Std. Bảng đầy đủ 10 cột ở A1; "\n'
        '          "20 cặp kiểm định ở A2.")',
    ),
    (
        'notes(s, "Nguồn runs/20261120_012944.../comparison.json và năm summary "',
        'so chéo giữa các split như phép thử ghép cặp.")',
        'notes(s, "Nguồn runs/20261126_134605.../comparison.json, năm summary tương ứng "\n'
        '          "(SASRec run 20261126_122314...). Mỗi split tính trên tập người đủ điều kiện "\n'
        '          "riêng; không so chéo giữa các split như phép thử ghép cặp.")',
    ),
    (
        'notes(s, "Nguồn runs/20261118_151202_12_paired_stats_9b864f59/outputs/"',
        '773,127; Nemenyi chưa chạy.")',
        'notes(s, "Nguồn runs/20261126_134612_12_paired_stats_54c01e2b/outputs/"\n'
        '          "paired_stats.json. Friedman riêng: chi2 = 7017,283 / 4205,956 / "\n'
        '          "773,127; Nemenyi chưa chạy.")',
    ),
]

for start_marker, end_marker, replacement in REPLACEMENTS:
    count = text.count(start_marker)
    if count != 1:
        raise SystemExit("Expected one start marker: %r (found %d)" % (start_marker[:60], count))
    start = text.index(start_marker)
    end = text.index(end_marker, start) + len(end_marker)
    old = text[start:end]
    if "20261126_" in old:
        print("SKIP", start_marker[:60])
        continue
    text = text[:start] + replacement + text[end:]
    print("OK", start_marker[:60])

if "Số thật 20/11/2026 · NDCG@10" in text:
    text = text.replace("Số thật 20/11/2026 · NDCG@10", "Số thật 26/11/2026 · NDCG@10")
    print("OK title date")
else:
    print("SKIP title date")

P.write_text(text, encoding="utf-8", newline="")
print("DONE")
