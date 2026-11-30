from pathlib import Path
from pptx import Presentation

ROOT = Path(r"D:\Master Exers\Big Data\Recomendation_System")
rel = "docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_15slides.pptx"
prs = Presentation(str(ROOT / rel))
text = ""
for slide in prs.slides:
    for shape in slide.shapes:
        if getattr(shape, "has_table", False) and shape.table is not None:
            for row in shape.table.rows:
                text += "\n" + " | ".join(c.text for c in row.cells)
        if getattr(shape, "has_text_frame", False):
            text += "\n" + shape.text_frame.text
    if slide.has_notes_slide:
        text += "\n" + slide.notes_slide.notes_text_frame.text
for s in ["CORE A*", "9 bài CORE A*/A", "Wang et al. TOIS 2022 (Q1)", "Abdollahpouri et al. TOIS 2023 (Q1)"]:
    print("STALE", repr(s), s in text)
for s in ["5", "bài RecSys CORE A", "Ji et al., TOIS 41(3), 2023", "Daniil et al., TORS 2(1), 2024"]:
    print("PRESENT", repr(s), s in text)

