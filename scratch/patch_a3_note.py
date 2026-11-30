from pathlib import Path
p=Path(r'D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py')
s=p.read_text(encoding='utf-8').replace('\r\n','\n')
i=s.index('Bảng dưới: benchmark_gpu_cost_20261125_224924')
line_start=s.rfind('\n',0,i)+1
j=s.index('ở bảng trên."',i)+len('ở bảng trên."')
old=s[line_start:j]
new='''         "Bảng dưới: benchmark_gpu_cost_20261125_224924, 15/15 COMPLETED, 5 mô hình × 3 split "
         "trên cùng RTX 4050. benchmark_wall_seconds = 1015,43 là thời gian session resume, "
         "không phải tổng 2 session. RAM lấy tại ranh giới phase; VRAM là peak allocated "
         "của model_total, thấp hơn đỉnh từng pha (ItemKNN fit LOO 13.272,09 MiB). "
         "Chưa có Latency P99, throughput chuẩn TPS/FPS và FLOP: file chỉ có wall/CPU/RAM/VRAM/I/O. "
         "Score phase cho phép tính trung bình ms/người cho 4 baseline; SASRec score ≈ 0 nên "
         "không suy throughput từ đó. 4 baseline dùng implementation GPU mới chỉ để đo chi phí, "
         "ItemKNN dùng item-blocked sparse co-count block=2048, không phải scipy canonical. "
         "ndcg10_probe chỉ sanity check; NDCG canonical vẫn ở comparison.json. Không so bảng "
         "này với runtime CPU ở bảng trên."'''
print('OLD:',repr(old[:200]))
p.write_bytes(s.replace(old,new,1).replace('\n','\r\n').encode('utf-8'))
print('patched A3 caveat by slice')
