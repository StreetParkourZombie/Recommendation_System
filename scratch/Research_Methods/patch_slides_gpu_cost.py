# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(r"D:\Master Exers\Big Data\Recomendation_System\scripts\generate_slides.py")
text = p.read_text(encoding="utf-8")


def rep(old, new, count=1):
    found = text.count(old)
    assert found == count, "expected %d, found %d for %r" % (count, found, old[:90])
    return text.replace(old, new)


text = rep(
    "Chạy riêng trên GPU, không so thời gian CPU.",
    "Đã đo thêm chi phí trên cùng RTX 4050.",
)

text = rep(
    '"Bốn mô hình chạy Spark CPU local[4]; SASRec chạy RTX 4050 6 GB.",',
    '"Bốn mô hình chạy Spark CPU local[4]; SASRec chạy RTX 4050 6 GB.\\n"\n'
    '           "Riêng benchmark chi phí: cả 5 mô hình chạy cùng RTX 4050 6 GB.",',
)

text = rep(
    '"Tham số chi tiết hơn ở phụ lục A3. Không dùng EASE, không so "\n'
    '           "thời gian CPU với GPU.",',
    '"Tham số chi tiết hơn ở phụ lục A3. Không dùng EASE. Không so "\n'
    '           "thời gian CPU với GPU ở bảng chất lượng.",',
)

s16_old = (
    'notes(s, "SASRec + CE là đối chuẩn SOTA chạy lại, không phải mô hình thắng. "\n'
    '          "Tuning budget = 0 cho SASRec theo run; các baseline dùng cấu hình "\n'
    '          "cố định. Không so runtime CPU/GPU vì phần cứng khác nhau.")'
)
s16_new = (
    'notes(s, "SASRec + CE là đối chuẩn SOTA chạy lại, không phải mô hình thắng. "\n'
    '          "Tuning budget = 0 cho SASRec theo run; các baseline dùng cấu hình "\n'
    '          "cố định. Đợt benchmark riêng dùng cùng RTX 4050 cho cả 5 mô hình; "\n'
    '          "chỉ báo chi phí, không thay điểm số canonical, không so với runtime "\n'
    '          "CPU ở bảng chất lượng.")'
)
assert s16_old in text
text = text.replace(s16_old, s16_new, 1)

text = rep(
    '"Không so thời gian CPU với GPU; không đo bộ nhớ; không chạy "\n'
    '           "Nemenyi; chưa đo \'bất ngờ\' vì thiếu mô hình mốc.\\n"',
    '"Không so thời gian CPU với GPU ở bảng chất lượng; đã có benchmark "\n'
    '           "chi phí riêng trên cùng GPU. Chưa chạy Nemenyi; chưa đo \'bất ngờ\' "\n'
    '           "vì thiếu mô hình mốc.\\n"',
)

text = rep(
    '("Hướng thêm", "Còn việc", ["Thêm seed, thêm tập.", "Độ bộ nhớ, chỉnh SASRec."], NAVY, PAPER),',
    '("Hướng thêm", "Còn việc", ["Thêm seed, thêm tập.", "Chỉnh SASRec, thêm so sánh."], NAVY, PAPER),',
)

text = rep(
    'notes(s, "Đưa giới hạn trước khi hội đồng hỏi. Không overclaim về ổn định, "\n'
    '          "bộ nhớ hay SOTA replication.")',
    'notes(s, "Đưa giới hạn trước khi hội đồng hỏi. Đã đo RAM/VRAM/đĩa ở benchmark "\n'
    '          "chi phí riêng, nhưng vẫn không overclaim về ổn định hay SOTA "\n'
    '          "replication.")',
)

old_a3 = '''# ---- A3 ----
s = appendix_slide("Tham số và cấu hình máy", "A3")
add_table(s, [
    ["Mô hình", "Tham số chính", "Phạm vi fit", "Thời gian (t/g/c)"],
    ["Random", "seed 42; chọn đều từ catalog", "FULL 162.541 người", "48,1 / 17,1 / 34,2 s"],
    ["MostPopular", "xếp theo số lượt chấm", "FULL 162.541 người", "10,5 / 2,5 / 3,8 s"],
    ["ItemKNN", "100 hàng xóm; cosine", "FULL 162.541 người", "203,1 / 88,0 / 172,3 s"],
    ["ALS", "rank 16; maxIter 8; alpha 10; reg 0,05", "FULL 162.541 người", "103,7 / 65,9 / 91,6 s"],
    ["SASRec + CE", "maxlen 50; 1 block; 1 head; lr 0,001", "FULL 162.541 người", "558,2 / 332,1 / 564,1 s GPU"],
], 0.40, 1.42, 12.52, 2.82,
    col_widths=[1.9, 5.2, 2.4, 3.0], header_size=13, body_size=12.5,
    name="decor_a3_table")
add_table(s, [
    ["Hạng mục", "Giá trị"],
    ["Spark", "4.2.0 · local[4] · driver 6g · CPU"],
    ["SASRec CUDA", "torch 2.14.1+cu126 · CUDA 12.6 · RTX 4050 Laptop 6.140 MiB"],
    ["Ngưỡng liên quan", "rating ≥ 4,0"],
    ["Ngưỡng min_train", "5 lượt"],
    ["Seed", "42 · một seed duy nhất"],
    ["Tuning budget", "SASRec 0; baseline giữ cấu hình cố định"],
], 0.40, 4.48, 12.52, 2.14,
    col_widths=[3.0, 9.5], header_size=13, body_size=12.5,
    name="decor_a3_env")
notes(s, "t/g/c = trộn ngẫu nhiên / theo mốc thời gian / giữ lượt cuối. "
         "Không cộng dồn thời gian giữa CPU và GPU thành một bảng xếp hạng "
         "chung. Thời gian lấy từ tổng seconds trong từng summary.")'''

new_a3 = '''# ---- A3 ----
s = appendix_slide("Tham số và cấu hình máy", "A3")
add_table(s, [
    ["Mô hình", "Tham số chính", "Phạm vi fit", "Thời gian (t/g/c)"],
    ["Random", "seed 42; chọn đều từ catalog", "FULL 162.541 người", "48,1 / 17,1 / 34,2 s"],
    ["MostPopular", "xếp theo số lượt chấm", "FULL 162.541 người", "10,5 / 2,5 / 3,8 s"],
    ["ItemKNN", "100 hàng xóm; cosine", "FULL 162.541 người", "203,1 / 88,0 / 172,3 s"],
    ["ALS", "rank 16; maxIter 8; alpha 10; reg 0,05", "FULL 162.541 người", "103,7 / 65,9 / 91,6 s"],
    ["SASRec + CE", "maxlen 50; 1 block; 1 head; lr 0,001", "FULL 162.541 người", "558,2 / 332,1 / 564,1 s GPU"],
], 0.40, 1.38, 12.52, 2.60,
    col_widths=[1.9, 5.2, 2.4, 3.0], header_size=12, body_size=12,
    name="decor_a3_table")
add_table(s, [
    ["Mô hình", "Tổng 3 split (s)", "RAM max (MB)", "VRAM max (MiB)", "Đọc/ghi đĩa (MB)", "Tác vụ fit/score/eval"],
    ["MostPopular", "0,91", "2.878,88", "2.111,30", "0,00 / 0,02", "3 / 462.921 / 462.921"],
    ["Random", "441,11", "2.287,23", "2.110,90", "2.259,58 / 467,68", "0 / 462.921 / 462.921"],
    ["ALS_implicit", "382,73", "2.297,17", "2.481,19", "214,28 / 497,87", "48 / 462.921 / 462.921"],
    ["ItemKNN_cosine", "1.204,83", "10.543,03", "2.176,82", "3.042,71 / 1.800,45", "32.298.636 / 462.921 / 462.921"],
    ["SASRec_CE", "1.269,70", "10.722,14", "2.119,20", "823,06 / 1.377,34", "12 / 0 / 0"],
], 0.40, 4.06, 12.52, 2.18,
    col_widths=[2.0, 1.6, 1.5, 1.6, 2.2, 3.3], header_size=11, body_size=10.5,
    name="decor_a3_gpu_table")
add_caption(s, "Bảng dưới: benchmark chi phí riêng, 5 mô hình × 3 split, cùng RTX 4050 6 GB. "
               "Nguồn reports/gpu_cost_benchmark.json.",
             0.40, 6.28, 12.52, size=10)
notes(s, "Bảng trên: t/g/c = trộn ngẫu nhiên / theo mốc thời gian / giữ lượt cuối. "
         "Spark 4.2.0 local[4] driver 6g; SASRec CUDA torch 2.14.1+cu126, CUDA 12.6, "
         "RTX 4050 Laptop 6.140 MiB; rating >= 4.0; min_train 5; seed 42; "
         "tuning budget 0.\\n"
         "Bảng dưới: benchmark_gpu_cost_20261125_224924, 15/15 COMPLETED, 5 mô hình × 3 split "
         "trên cùng RTX 4050. benchmark_wall_seconds = 1015,43 là thời gian session resume, "
         "không phải tổng 2 session. RAM lấy tại ranh giới phase; VRAM là peak allocated; "
         "4 baseline dùng implementation GPU mới chỉ để đo chi phí, ItemKNN dùng item-blocked "
         "sparse co-count block=2048, không phải scipy canonical. ndcg10_probe chỉ sanity "
         "check; NDCG canonical vẫn ở comparison.json. Không so bảng này với runtime CPU "
         "ở bảng trên.")'''

assert old_a3 in text
text = text.replace(old_a3, new_a3, 1)

p.write_text(text, encoding="utf-8")
print("patched", p)
