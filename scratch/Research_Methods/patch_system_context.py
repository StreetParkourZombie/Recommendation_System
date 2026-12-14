import io

p = 'docs/Project/Main/System_Context.md'
s = io.open(p, encoding='utf-8', newline='').read()

old = "Số FULL run cuối: ALS `20261118_144944_08_als_implicit_aaf45746`, ItemKNN `20261118_150305_11_itemknn_baseline_0b7511ee`, Random `20261118_144717_10_random_baseline_d8644ac1`, MostPopular `20261118_144642_06_mostpopular_baseline_eaa120f4`, SASRec `20261118_144646_13_sasrec_ce_8225755a`."
new = ("Số FULL run cuối: ALS `20261118_144944_08_als_implicit_aaf45746`, ItemKNN `20261118_150305_11_itemknn_baseline_0b7511ee`, "
       "Random `20261118_144717_10_random_baseline_d8644ac1`, MostPopular `20261118_144642_06_mostpopular_baseline_eaa120f4`, "
       "SASRec `20261126_122314_13_sasrec_ce_9ff61016` (**sau sửa lỗi lệch mục tiêu 1 bước ở `SeqData.batch`**; "
       "run cũ `20261118_144646_...8225755a` / `20261120_005943_...f31d7945` giữ làm truy vết, "
       "xem `MetErrors/python.md` §5).")

assert s.count(old) == 1, s.count(old)
s = s.replace(old, new)

old2 = "Nguồn run per-user cuối: MostPopular `20261118_144642_...eaa120f4`, ALS `20261118_144944_...aaf45746`, Random `20261118_144717_...d8644ac1`, ItemKNN `20261118_150305_...0b7511ee`, SASRec `20261118_144646_...8225755a`. Artifact: `paired_stats.json` (20 cặp)."
new2 = ("Nguồn run per-user cuối: MostPopular `20261118_144642_...eaa120f4`, ALS `20261118_144944_...aaf45746`, "
        "Random `20261118_144717_...d8644ac1`, ItemKNN `20261118_150305_...0b7511ee`, "
        "SASRec `20261126_122314_...9ff61016` (sau sửa lỗi target shift). Artifact: `paired_stats.json` (20 cặp).")

assert s.count(old2) == 1, s.count(old2)
s = s.replace(old2, new2)

io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('patched System_Context.md')

