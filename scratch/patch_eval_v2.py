import io

p = 'src/audit/sasrec.py'
s = io.open(p, encoding='utf-8', newline='').read()

old = """            x, _ = data.batch(rows, torch, device)
            if x.shape[1] < 2:
                continue
            truth_item = x[:, -1].cpu().numpy()
            xt = x[:, :-1].contiguous()
"""
new = """            x, y = data.batch(rows, torch, device)
            if x.shape[1] < 2:
                continue
            truth_item = (y[:, :-1][y[:, :-1] >= 0] + 1).cpu().numpy()
            xt = x[:, :-1].contiguous()
"""
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('patched evaluate_ndcg to use y')

