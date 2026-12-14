from pptx import Presentation
from pathlib import Path
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion.pptx')
prs=Presentation(str(p))
for si in (6,7):
    s=prs.slides[si]
    print(f'===== SLIDE {si+1} size={prs.slide_width/914400:.2f}x{prs.slide_height/914400:.2f} =====')
    for j,sh in enumerate(s.shapes):
        geo=f'x={sh.left/914400:.2f} y={sh.top/914400:.2f} w={sh.width/914400:.2f} h={sh.height/914400:.2f}'
        txt=''
        if sh.has_text_frame: txt=sh.text.replace('\n',' | ')[:400]
        if sh.has_table:
            t=sh.table
            txt='TABLE '+str(len(t.rows))+'x'+str(len(t.columns))+' :: '+' || '.join(c.text.replace('\n',' ')[:100] for c in t.rows[0].cells)
        print(f'{j}: {sh.shape_type} name={sh.name!r} {geo} :: {txt}')
        if sh.has_table:
            t=sh.table
            print('  col widths', [round(c.width/914400,2) for c in t.columns])
            print('  row heights', [round(r.height/914400,2) for r in t.rows])
            for ri,row in enumerate(t.rows):
                print('  row',ri, ' || '.join(c.text.replace('\n',' / ')[:120] for c in row.cells))
