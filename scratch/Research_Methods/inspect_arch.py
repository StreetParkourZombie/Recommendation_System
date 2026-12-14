from pathlib import Path
p = Path(r"D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Architecture.md")
lines = p.read_bytes().decode("utf-8").splitlines()
for n in [470, 478]:
    print(n, repr(lines[n-1]))

