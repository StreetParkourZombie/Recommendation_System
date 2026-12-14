from pathlib import Path
p = Path(r"D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py")
raw = p.read_bytes().decode("utf-8")
i = raw.find("notes(s, \"Quy tr")
print(repr(raw[i:i+420]))

