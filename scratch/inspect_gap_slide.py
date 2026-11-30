from pptx import Presentation
from pathlib import Path
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion.pptx')
prs=Presentation(str(p))
s=prs.slides[7]
print('slides',len(prs.slides),'size',prs.slide_width/914400,prs.slide_height/914400)
for i,sh in enumerate(s.shapes):
    print('\nSHAPE',i,sh.shape_type,sh.name,round(sh.left/914400,2),round(sh.top/914400,2),round(sh.width/914400,2),round(sh.height/914400,2))
    if sh.has_text_frame:
        print('TEXT',repr(sh.text))
        for pa in sh.text_frame.paragraphs:
            for r in pa.runs:
                try: col=str(r.font.color.rgb) if r.font.color.type else None
                except Exception: col='SCHEME'
                print(' RUN',repr(r.text),r.font.size.pt if r.font.size else None,r.font.name,r.font.bold,col)
    if sh.has_table:
        t=sh.table
        print('TABLE',len(t.rows),len(t.columns),'widths',[round(c.width/914400,2) for c in t.columns],'heights',[round(r.height/914400,2) for r in t.rows])
        for ri,row in enumerate(t.rows):
            print(' ROW',ri,' || '.join(repr(c.text) for c in row.cells))
            if ri<=1:
                for ci,c in enumerate(row.cells):
                    print('  CELL',ci,'anchor',c.text_frame.vertical_anchor,'margins',[round(x/914400,3) for x in (c.text_frame.margin_left,c.text_frame.margin_right,c.text_frame.margin_top,c.text_frame.margin_bottom)])
                    for pa in c.text_frame.paragraphs:
                        for r in pa.runs:
                            print('   RUN',repr(r.text),r.font.size.pt if r.font.size else None,r.font.name,r.font.bold,r.font.color.rgb if r.font.color.type else None)
    if sh.shape_type==13:
        print('IMAGE',sh.image.ext,sh.image.size,len(sh.image.blob),'name',sh.image.filename)
        out=Path(r'D:\Master Exers\Big Data\Recomendation_System\scratch')/f'slide8_img_{i}.{sh.image.ext}'
        out.write_bytes(sh.image.blob)
        print(' WROTE',out)
