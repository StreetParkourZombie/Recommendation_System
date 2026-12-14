from pathlib import Path
import re

p = Path(r"D:\Master Exers\Big Data\Recomendation_System\docs\References\HUFLIT\Research_Methods\HD Chuan bi thuyet trinh.pdf")
try:
    import fitz
    doc = fitz.open(str(p))
    for i, page in enumerate(doc, 1):
        print(f"\n===== PDF PAGE {i} =====")
        print(page.get_text("text"))
except Exception as exc:
    print("FITZ_FAIL", repr(exc))
    from pypdf import PdfReader
    reader = PdfReader(str(p))
    for i, page in enumerate(reader.pages, 1):
        print(f"\n===== PDF PAGE {i} =====")
        print(page.extract_text())

