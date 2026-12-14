from pathlib import Path
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py')
s=p.read_text(encoding='utf-8').replace('\r\n','\n')
i=s.index('Bảng dưới: benchmark_gpu_cost_20261125_224924')
j=s.index('ở bảng trên.")',i)+len('ở bảng trên.")')
print(repr(s[i:j]))

