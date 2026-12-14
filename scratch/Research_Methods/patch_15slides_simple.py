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


def find(texts, needle):
    return next(sh for sh in texts if needle in sh.text_frame.text)


# ---- S5 ----
s = prs.slides[4]
texts = [sh for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
set_text(find(texts, "6 câu hỏi của bài toán"), "Phát biểu vấn đề: 6 câu hỏi W5H2")
set_text(find(texts, "hỏi đúng thì làm đúng"), "Thực trạng → hậu quả → hạn chế → giải pháp")
set_text(find(texts, "Cái gì?"), "WHAT · Cái gì?")
set_text(find(texts, "Ai?"), "WHO · Ai?")
set_text(find(texts, "Phạm vi"), "WHERE / WHEN · Ở đâu / khi nào?")
set_text(find(texts, "Lý do"), "WHY · Nguyên nhân")
set_text(find(texts, "Mức chênh"), "HOW MUCH · Thiệt hại")
set_text(find(texts, "Cách kiểm tra"), "HOW · Giải pháp")
set_text(find(texts, "Chuỗi phát biểu vấn đề"),
         "Phát biểu vấn đề: thực trạng → hậu quả → hạn chế tài liệu "
         "→ giải pháp: phiếu SLI + số người + kết luận.")
s.notes_slide.notes_text_frame.text = (
    "W5H2 + phát biểu vấn đề. Thực trạng: random chiếm đa số, giữ cuối bị đọc nhầm. "
    "Hậu quả: ALS 0,2581 → 0,0469 khi đổi cách chia (5,5 lần). Hạn chế tài liệu: "
    "chưa có SLI theo từng người trên Big Data. Giải pháp: phiếu chẩn đoán SLI + "
    "số người + kết luận.")

# ---- S13 ----
s = prs.slides[12]
texts = [sh for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
print("S13 text shapes:")
for sh in texts:
    print(" ", sh.name, repr(sh.text_frame.text[:120]))
roi = next((sh for sh in texts if "Chạy nhanh" in sh.text_frame.text or
            ("3/3" in sh.text_frame.text and "Hiệu quả" in sh.text_frame.text)), None)
if roi is None:
    roi = next((sh for sh in texts if "phiếu" in sh.text_frame.text or
                "chặn" in sh.text_frame.text.lower()), None)
if roi is not None:
    set_text(roi,
             "Chi phí: laptop RTX 4050, không cloud.\n"
             "Đo cùng GPU: SASRec 1.269,7 s; ALS 382,7 s.\n"
             "Đầu ra: SLI + giao thức + pipeline.\n"
             "Lợi: chặn 3/3 cặp lệch > 1,20 lần.", size=16)
    print("ROI updated:", roi.name)
else:
    print("ROI NOT FOUND")
s.notes_slide.notes_text_frame.text = (
    "ROI thực tế: chi phí là phần cứng có sẵn + thời gian đo được trên cùng RTX 4050 "
    "(gpu_cost_20261125_224924): SASRec 1.269,7 s, ALS 382,7 s, ItemKNN 1.204,8 s, "
    "Random 441,1 s, MostPopular 0,91 s. Lợi ích là chặn 3/3 cặp so người lệch > "
    "1,20 lần, tránh kết luận sai. ROI kiểm toán, không phải tối ưu điểm số hay "
    "tiết kiệm tiền.")

# ---- S14 ----
s = prs.slides[13]
texts = [sh for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
print("S14 text shapes:")
for sh in texts:
    print(" ", sh.name, repr(sh.text_frame.text[:120]))
set_text(find(texts, "nói thẳng điều đã làm"),
         "Dữ liệu · năng lực · nguồn lực · phạm vi")
lim = next((sh for sh in texts if "Giới hạn" in sh.text_frame.text and
            ("local" in sh.text_frame.text or "1 seed" in sh.text_frame.text)), None)
if lim is not None:
    set_text(lim,
             "Giới hạn: 1 seed, chưa Mean±Std; SASRec tuning = 0 và đánh giá trên "
             "tập người con. local[4] không phải cụm; container đã gỡ; chưa Nemenyi; "
             "chưa đo 'bất ngờ'. Chỉ so chi phí trên cùng GPU, không so CPU/GPU ở "
             "bảng chất lượng; không nhận tái lập SOTA đầy đủ.", size=14)
    print("limits updated:", lim.name)
else:
    print("LIMITS NOT FOUND")
s.notes_slide.notes_text_frame.text = (
    "Tự đánh giá 4 nhóm: dữ liệu hợp lệ, năng lực chạy thật, nguồn lực rõ, giới hạn "
    "nói thẳng. RAM/VRAM/đĩa/task đã đo ở A3 nhưng không suy ra độ ổn định hay "
    "SOTA replication. Nemenyi chưa chạy, 'bất ngờ' chưa đo.")

prs.save(str(DECK))
print("saved", DECK.name, DECK.stat().st_size)
