from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

root = Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides')
src = root / 'PPNCKH_DeCuong_15slides_Self-Adjustion.pptx'
copy_with_links = root / 'PPNCKH_DeCuong_15slides_Self-Adjustion_WithLinks.pptx'

rows = [
    ("Data: ML-25M / Yelp / Amazon", "https://drive.google.com/drive/folders/1TyQysstuaUo4IYb3WaVt4dVFOyZu3oN_?usp=sharing", "Code: putatu/dataLeakageRec", "https://github.com/putatu/dataLeakageRec"),
    ("Data: ML-1M / LastFM / Book-Crossing", "https://github.com/SavvinaDaniil/UnfairnessOfPopularityBias", "Code: SavvinaDaniil/UnfairnessOfPopularityBias", "https://github.com/SavvinaDaniil/UnfairnessOfPopularityBias"),
    ("Data: 8 sets (raw data mirror)", "https://disk.yandex.com/d/RutWRex_12Kfyg", "Code: monkey0head/time-to-split", "https://github.com/monkey0head/time-to-split"),
    ("Data: ML-32M / KuaiRec", "https://github.com/chongminggao/KuaiRec", "Code: Zenodo 21549024", "https://doi.org/10.5281/zenodo.21549024"),
    ("Survey: no own dataset", None, "Repo: jiawei-chen/RecDebiasing", "https://github.com/jiawei-chen/RecDebiasing"),
    ("Survey: no dataset/code", None, "54-paper sheet", "https://docs.google.com/spreadsheets/d/1lvLtrlItfHyxwfc4GzUX-6aVR6rChq3WsbMO9dBVyK4/"),
    ("Data: Amazon Clothing/Electronics", None, "Microlens; gmeehan96/Cold-PopBias", "https://github.com/gmeehan96/Cold-PopBias"),
    ("Data: ML-20M / Netflix / KuaiRec", "https://github.com/chongminggao/KuaiRec", "Sim: VirtualTaobao; code: DNaIR", "https://github.com/shixiaoyu0216/DNaIR"),
    ("Data: ML-20M", "https://grouplens.org/datasets/movielens/20m/", "Code: Darel13712/compare_metrics", "https://github.com/Darel13712/compare_metrics"),
    ("Data: Tafeng / Dunnhumby", None, "Splits: mengzaiqiao/data_splits", "https://github.com/mengzaiqiao/data_splits"),
]

prs = Presentation(str(src))
table = next(sh.table for sh in prs.slides[6].shapes if sh.has_table)
for i, (line1, data_url, line2, url) in enumerate(rows, start=1):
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
    r1.font.name = 'Tahoma'; r1.font.size = Pt(7.2)
    r1.font.color.rgb = RGBColor(0x05, 0x63, 0xC1) if data_url else RGBColor(0x1F, 0x29, 0x37)
    r1.font.underline = bool(data_url)
    if data_url: r1.hyperlink.address = data_url

    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.LEFT
    p2.space_before = Pt(0); p2.space_after = Pt(0); p2.line_spacing = 0.92
    r2 = p2.add_run(); r2.text = line2
    r2.font.name = 'Tahoma'; r2.font.size = Pt(7.2)
    r2.font.color.rgb = RGBColor(0x05, 0x63, 0xC1); r2.font.underline = True
    r2.hyperlink.address = url

prs.save(str(src))
if copy_with_links.exists():
    copy_with_links.unlink()
print('WROTE', src, src.stat().st_size)
print('REMOVED', copy_with_links)

