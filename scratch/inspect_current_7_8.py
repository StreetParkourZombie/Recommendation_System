from pptx import Presentation
from pathlib import Path
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion.pptx')
prs=Presentation(str(p))
print('slides',len(prs.slides))
for si in (6,7):
 print('===== slide',si+1,'=====')
 for sh in prs.slides[si].shapes:
  if sh.has_table:
   t=sh.table
   print('table',sh.name,len(t.rows),len(t.columns),'widths',[round(c.width/914400,2) for c in t.columns],'heights',[round(r.height/914400,2) for r in t.rows])
   for ri,row in enumerate(t.rows):
    print(' ROW',ri,' || '.join(c.text.replace('\n',' / ') for c in row.cells))
    if si==7 and ri in (0,1):
     for ci,c in enumerate(row.cells):
      for pa in c.text_frame.paragraphs:
       for r in pa.runs:
        print('  RUN',ci,repr(r.text),r.font.size.pt if r.font.size else None,r.font.name,r.font.bold)

