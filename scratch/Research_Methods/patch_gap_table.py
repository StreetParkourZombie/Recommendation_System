from pathlib import Path
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

p = Path(r'D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion.pptx')
prs = Presentation(str(p))
slide = prs.slides[7]

rows = [
    ["Bài", "Mô hình bài đó dùng", "Cách làm", "Kết quả", "Hạn chế / đề tài lấp"],
    ["[1] Ji\nTOIS 41(3) 2023", "BPR · NeuMF\nSASRec · LightGCN", "Đổi mốc thời gian trong leave-one-out", "NDCG@20 đổi −5,4% … +16,8%", "SLI gộp cả test; thiếu SLI từng người"],
    ["[2] Daniil\nTORS 2(1) 2024", "11 CF: ItemKNN · BPR · MF · PMF\nNMF · WMF · HPF · NeuMF · VAECF · UserKNN", "Tách data / thuật toán / nhóm người / đánh giá", "Cùng dữ liệu vẫn ra kết luận trái ngược", "Chưa báo thời gian, đổi thứ hạng, Big Data"],
    ["[3] Gusak\nRecSys '25", "SASRec+ · BERT4Rec\nGRU4Rec · SeqKNN", "8 tập; so 6 chiến lược chia, 9 target", "Thứ hạng mô hình đổi theo split", "Chỉ mô hình chuỗi; thiếu bias/chi phí"],
    ["[4] Parajuli\nRecSys '26", "Popular · ItemKNN · ALS\nBPR · NMF · WARP · fsSLIM\n(14 nhóm / 45 cấu hình)", "So đánh giá thưa với ground truth dày", "Kendall τ 0,03–0,28; nhiều CI chứa 0", "Chưa Big Data; thiếu SLI từng người"],
]

table = next(sh.table for sh in slide.shapes if sh.has_table)
for ri, vals in enumerate(rows):
    for ci, text in enumerate(vals):
        cell = table.cell(ri, ci)
        tf = cell.text_frame
        tf.clear()
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = Pt(4); tf.margin_right = Pt(4)
        tf.margin_top = Pt(0.5); tf.margin_bottom = Pt(0.5)
        parts = text.split('\n')
        for pi, part in enumerate(parts):
            para = tf.paragraphs[0] if pi == 0 else tf.add_paragraph()
            para.alignment = PP_ALIGN.LEFT
            para.space_before = Pt(0); para.space_after = Pt(0)
            para.line_spacing = 0.95
            run = para.add_run(); run.text = part
            run.font.name = 'Arial'
            if ri == 0:
                run.font.size = Pt(11.0); run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            else:
                if ci == 1:
                    run.font.size = Pt(8.5 if ri in (2, 4) else 9.5)
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0x1A, 0x56, 0xDB)
                elif ci == 0:
                    run.font.size = Pt(10.5); run.font.bold = True
                    run.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
                else:
                    run.font.size = Pt(10.0)
                    run.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

# Banner cuối: nêu trực tiếp 5 mô hình project, không lẫn vào bảng bài.
banner = next(sh for sh in slide.shapes if sh.name == 'TextBox 27')
tf = banner.text_frame
tf.clear()
tf.word_wrap = True
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p0 = tf.paragraphs[0]
p0.alignment = PP_ALIGN.LEFT
p0.space_before = Pt(0); p0.space_after = Pt(0); p0.line_spacing = 1.0
for text, bold, color in [
    ("[1]–[4] chưa đủ 5 mô hình đề tài: ", True, RGBColor(0x1F, 0x29, 0x37)),
    ("Random · MostPopular · ItemKNN · ALS · SASRec+CE", True, RGBColor(0x1A, 0x56, 0xDB)),
    (" được chạy cùng 3 split. Khoảng trống: ", False, RGBColor(0x1F, 0x29, 0x37)),
    ("SLI người × thứ hạng × chi phí", True, RGBColor(0xB9, 0x1C, 0x1C)),
    (" trên cùng pipeline.", False, RGBColor(0x1F, 0x29, 0x37)),
]:
    r = p0.add_run(); r.text = text
    r.font.name = 'Arial'; r.font.size = Pt(13.5); r.font.bold = bold
    r.font.color.rgb = color

prs.save(str(p))
print('UPDATED', p, p.stat().st_size)

