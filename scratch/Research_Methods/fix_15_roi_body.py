from pathlib import Path
from pptx import Presentation
from pptx.util import Pt

BASE = Path(r"D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides")
DECK = BASE / "PPNCKH_DeCuong_15slides.pptx"
prs = Presentation(str(DECK))


def set_text(shape, text, size=None):
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run()
        r.text = line
        r.font.name = "Tahoma"
        if size:
            r.font.size = Pt(size)


s = prs.slides[12]
texts = [sh for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
head = next(sh for sh in texts if sh.name == "decor_roi_head")
set_text(head, "ROI thực tế\nKiểm tra 73 giây, chặn chạy sai")
body = next(sh for sh in texts if sh.name == "decor_roi_body")
set_text(body,
         "Check SLI + số người: 73 giây / 3 split.\n"
         "Tránh chạy lại 55 phút trên cùng GPU.\n"
         "Chặn 3/3 cặp lệch 1,65–25,5 lần.\n"
         "Chi phí: 1 laptop, 0 đồng cloud.", size=16)
s.notes_slide.notes_text_frame.text = (
    "ROI tính bằng thời gian: kiểm tra SLI + số người trên 25 triệu dòng mất "
    "73 giây cho 3 split. Chặn 3/3 cặp so người lệch 1,65–25,5 lần (ngưỡng 1,20). "
    "Chạy lại 5 mô hình trên cùng RTX 4050 mất ~55 phút. Chi phí tiền 0 đồng cloud; "
    "ROI kiểm toán, không phải tối ưu điểm số.")

prs.save(str(DECK))
print("saved", DECK.name, DECK.stat().st_size)

