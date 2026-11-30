from pathlib import Path

roots = [Path("docs"), Path("scripts")]
pats = [
    "Abdollahpouri", "TOIS 2023 (Q1)", "TORS 2(1)", "3637066",
    "CORE A*", "CORE A", "CORE B", "9 bài", "10/10", "14/14",
    "SJR Q1", "SCImago Q1", "Q1/CORE",
]
files = []
for root in roots:
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in (".md", ".py", ".txt", ".json"):
            try:
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            if any(x in text for x in pats):
                files.append(p)
out = Path("scratch/claims_scan.txt")
with out.open("w", encoding="utf-8") as f:
    for p in sorted(files):
        f.write(f"\n===== {p.as_posix()} =====\n")
        lines = p.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines, 1):
            if any(x in line for x in pats):
                f.write(f"{i}: {line}\n")
print(f"files={len(files)} out={out}")

