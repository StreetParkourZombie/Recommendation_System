from pathlib import Path
from pptx import Presentation

p = Path(r"D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\References\[NCKH] Slide thuyết trình Final.pptx")
prs = Presentation(str(p))
print("SLIDES", len(prs.slides))
for i, slide in enumerate(prs.slides, 1):
    print(f"\n===== SLIDE {i} =====")
    for j, shape in enumerate(slide.shapes, 1):
        if shape.has_text_frame:
            txt = "\n".join(par.text for par in shape.text_frame.paragraphs).strip()
            if txt:
                print(f"[S{i}.{j}] {txt}")
        if shape.has_table:
            print(f"[TABLE S{i}.{j}]")
            for row in shape.table.rows:
                print(" | ".join(cell.text.replace("\n", " / ") for cell in row.cells))
    if slide.has_notes_slide:
        notes = slide.notes_slide.notes_text_frame.text.strip()
        if notes:
            print(f"[NOTES S{i}] {notes}")

