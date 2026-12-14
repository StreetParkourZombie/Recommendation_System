from pathlib import Path
from pptx import Presentation

base = Path(r"D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides")
for name in ["PPNCKH_DeCuong_20slides.pptx", "PPNCKH_DeCuong_15slides.pptx", "PPNCKH_DeCuong_15slides_Self-Adjustion.pptx"]:
    p = base / name
    print("====", name, "exists", p.exists())
    if not p.exists():
        continue
    try:
        prs = Presentation(str(p))
        print("slides", len(prs.slides))
        for idx in (5, 18, 19):
            if idx <= len(prs.slides):
                texts = []
                for sh in prs.slides[idx-1].shapes:
                    if sh.has_text_frame and sh.text_frame.text.strip():
                        texts.append(sh.text_frame.text.strip().replace("\n", " / "))
                    if sh.has_table:
                        texts.append("[TABLE] " + " || ".join(" | ".join(c.text for c in row.cells) for row in sh.table.rows))
                print(f"S{idx}:", " ; ".join(texts)[:900])
    except Exception as exc:
        print("ERR", repr(exc))

