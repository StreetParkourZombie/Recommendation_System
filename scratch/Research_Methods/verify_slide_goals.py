import sys
from pathlib import Path

from pptx import Presentation

sys.path.insert(0, r"D:\Master Exers\Big Data\Recomendation_System\scripts")
from generate_slides import _para_metrics

p = Path(r"D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion.pptx")
prs = Presentation(str(p))
print("slides", len(prs.slides))
s = prs.slides[8]
overflow = False
for sh in s.shapes:
    if not getattr(sh, "has_text_frame", False) or not sh.text.strip():
        continue
    if sh.name in {"TextBox 3", "TextBox 10"}:
        print("SKIP existing chrome", sh.name, repr(sh.text[:80]))
        continue
    tf = sh.text_frame
    width = sh.width / 12700.0 - (tf.margin_left or 0) / 12700.0 - (tf.margin_right or 0) / 12700.0
    height = sh.height / 12700.0 - (tf.margin_top or 0) / 12700.0 - (tf.margin_bottom or 0) / 12700.0
    need = _para_metrics(tf, width)
    status = "OK"
    if need > height + 0.6:
        status = "OVERFLOW"
        overflow = True
    print(status, sh.name, "need", round(need, 1), "avail", round(height, 1), "text", repr(sh.text[:110]))
if len(prs.slides) != 20:
    overflow = True
raise SystemExit(1 if overflow else 0)
