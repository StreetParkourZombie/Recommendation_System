from pathlib import Path
from shutil import copy2
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

root = Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides')
src = root / 'PPNCKH_DeCuong_15slides_Self-Adjustion.pptx'
dst = root / 'PPNCKH_DeCuong_15slides_Self-Adjustion_WithLinks.pptx'
copy2(src, dst)

rows = [
    ("ML-25M / Yelp / Amazon", "code: putatu/dataLeakageRec", "https://github.com/putatu/dataLeakageRec", "https://grouplens.org/datasets/movielens/25m/"),
    ("ML-1M / LastFM / Book-Crossing", "code: SavvinaDaniil/UnfairnessOfPopularityBias", "https://github.com/SavvinaDaniil/UnfairnessOfPopularityBias", None),
    ("8 sets: ML-1M/20M, Amazon, ...", "code: monkey0head/time-to-split", "https://github.com/monkey0head/time-to-split", None),
    ("ML-32M / KuaiRec", "code: Zenodo 21549024", "https://doi.org/10.5281/zenodo.21549024", "https://github.com/chongminggao/KuaiRec"),
    ("survey: no own dataset", "repo: jiawei-chen/RecDebiasing", "https://github.com/jiawei-chen/RecDebiasing", None),
    ("survey: no dataset/code", "54-paper sheet", "https://docs.google.com/spreadsheets/d/1lvLtrlItfHyxwfc4GzUX-6aVR6rChq3WsbMO9dBVyK4/", None),
    ("Amazon Clothing/Electronics", "Microlens; gmeehan96/Cold-PopBias", "https://github.com/gmeehan96/Cold-PopBias", None),
    ("ML-20M / Netflix / KuaiRec", "VirtualTaobao; DNaIR", "https://github.com/shixiaoyu0216/DNaIR", "https://github.com/chongminggao/KuaiRec"),
    ("ML-20M", "Darel13712/compare_metrics", "https://github.com/Darel13712/compare_metrics", "https://grouplens.org/datasets/movielens/20m/"),
    ("Tafeng / Dunnhumby", "mengzaiqiao/data_splits", "https://github.com/mengzaiqiao/data_splits", None),
]

prs = Presentation(str(dst))
table = next(sh.table for sh in prs.slides[6].shapes if sh.has_table)
for i, (line1, line2, url, data_url) in enumerate(rows, start=1):
    cell = table.cell(i, 3)
    tf = cell.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.03)
    tf.margin_right = Inches(0.03)
    tf.margin_top = Inches(0.01)
    tf.margin_bottom = Inches(0.01)

    p1 = tf.paragraphs[0]
    p1.alignment = PP_ALIGN.LEFT
    p1.space_before = Pt(0); p1.space_after = Pt(0); p1.line_spacing = 0.92
    r1 = p1.add_run(); r1.text = line1
    r1.font.name = 'Tahoma'; r1.font.size = Pt(7.2); r1.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
    if data_url:
        r1.hyperlink.address = data_url
        r1.font.color.rgb = RGBColor(0x05, 0x63, 0xC1); r1.font.underline = True

    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.LEFT
    p2.space_before = Pt(0); p2.space_after = Pt(0); p2.line_spacing = 0.92
    r2 = p2.add_run(); r2.text = line2
    r2.font.name = 'Tahoma'; r2.font.size = Pt(7.2); r2.font.color.rgb = RGBColor(0x05, 0x63, 0xC1); r2.font.underline = True
    r2.hyperlink.address = url

prs.save(str(dst))
print('WROTE', dst, dst.stat().st_size)

