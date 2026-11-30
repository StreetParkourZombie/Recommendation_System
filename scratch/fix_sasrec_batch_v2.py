import io

p = 'src/audit/sasrec.py'
s = io.open(p, encoding='utf-8', newline='').read()

old = """        rows = np.asarray(list(rows), dtype=np.int64)
        ln = self.lens[rows]
        width = int(ln.max())
        x = np.zeros((rows.size, width), dtype=np.int64)
        y = np.full((rows.size, width), -1, dtype=np.int64)
        for b, r in enumerate(rows.tolist()):
            s, e = int(self.offsets[r]), int(self.offsets[r + 1])
            seg = self.flat[s:e]
            n = seg.size
            x[b, width - n:] = seg + 1
            # Target = item KE TIEP (lech 1 buoc), khong phai chinh item dang
            # lam input. Vi tri cuoi khong co item ke tiep -> -1 de bi mask.
            # Truoc day dat y = seg (lech 0 buoc) nen model chi hoc phep copy
            # input; loss tut ve ~0,09 trong khi ln(n_items) ~ 10,55.
            nxt = np.full(n, -1, dtype=np.int64)
            if n > 1:
                nxt[:-1] = seg[1:]
            y[b, width - n:] = nxt
        return (
            torch.from_numpy(x).to(device),
            torch.from_numpy(y).to(device),
        )
"""

new = """        rows = np.asarray(list(rows), dtype=np.int64)
        ln = self.lens[rows]
        # width phai chua them 1 vi tri cho target cua item cuoi (next-item).
        # Neu width = max(ln), target cua item cuoi bi cat -> moi truong huong
        # nghi thay the bang item o vi tri truoc (batch sau). Ap dung cho CA
        # train va eval de hai pha cung mot tai lieu.
        width = int(ln.max()) + 1
        x = np.zeros((rows.size, width), dtype=np.int64)
        y = np.full((rows.size, width), -1, dtype=np.int64)
        for b, r in enumerate(rows.tolist()):
            s, e = int(self.offsets[r]), int(self.offsets[r + 1])
            seg = self.flat[s:e]
            n = seg.size
            # x: item tai j o vi tri width-n+j.
            x[b, width - n - 1:width - 1] = seg + 1
            # y tai cung vi tri = item KE TIEP. Vi tri cuoi cua x (j=n-1)
            # van co target hop le; vi tri padding cuoi (width-1) co y=-1,
            # bi train_model loc qua mask `valid = target >= 0`.
            if n > 0:
                y[b, width - n - 1:width - 1] = seg
            y[b, width - 1] = -1
        return (
            torch.from_numpy(x).to(device),
            torch.from_numpy(y).to(device),
        )
"""

assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('patched SeqData.batch width + shift')

