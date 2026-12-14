import os
import stat

d = r"D:\Master Exers\Big Data\Recomendation_System\docs\Project\Main\Presentation\Slides"
removed = []
for name in os.listdir(d):
    if name.startswith("~$"):
        p = os.path.join(d, name)
        os.chmod(p, stat.S_IWRITE)
        os.remove(p)
        removed.append(name)
print("removed:", removed)

