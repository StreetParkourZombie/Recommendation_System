from pptx import Presentation

import sys
prs = Presentation(sys.argv[1])
for i, slide in enumerate(prs.slides, 1):
    out = []
    for shape in slide.shapes:
        if getattr(shape, "has_table", False) and shape.table is not None:
            for row in shape.table.rows:
                out.append(" | ".join(c.text for c in row.cells))
        if getattr(shape, "has_text_frame", False):
            out.append(shape.text_frame.text)
    if slide.has_notes_slide:
        out.append(slide.notes_slide.notes_text_frame.text)
    print("SLIDE", i)
    print("\n".join(out))

import re
text = ""
prs = Presentation('docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_20slides.pptx')
for slide in prs.slides:
    for shape in slide.shapes:
        if getattr(shape, "has_table", False) and shape.table is not None:
            for row in shape.table.rows:
                text += "\n" + " | ".join(c.text for c in row.cells)
        if getattr(shape, "has_text_frame", False):
            text += "\n" + shape.text_frame.text
    if slide.has_notes_slide:
        text += "\n" + slide.notes_slide.notes_text_frame.text
stale = ["Abdollahpouri et al. — TOIS 2023", "TOIS 2023 (Q1)", "CORE A*",
         "9 bài CORE", "ACM TOIS / TORS | Q1 · CORE A", "Shi, TOIS 42(2), 2024"]
for s in stale:
    print("STALE", repr(s), s in text)
for s in ["5", "RecSys CORE A", "Daniil, TORS 2(1), 2024", "Shi, TOIS 42(2), 2023"]:
    print("PRESENT", repr(s), s in text)
