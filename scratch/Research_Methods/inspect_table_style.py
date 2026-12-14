from pptx import Presentation
from pathlib import Path
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion.pptx')
prs=Presentation(str(p))
t=[sh for sh in prs.slides[6].shapes if sh.has_table][0].table
for ri in (0,1,2):
    print('ROW',ri)
    for ci in (2,3):
        c=t.cell(ri,ci)
        print(' CELL',ci,'text=',repr(c.text))
        for pi,pa in enumerate(c.text_frame.paragraphs):
            print('  P',pi,'lvl',pa.level,'align',pa.alignment)
            for r in pa.runs:
                f=r.font
                col=None
                try: col=f.color.rgb
                except Exception: pass
                print('   RUN',repr(r.text),'size',f.size.pt if f.size else None,'bold',f.bold,'name',f.name,'color',col,'hyper',r.hyperlink.address)
        tf=c.text_frame
        print('  margins',tf.margin_left/914400,tf.margin_right/914400,tf.margin_top/914400,tf.margin_bottom/914400,'anchor',tf.vertical_anchor,'wrap',tf.word_wrap)

