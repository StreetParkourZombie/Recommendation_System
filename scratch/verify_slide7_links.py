from pptx import Presentation
from pathlib import Path
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion_WithLinks.pptx')
prs=Presentation(str(p))
t=next(sh.table for sh in prs.slides[6].shapes if sh.has_table)
for i in range(len(t.rows)):
    c=t.cell(i,3)
    lines=[]
    for pa in c.text_frame.paragraphs:
        for r in pa.runs:
            lines.append((r.text, r.font.size.pt if r.font.size else None, r.hyperlink.address))
    print(i, lines)
print('slides',len(prs.slides))

