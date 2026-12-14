from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
from pptx.util import Pt

PPTX = Path(r"D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides\PPNCKH_DeCuong_15slides_Self-Adjustion.pptx")

DARK = RGBColor(0x1F, 0x29, 0x37)
BLUE = RGBColor(0x1A, 0x56, 0xDB)
RED = RGBColor(0xC0, 0x00, 0x00)
NAVY = RGBColor(0x00, 0x33, 0x66)


def put(shape, paragraphs, *, font="Arial", anchor=MSO_ANCHOR.MIDDLE,
        margins=(7.2, 7.2, 3.6, 3.6), space_after=2.0):
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Pt(margins[0])
    tf.margin_right = Pt(margins[1])
    tf.margin_top = Pt(margins[2])
    tf.margin_bottom = Pt(margins[3])

    for pi, runs in enumerate(paragraphs):
        p = tf.paragraphs[0] if pi == 0 else tf.add_paragraph()
        p.line_spacing = 1.0
        p.space_after = Pt(space_after if pi < len(paragraphs) - 1 else 0)
        for item in runs:
            text, bold, size, color = item
            r = p.add_run()
            r.text = text
            r.font.name = font
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.color.rgb = color


def run(text, bold=False, size=13, color=DARK):
    return (text, bold, size, color)


prs = Presentation(str(PPTX))
slide = prs.slides[8]
by_name = {sh.name: sh for sh in slide.shapes}

go = by_name["TextBox 12"]
go.top = Pt(0.94 * 72)
go.height = Pt(0.62 * 72)
put(go, [
    [run("GO: ", True, 14, BLUE),
     run("Đánh giá mức độ sai lệch của đánh giá offline theo chiến lược chia tập trên Spark/HDFS.", True, 14, RED)],
    [run("Đích: ", True, 14, BLUE),
     run("chọn được cách chia an toàn khi SLI < 0,05 và chênh số người bị ảnh hưởng ≤ 1,20 lần.", False, 14, DARK)],
])

formula = by_name["decor_formula"]
formula.top = Pt(1.58 * 72)
formula.height = Pt(0.46 * 72)
put(formula, [
    [run("Cách đọc: ", True, 17, BLUE),
     run("GO = đích cần đạt · SO = 4 bước làm · RQ = câu hỏi cần trả lời", False, 17, BLUE)],
])

body_margins = (7.2, 7.2, 3.6, 3.6)
put(by_name["decor_task_0_body"], [
    [run("25.000.095 lượt chấm · 162.541 user.", False, 13, DARK)],
    [run("Đếm 323.737 cặp trùng thời gian.", False, 13, DARK)],
    [run("Đầu ra: bằng chứng rò rỉ theo user.", False, 13, DARK)],
], anchor=MSO_ANCHOR.TOP, margins=body_margins, space_after=3)

put(by_name["decor_task_1_body"], [
    [run("SLI từng user thay vì SLI toàn cục.", False, 13, DARK)],
    [run("Giao thức 3 bước để đo và ngưỡng SLI.", False, 13, DARK)],
    [run("Đầu ra: user vượt ngưỡng SLI < 0,05.", False, 13, DARK)],
], anchor=MSO_ANCHOR.TOP, margins=body_margins, space_after=3)

put(by_name["decor_task_2_body"], [
    [run("5 mô hình × 3 cách chia, cùng dữ liệu.", False, 13, DARK)],
    [run("So thứ hạng NDCG/MRR/Hit, Kendall τ.", False, 13, DARK)],
    [run("Đầu ra: bảng đảo hạng + p-value.", False, 13, DARK)],
], anchor=MSO_ANCHOR.TOP, margins=body_margins, space_after=3)

put(by_name["decor_task_3_body"], [
    [run("Đổi ngưỡng relevant, subsample, SLI.", False, 13, DARK)],
    [run("So 2 cách tính SLI và chi phí chạy.", False, 13, DARK)],
    [run("Đầu ra: bảng độ nhạy wall/task/I/O.", False, 13, DARK)],
], anchor=MSO_ANCHOR.TOP, margins=body_margins, space_after=3)

rq = by_name["decor_rq"]
rq.top = Pt(5.17 * 72)
rq.height = Pt(1.58 * 72)
put(rq, [
    [run("MRQ: ", True, 12.5, RED),
     run("Chia tập khác nhau làm kết quả offline lệch bao nhiêu?", True, 12.5, DARK)],
    [run("RQ1 ↔ SO3: ", True, 12.5, BLUE),
     run("Thứ hạng 5 mô hình đổi thế nào giữa 3 cách chia?", False, 12.5, DARK)],
    [run("RQ2 ↔ SO4: ", True, 12.5, BLUE),
     run("NDCG/MRR/Hit và Diversity/Novelty đổi bao nhiêu khi đổi ngưỡng?", False, 12.5, DARK)],
    [run("RQ3 ↔ SO1: ", True, 12.5, BLUE),
     run("Chi phí wall/task/I/O của mỗi cách chia trên Spark/HDFS là bao nhiêu?", False, 12.5, DARK)],
    [run("RQ4 ↔ SO2: ", True, 12.5, BLUE),
     run("SLI từng user có tìm ra rủi ro mà SLI toàn cục bỏ sót không?", False, 12.5, DARK)],
], margins=(10.1, 10.1, 2.9, 2.9), space_after=2)

banner = by_name["decor_hyp_banner"]
banner.top = Pt(6.87 * 72)
banner.height = Pt(0.44 * 72)
put(banner, [
    [run("Đọc nhanh: SLI < 0,05 an toàn · lệch số người > 1,20 lần là rủi ro · p < 0,05 mới bác bỏ H0.", False, 11.5, NAVY)],
], font="Tahoma", margins=(11.5, 11.5, 2.9, 2.9), space_after=0)

prs.save(str(PPTX))
print("UPDATED", PPTX, PPTX.stat().st_size)

