from pathlib import Path
lines = Path(r"D:\Master Exers\Big Data\Recomendation_System\scratch\reference_pptx.txt").read_text(encoding="utf-8").splitlines()
start = next(i for i, l in enumerate(lines) if l.startswith("===== SLIDE 5"))
end = next(i for i, l in enumerate(lines) if l.startswith("===== SLIDE 12"))
print("\n".join(lines[start:end]))

