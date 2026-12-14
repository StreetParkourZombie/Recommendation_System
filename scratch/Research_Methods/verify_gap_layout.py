from pptx import Presentation
from pathlib import Path
import sys
sys.path.insert(0,r'D:\Master Exers\Big Data\Recomendation_System\scripts')
from generate_slides import _para_metrics
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion.pptx')
prs=Presentation(str(p))
print('slides',len(prs.slides))
s=prs.slides[7]
print('pictures',sum(1 for sh in s.shapes if sh.shape_type==13))
for sh in s.shapes:
    if sh.has_table:
        t=sh.table
        for ri,row in enumerate(t.rows):
            for ci,c in enumerate(row.cells):
                need=_para_metrics(c.text_frame, t.columns[ci].width/12700.0 - (c.text_frame.margin_left.pt if c.text_frame.margin_left else 0) - (c.text_frame.margin_right.pt if c.text_frame.margin_right else 0))
                avail=t.rows[ri].height/12700.0 - (c.text_frame.margin_top.pt if c.text_frame.margin_top else 0) - (c.text_frame.margin_bottom.pt if c.text_frame.margin_bottom else 0)
                if need>avail+0.6:
                    print('OVERFLOW',ri,ci,round(need-avail,1),'pt',repr(c.text[:60]))
            print('ROW',ri,' || '.join(c.text.replace('\n',' / ') for c in row.cells))
    if sh.name=='TextBox 27':
        need=_para_metrics(sh.text_frame, sh.width/12700.0 - (sh.text_frame.margin_left.pt if sh.text_frame.margin_left else 0) - (sh.text_frame.margin_right.pt if sh.text_frame.margin_right else 0))
        avail=sh.height/12700.0-(sh.text_frame.margin_top.pt if sh.text_frame.margin_top else 0)-(sh.text_frame.margin_bottom.pt if sh.text_frame.margin_bottom else 0)
        print('BANNER need',round(need,1),'avail',round(avail,1),'text',repr(sh.text))
