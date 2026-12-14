from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"d:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\report\Research_Methods\MauBaoCao_Latex_Test\figures")
OUT = ROOT / "bibtex_export_snippet.png"

LINES = [
    "@article{ji_critical_2023,",
    "  title   = {A {Critical} {Study} on {Data} {Leakage} in",
    "             {Recommender} {System} {Offline} {Evaluation}},",
    "  author  = {Ji, Yitong and Sun, Aixin and Zhang, Jie and Li, Chenliang},",
    "  journal = {ACM Trans. Inf. Syst.},",
    "  volume  = {41}, number = {3}, year = {2023},",
    "  doi     = {10.1145/3569930},",
    "  keywords = {data leakage, evaluation, Recommender systems,",
    "              SJR Q1, Scopus/WoS}",
    "}",
]

W, H = 1700, 760
BG = "#F7F7F7"
BORDER = "#B8B8B8"
TEXT = "#111111"

font_path = r"C:\Windows\Fonts\consola.ttf"
if not Path(font_path).exists():
    font_path = r"C:\Windows\Fonts\cour.ttf"
font = ImageFont.truetype(font_path, 27)

img = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(img)
draw.rectangle([8, 8, W - 9, H - 9], outline=BORDER, width=3)

y = 42
for line in LINES:
    draw.text((42, y), line, font=font, fill=TEXT)
    y += 72

OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT, optimize=True)
print(OUT)
print(img.size)

