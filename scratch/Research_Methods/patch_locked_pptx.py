from pathlib import Path
from pptx import Presentation
import shutil

ROOT = Path(r"D:\Master Exers\Big Data\Recomendation_System")


def patch_para(para, pairs):
    joined = "".join(r.text for r in para.runs)
    if not joined:
        return
    new = joined
    for old, target in pairs:
        new = new.replace(old, target)
    if new != joined:
        if not para.runs:
            para.add_run()
        para.runs[0].text = new
        for r in para.runs[1:]:
            r.text = ""


def patch_shape(shape, pairs):
    if getattr(shape, "has_table", False) and shape.table is not None:
        for row in shape.table.rows:
            for cell in row.cells:
                for p in cell.text_frame.paragraphs:
                    patch_para(p, pairs)
    if getattr(shape, "has_text_frame", False):
        for p in shape.text_frame.paragraphs:
            patch_para(p, pairs)


rel = "docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_15slides_Self-Adjustion.pptx"
src = ROOT / rel
tmp = ROOT / "scratch" / "Self-Adjustion.patched.pptx"
patches = {
    6: [
        ("ACM TOIS / TORS (Trans. Information Systems, Rec. Systems) | Q1 | A | 4",
         "ACM TOIS / TORS | Q1: TOIS only | 4"),
        ("ACM RecSys ('25, '26, '23, '21, '20) | Q1 | A* | 5",
         "ACM RecSys ('20/'21/'23/'25/'26) | CORE A (2020: B) | 5"),
        ("ACM SIGIR '23 | Q1 | A* | 1", "ACM SIGIR '23 | Q1 (tài liệu cũ) | chưa verify | 1"),
        ("Springer UMAI 2024 / J. Big Data 2019 | Q1 | —/C | 2",
         "Springer UMAI 2024 / J. Big Data 2019 | Q1 (tài liệu cũ) | không CORE rank / C | 2"),
        ("9 bài CORE A*/A", "5 bài RecSys CORE A hiện hành"),
        ("(4) tra SCImago + CORE;", "(4) tra CORE cho hội nghị;"),
        ("Kết quả: 14 bài, tất cả ≥ Q1 hoặc CORE B, 9 bài A*/A.",
         "Kết quả: 14 bài bản nhà xuất bản; 5 bài RecSys có CORE A hiện hành; tạp chí không có CORE rank; SJR Q1 chỉ theo tài liệu cũ."),
    ],
    7: [
        ("Wang et al. TOIS 2022 (Q1)", "Ji et al., TOIS 41(3), 2023"),
        ("Abdollahpouri et al. TOIS 2023 (Q1)", "Daniil et al., TORS 2(1), 2024"),
        ("Chen et al. RecSys '25 (A*)", "Gusak et al., RecSys '25 (CORE A)"),
        ("RecSys '26 (A*)", "Parajuli et al., RecSys '26 (CORE A)"),
        ("RecSys '20 (A*)", "Meng et al., RecSys '20 (CORE2020 B; hiện A)"),
    ],
    15: [
        ('H. Abdollahpouri et al., "Reproducing Popularity Bias in Recommendation: The Effect of Evaluation Strategies," ACM Trans. Recomm. Syst., 2(1), Art. 5, 2023.',
         'S. Daniil et al., "Reproducing Popularity Bias in Recommendation: The Effect of Evaluation Strategies," ACM Trans. Recomm. Syst., 2(1), Art. 5, 2024.'),
    ],
}

prs = Presentation(str(src))
for idx, pairs in patches.items():
    slide = prs.slides[idx - 1]
    for shape in slide.shapes:
        patch_shape(shape, pairs)
    if slide.has_notes_slide:
        for para in slide.notes_slide.notes_text_frame.paragraphs:
            patch_para(para, pairs)
prs.save(str(tmp))
shutil.copy2(str(tmp), str(src))
src.write_bytes(src.read_bytes())  # force rewrite timestamp
print("patched", rel, src.stat().st_size)

