from pathlib import Path
from pptx import Presentation

ROOT = Path(r"D:\Master Exers\Big Data\Recomendation_System")
REL = ROOT / "docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_20slides.pptx"
OUT = ROOT / "docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_20slides.extracted.txt"

lines = []
for i, slide in enumerate(Presentation(str(REL)).slides, 1):
    lines.append(f"===== SLIDE {i} =====")
    for shape in slide.shapes:
        if getattr(shape, "has_table", False) and shape.table is not None:
            for row in shape.table.rows:
                lines.append(" | ".join(c.text for c in row.cells))
        if getattr(shape, "has_text_frame", False) and shape.text_frame.text.strip():
            lines.append(shape.text_frame.text)
    if slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip():
        lines.append("--- NOTES ---")
        lines.append(slide.notes_slide.notes_text_frame.text)
    lines.append("")
OUT.write_text("\n".join(lines), encoding="utf-8")
print("rewrote", OUT.name, OUT.stat().st_size)

