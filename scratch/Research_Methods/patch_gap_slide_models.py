from pptx import Presentation
from pathlib import Path
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

src=Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion.pptx')
prs=Presentation(str(src))
s=prs.slides[7]
t=next(sh.table for sh in s.shapes if sh.has_table)

models=[
 'BPR · NeuMF · SASRec · LightGCN',
 '11 CF: ItemKNN · BPR · MF · PMF · NMF · WMF · HPF · NeuMF · VAECF · UserKNN',
 'SASRec+ · BERT4Rec · GRU4Rec · SeqKNN',
 'Popular · ItemKNN · ALS (MF) · BPR · NMF · fsSLIM · WARP · SVD',
]
for i,txt in enumerate(models,start=1):
    c=t.cell(i,1)
    tf=c.text_frame
    tf.clear(); tf.word_wrap=True; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    tf.margin_left=Pt(3); tf.margin_right=Pt(3); tf.margin_top=Pt(1); tf.margin_bottom=Pt(1)
    p=tf.paragraphs[0]; p.alignment=PP_ALIGN.LEFT
    p.space_before=Pt(0); p.space_after=Pt(0); p.line_spacing=0.92
    r=p.add_run(); r.text=txt
    r.font.name='Tahoma'; r.font.size=Pt(9); r.font.color.rgb=RGBColor(0x1F,0x29,0x37)

tb=[sh for sh in s.shapes if sh.has_text_frame and sh.text.startswith('Khoảng trống:')][0]
tf=tb.text_frame
tf.clear(); tf.word_wrap=True
p=tf.paragraphs[0]; p.alignment=PP_ALIGN.LEFT
r=p.add_run()
r.text=('Phạm vi [1]–[4]: SASRec ([1],[3]) · ItemKNN ([2]) · ALS/Popular ([4]); '
        'Random không bài nào dùng. Đề tài chạy cả 5 mô hình để đối chuẩn. '
        'Khoảng trống: chưa bài nào đo cùng lúc SLI từng người, đổi thứ hạng, '
        'thiên lệch và chi phí Big Data trên một pipeline.')
r.font.name='Arial'; r.font.size=Pt(13); r.font.color.rgb=RGBColor(0x4B,0x55,0x63)

prs.save(str(src))
print('WROTE',src)

prs2=Presentation(str(src))
t2=next(sh.table for sh in prs2.slides[7].shapes if sh.has_table)
for ri,row in enumerate(t2.rows):
    print('ROW',ri,' || '.join(c.text.replace('\n',' / ') for c in row.cells))
print('BANNER',[sh.text for sh in prs2.slides[7].shapes if sh.has_text_frame and sh.text.startswith('Phạm vi')])
