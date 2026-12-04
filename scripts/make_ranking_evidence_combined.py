from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test\figures")
OUT = ROOT / "ranking_evidence_combined.png"

ITEMS = [
    ("Recsys_CORE.png", "(a) CORE: RecSys '20 xếp B năm 2020, A năm 2023"),
    ("01_Ji_Q1.jpg", "(b) SJR Q1: Ji, ACM TOIS"),
    ("02_Daniil_Q1.png", "(c) SJR Q1: Daniil, ACM TORS"),
    ("05_Chen_Q1.png", "(d) SJR Q1: Chen, ACM TOIS"),
    ("06_Klimashevskaia_Q1.png", "(e) SJR Q1: Klimashevskaia, UMAI"),
    ("08_Xiaoyu_Q1.png", "(f) SJR Q1: Xiaoyu"),
]

CELL_W = 1100
MARGIN = 18
LABEL_H = 44
COLS = 2
BG = "white"
BORDER = "#9AA3AF"


def font(size):
    for path in [r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\calibri.ttf"]:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


fnt = font(24)
cells = []
for name, cap in ITEMS:
    img = Image.open(ROOT / name).convert("RGB")
    max_w = CELL_W - 2 * MARGIN
    max_h = 900
    ratio = min(max_w / img.width, max_h / img.height)
    img = img.resize((round(img.width * ratio), round(img.height * ratio)), Image.Resampling.LANCZOS)
    cells.append((img, cap))

rows = (len(cells) + COLS - 1) // COLS
cell_h = max(img.height for img, _ in cells) + LABEL_H + 2 * MARGIN
canvas_w = COLS * CELL_W
canvas_h = rows * cell_h
canvas = Image.new("RGB", (canvas_w, canvas_h), BG)
draw = ImageDraw.Draw(canvas)

for idx, (img, cap) in enumerate(cells):
    col = idx % COLS
    row = idx // COLS
    x0 = col * CELL_W
    y0 = row * cell_h
    draw.rectangle([x0 + 4, y0 + 4, x0 + CELL_W - 5, y0 + cell_h - 5], outline=BORDER, width=2)
    px = x0 + (CELL_W - img.width) // 2
    py = y0 + MARGIN
    canvas.paste(img, (px, py))
    text_y = y0 + MARGIN + max(img.height for img2, _ in cells) + 8
    text_w = draw.textlength(cap, font=fnt)
    draw.text((x0 + (CELL_W - text_w) / 2, text_y), cap, fill="#111111", font=fnt)

OUT.parent.mkdir(parents=True, exist_ok=True)
canvas.save(OUT, optimize=True)
print(OUT)
print(canvas.size)
