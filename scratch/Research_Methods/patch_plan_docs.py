import io

# --- 05_Benchmark ... ---
p = 'docs/Project/Plans/Research/Implementation/05_Benchmark_Chi_Phi_Van_Hanh_RQ3.md'
s = io.open(p, encoding='utf-8', newline='').read()
anchor = "Phần bổ sung 2026-11-25 là benchmark GPU riêng, xem §8 cuối file; không thay thế số runtime canonical ở trên."
add = (anchor +
       "\n>\n"
       "> **Cập nhật 2026-11-26:** canonical SASRec+CE (notebook 13) được chạy lại sau khi sửa lỗi "
       "lệch mục tiêu 1 bước ở `src/audit/sasrec.py::SeqData.batch` (xem `MetErrors/python.md` §5). "
       "Run mới: `20261126_122314_13_sasrec_ce_9ff61016`. Benchmark chi phí GPU (§8, "
       "`reports/gpu_cost_benchmark.json`, `benchmark_id = gpu_cost_20261125_224924`) **không bị ảnh hưởng** — "
       "đó là đo chi phí, không phải số chất lượng; không chạy lại.")
assert s.count(anchor) == 1, s.count(anchor)
s = s.replace(anchor, add)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('patched 05_Benchmark')

# --- TEMP.md ---
p = 'docs/Project/Plans/Research/Others/TEMP.md'
s = io.open(p, encoding='utf-8', newline='').read()
anchor2 = "> **Mở lại 2026-11-25:** chỉ bổ sung benchmark chi phí GPU riêng (xem cuối file). Các quyết định cũ — 1 seed, không Nemenyi, không EASE/BPR, không trộn số A/B — giữ nguyên."
add2 = (anchor2 +
        "\n\n> **Mở lại 2026-11-26:** phát hiện + sửa lỗi **lệch mục tiêu 1 bước** trong "
        "`src/audit/sasrec.py::SeqData.batch` (`y = seg` thay vì `y = seg[1:]`) — model đang học copy input, "
        "không học next-item. Chạy lại SASRec: run `20261126_122314_13_sasrec_ce_9ff61016`. "
        "Số SASRec cũ (`20261118_144646_...8225755a`, `20261120_005943_...f31d7945`) giữ làm truy vết, "
        "**không ghi đè**. Chi tiết lỗi + cách nhận biết: `docs/Project/Main/MetErrors/python.md` §5. "
        "Benchmark GPU 2026-11-25 không bị ảnh hưởng (đo chi phí, không phải chất lượng).")
assert s.count(anchor2) == 1, s.count(anchor2)
s = s.replace(anchor2, add2)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('patched TEMP.md')

