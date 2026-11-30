from pptx import Presentation
from pathlib import Path
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion_WithLinks.pptx')
prs=Presentation(str(p))
print('slides',len(prs.slides))
for i,s in enumerate(prs.slides,1):
    texts=[]
    for sh in s.shapes:
        if sh.has_text_frame and sh.text.strip(): texts.append(sh.text.strip().split('\n')[0])
        if sh.has_table:
            for c in sh.table.rows[0].cells: texts.append('[T]'+c.text.strip())
    print(i, ' | '.join(texts)[:200])

