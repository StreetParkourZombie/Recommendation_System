# -*- coding: utf-8 -*-
from pathlib import Path

SCRIPT = Path(r"D:\Master Exers\Big Data\Recomendation_System\scratch\patch_slides_gpu_cost.py")
src = SCRIPT.read_text(encoding="utf-8")
needle = "Đã đo thêm chi phí trên cùng RTX 4050."
if needle in src:
    print("already fixed")
else:
    src = src.replace("Đã đo thêm chi phí trên cùng RTX 4050.", needle)
    SCRIPT.write_text(src, encoding="utf-8")
    print("rewrote patch script")
