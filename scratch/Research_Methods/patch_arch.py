import io

p = 'docs/Project/Main/Architecture.md'
s = io.open(p, encoding='utf-8', newline='').read()

old = "                                  (rerun 2026-11-20: novelty10/diversity10)\n"
new = ("                                  (rerun 2026-11-20: novelty10/diversity10)\n"
       "                                  (rerun 2026-11-26: SUA LOI lech muc tieu 1 buoc trong\n"
       "                                   SeqData.batch — y = item ke tiep, khong phai x)\n")

n = s.count(old)
print('occurrences of rerun-20 line:', n)
if n >= 1:
    # only replace the first (the one right after 13_sasrec_ce)
    i = s.find(old, s.find('13_sasrec_ce'))
    s = s[:i] + new + s[i + len(old):]
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('patched')
else:
    print('NO CHANGE')

