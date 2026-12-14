from pathlib import Path
from pptx import Presentation

BASE = Path(r"D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides")
checks = {
    "PPNCKH_DeCuong_20slides.pptx": [(5, ["Phát biểu vấn đề", "WHAT", "WHO", "WHERE", "WHEN", "WHY", "HOW MUCH", "HOW"]), (18, ["ROI thực tế", "73 giây", "0 đồng cloud"]), (19, ["Dữ liệu", "Năng lực", "Nguồn lực", "Giới hạn & mở rộng", "Giới hạn: 1 seed"])],
    "PPNCKH_DeCuong_15slides.pptx": [(5, ["Phát biểu vấn đề", "WHAT", "WHO", "WHERE", "WHEN", "WHY", "HOW MUCH", "HOW"]), (13, ["ROI thực tế", "73 giây", "0 đồng cloud"]), (14, ["Dữ liệu · năng lực", "Giới hạn: 1 seed"])],
}
for name, specs in checks.items():
    prs = Presentation(str(BASE / name))
    print("====", name, "slides", len(prs.slides))
    for idx, needles in specs:
        slide = prs.slides[idx-1]
        body = "\n".join(sh.text_frame.text for sh in slide.shapes if sh.has_text_frame)
        notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
        blob = body + "\n" + notes
        for needle in needles:
            ok = needle in blob
            print(f"S{idx} {needle!r}:", ok)

