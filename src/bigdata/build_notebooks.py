"""Tương thích ngược: nguồn duy nhất nằm ở scripts/generate_bigdata_notebooks.py.

Gọi `from src.bigdata.build_notebooks import main` vẫn chạy được, nhưng mọi sửa
nội dung notebook phải thực hiện trong generator, không sửa bản .ipynb trực tiếp.
"""
from pathlib import Path
import runpy

GEN = Path(__file__).resolve().parents[2] / "scripts/generate_bigdata_notebooks.py"

def main():
    ns = runpy.run_path(str(GEN), run_name="notebook_generator")
    ns["main"]()

def build_00(out):
    ns = runpy.run_path(str(GEN), run_name="notebook_generator")
    ns["build_00"](out)

def build_01(out):
    ns = runpy.run_path(str(GEN), run_name="notebook_generator")
    ns["build_01"](out)

def build_02(out):
    ns = runpy.run_path(str(GEN), run_name="notebook_generator")
    ns["build_02"](out)
