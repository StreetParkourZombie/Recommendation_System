from pathlib import Path

ROOT = Path(r"D:\Master Exers\Big Data\Recomendation_System")
FILES = [
    "docs/Project/Main/Architecture.md",
    "docs/Project/Main/Document_Indexing.md",
    "docs/Project/Main/Drawbacks.md",
    "docs/Project/Main/Metrics.md",
    "docs/Project/Main/System_Context.md",
    "docs/Project/Plans/Research/Implementation/05_Benchmark_Chi_Phi_Van_Hanh_RQ3.md",
]

NEW_COMPARE = "20261126_134605_09_compare_and_reversal_6b0b99be"
OLD_COMPARE = "20261120_012944_09_compare_and_reversal_21d0811a"
NEW_PAIRED = "20261126_134612_12_paired_stats_54c01e2b"
OLD_PAIRED = "20261118_151202_12_paired_stats_9b864f59"

REPLACEMENTS = {
    "docs/Project/Main/Architecture.md": [
        (
            "| L7 | `reversals_found == 0` hoặc liệt kê rõ cặp đảo chiều | ✅ PASS (0 ở 3/3 cặp so với sàn; `best_model_reversals_found = 2`) | `20261118_151159_09_compare_and_reversal_1e0f72fa` (ghép **5 model**; bản 4 model: `20261118_022749_..._c9482d3f`; rerun 2026-11-20 `20261120_012944_09_compare_and_reversal_21d0811a` (thêm `friedman`) |",
            "| L7 | `reversals_found == 0` hoặc liệt kê rõ cặp đảo chiều | ✅ PASS (0 ở 3/3 cặp so với sàn; `best_model_reversals_found = 2`) | `20261118_151159_..._1e0f72fa` (ghép **5 model**); rerun 2026-11-20 `20261120_012944_..._21d0811a` (thêm `friedman`); rerun 2026-11-26 sau sửa SASRec `20261126_134605_09_compare_and_reversal_6b0b99be` (canonical) |",
        ),
        (
            "| L12 | Mọi cặp kiểm định: `n_paired >= 30`, báo đủ p + 95% CI + r | ✅ PASS (**20/20 cặp, 5 model**, min n=6.214; CI không chứa 0 ở 19/20, ngoại lệ ALS-vs-ItemKNN ở LOO p=0,153) | `20261118_151202_12_paired_stats_9b864f59` (bản 12 cặp: `20261118_022320_..._077f538e`) |",
            "| L12 | Mọi cặp kiểm định: `n_paired >= 30`, báo đủ p + 95% CI + r | ✅ PASS (**20/20 cặp, 5 model**, min n=6.214; mọi cặp SASRec sau sửa p<0,05) | `20261118_151202_..._9b864f59` (nền 20 cặp); rerun 2026-11-26 sau sửa SASRec `20261126_134612_12_paired_stats_54c01e2b` (canonical) |",
        ),
    ],
    "docs/Project/Main/Document_Indexing.md": [
        (
            "| [09_compare_and_reversal.ipynb](file:///d:/Master%20Exers/Big%20Data/Recomendation_System/notebooks/jupyter/09_compare_and_reversal.ipynb) | So sánh 5 mô hình × 3 split (Random/MostPopular/ALS/ItemKNN/SASRec), kiểm tra đảo chiều thứ hạng + đảo chiều ngôi đầu, xuất RQ1, Friedman (rerun 20/11) | **L7 PASS** | `20261120_012944_09_compare_and_reversal_21d0811a` (rerun 20/11 thêm `friedman`; trước `20261118_151159_..._1e0f72fa`) |",
            "| [09_compare_and_reversal.ipynb](file:///d:/Master%20Exers/Big%20Data/Recomendation_System/notebooks/jupyter/09_compare_and_reversal.ipynb) | So sánh 5 mô hình × 3 split (Random/MostPopular/ALS/ItemKNN/SASRec), kiểm tra đảo chiều thứ hạng + đảo chiều ngôi đầu, xuất RQ1, Friedman (rerun 26/11) | **L7 PASS** | `20261126_134605_09_compare_and_reversal_6b0b99be` (canonical sau sửa SASRec; rerun 20/11 `20261120_012944_..._21d0811a` giữ truy vết; trước `20261118_151159_..._1e0f72fa`) |",
        ),
        (
            "| [12_paired_stats.ipynb](file:///d:/Master%20Exers/Big%20Data/Recomendation_System/notebooks/jupyter/12_paired_stats.ipynb) | Kiểm định cặp per-user (Wilcoxon signed-rank + 95% CI + rank-biserial r) trên `.npz` đã lưu, 20 cặp, không chạy lại pipeline | **L12 PASS** | `20261118_151202_12_paired_stats_9b864f59` |",
            "| [12_paired_stats.ipynb](file:///d:/Master%20Exers/Big%20Data/Recomendation_System/notebooks/jupyter/12_paired_stats.ipynb) | Kiểm định cặp per-user (Wilcoxon signed-rank + 95% CI + rank-biserial r) trên `.npz` đã lưu, 20 cặp, không chạy lại pipeline | **L12 PASS** | `20261126_134612_12_paired_stats_54c01e2b` (canonical sau sửa SASRec; nền `20261118_151202_..._9b864f59`) |",
        ),
    ],
    "docs/Project/Main/Drawbacks.md": [
        (
            "- Đường E (2026-11-18, cuối): thêm SASRec GPU + MRR cho cả 5 model; `comparison.json` `20261118_151159_09_compare_and_reversal_1e0f72fa`, `paired_stats.json` `20261118_151202_12_paired_stats_9b864f59` (20 cặp, min n=6.214). NDCG/ALS giữ nguyên đường D — bằng chứng pipeline ổn định khi ghép model thứ 5. **Số SASRec ở đường E là trước khi sửa target; đã thay bằng run 2026-11-26 ở báo cáo cuối.**",
            "- Đường E (2026-11-18, cuối): thêm SASRec GPU + MRR cho cả 5 model; `comparison.json` `20261118_151159_..._1e0f72fa`, `paired_stats.json` `20261118_151202_..._9b864f59` (20 cặp, min n=6.214). NDCG/ALS giữ nguyên đường D — bằng chứng pipeline ổn định khi ghép model thứ 5. **Canonical hiện tại:** `comparison.json` `20261126_134605_09_compare_and_reversal_6b0b99be`, `paired_stats.json` `20261126_134612_12_paired_stats_54c01e2b` (sau sửa target SASRec); run cũ giữ truy vết.",
        ),
    ],
    "docs/Project/Main/Metrics.md": [
        (
            "| **E** | 2026-11-20 | **chuẩn hiện hành — 5 model + Friedman** | `runs/20261120_012944_09_compare_and_reversal_21d0811a` |",
            "| **E** | 2026-11-20 | nền 5 model + Friedman; giữ truy vết | `runs/20261120_012944_09_compare_and_reversal_21d0811a` |\n| **E-fix** | 2026-11-26 | **chuẩn hiện hành — SASRec next-item sau sửa target** | `runs/20261126_134605_09_compare_and_reversal_6b0b99be`; paired `20261126_134612_12_paired_stats_54c01e2b` |",
        ),
        (
            "**Luật:** đề cương/báo cáo/slide chỉ được trích **C, D, E**. Mục §4 và §4.4 giữ số đường A nguyên văn để truy vết — **không** xoá, **không** trích.",
            "**Luật:** đề cương/báo cáo/slide chỉ được trích **C, D, E-fix**. Với SASRec, trích số 2026-11-26 ở §4.10b — không trích số trước sửa ở §4.10. Mục §4 và §4.4 giữ số đường A nguyên văn để truy vết — **không** xoá, **không** trích.",
        ),
        (
            "> **Đường chính thức hiện nay là §4.10** (notebook 12, 20 cặp, 5 model, run `20261118_151202_..._9b864f59`). §4.9 là nền 12 cặp/4 model; §4.4 là đường A lịch sử (2 model, subsample) — **không trích số từ §4.4 cho slide/đề cương**.",
            "> **Đường chính thức hiện nay là §4.11** (notebook 12, 20 cặp, 5 model, run `20261126_134612_..._54c01e2b` — canonical sau sửa SASRec; nền `20261118_151202_..._9b864f59`). §4.9 là nền 20 cặp/5 model trước sửa; §4.4 là đường A lịch sử (2 model, subsample) — **không trích số từ §4.4 cho slide/đề cương**.",
        ),
        (
            "Điều kiện đo: Spark 4.2.0, `local[4]`, `driver_memory` 6g (ItemKNN 10g), 16 logical CPU, seed 42, FULL 162.541 user. Nguồn run cuối (đã re-run có MRR): ALS `20261118_144944_08_als_implicit_aaf45746`, ItemKNN `20261118_150305_11_itemknn_baseline_0b7511ee`, Random `20261118_144717_10_random_baseline_d8644ac1`, MostPopular `20261118_144642_06_mostpopular_baseline_eaa120f4`, SASRec `20261118_144646_13_sasrec_ce_8225755a`, ghép đối chiếu `20261118_151159_09_compare_and_reversal_1e0f72fa`, kiểm định cặp `20261118_151202_12_paired_stats_9b864f59`. Run cũ (17–18/11) giữ truy vết, không trích số vào bảng cuối.",
            "Điều kiện đo: Spark 4.2.0, `local[4]`, `driver_memory` 6g (ItemKNN 10g), 16 logical CPU, seed 42, FULL 162.541 user. Nguồn bản gốc (2026-11-18, đã re-run có MRR): ALS `20261118_144944_08_als_implicit_aaf45746`, ItemKNN `20261118_150305_11_itemknn_baseline_0b7511ee`, Random `20261118_144717_10_random_baseline_d8644ac1`, MostPopular `20261118_144642_06_mostpopular_baseline_eaa120f4`, SASRec `20261118_144646_13_sasrec_ce_8225755a`, ghép đối chiếu `20261118_151159_09_compare_and_reversal_1e0f72fa`, kiểm định cặp `20261118_151202_12_paired_stats_9b864f59`. **Canonical hiện tại:** SASRec `20261126_122314_13_sasrec_ce_9ff61016`, compare `20261126_134605_09_compare_and_reversal_6b0b99be`, paired `20261126_134612_12_paired_stats_54c01e2b` (§4.10b). Bản gốc giữ truy vết, không trích SASRec vào bảng cuối.",
        ),
        (
            "### 4.10 MRR@10 — 5 model, 3 split (2026-11-18, số cuối)",
            "### 4.10 MRR@10 — 5 model, 3 split (2026-11-18, số gốc trước sửa SASRec)",
        ),
        (
            "Nguồn: `comparison.json` (`20261118_151159_09_compare_and_reversal_1e0f72fa`) + 5 summary run cuối.",
            "Nguồn bản gốc: `comparison.json` (`20261118_151159_09_compare_and_reversal_1e0f72fa`) + 5 summary run cuối. Không dùng bảng này để trích SASRec vào báo cáo cuối.",
        ),
        (
            "SASRec + CE chạy GPU RTX 4050 6 GB (`torch 2.14.1+cu126`, CUDA 12.6), fit **toàn bộ 162.541 user** nhưng đánh giá trên **subset user** (`val_fraction_users = 0.1`, eval 158.472 / 6.211 / 95.938 user); mọi cặp Wilcoxon có SASRec dùng **giao user**. `tuning_budget = 0`, 1 seed — bảng trên là số trước sửa lỗi target; số sau sửa ở §4.10b. Không dùng bảng này để kết luận SOTA. 4 baseline chạy CPU Spark `local[4]` — **KHÔNG so sánh runtime GPU-vs-CPU**. Số smoke (`0,1064`, 1 split, 2.933 user) không xuất hiện ở bảng này.",
            "SASRec + CE chạy GPU RTX 4050 6 GB (`torch 2.14.1+cu126`, CUDA 12.6), fit **toàn bộ 162.541 user** nhưng đánh giá trên **subset user** (`val_fraction_users = 0.1`, eval 158.472 / 6.211 / 95.938 user ở bản gốc); mọi cặp Wilcoxon có SASRec dùng **giao user**. `tuning_budget = 0`, 1 seed — bảng trên là số trước sửa lỗi target; số canonical sau sửa ở §4.10b. Không dùng bảng này để kết luận SOTA. 4 baseline chạy CPU Spark `local[4]` — **KHÔNG so sánh runtime GPU-vs-CPU**. Số smoke (`0,1064`, 1 split, 2.933 user) không xuất hiện ở bảng này.",
        ),
        (
            "Run nền `20261118_151202_12_paired_stats_9b864f59` — 12 cặp nền; run tổng 20 cặp sau sửa SASRec `20261126_134612_12_paired_stats_54c01e2b`, mọi cặp `n_paired ≥ 30`, artifact `paired_stats.json`.",
            "Run nền `20261118_151202_12_paired_stats_9b864f59` — 20 cặp nền; run tổng 20 cặp sau sửa SASRec `20261126_134612_12_paired_stats_54c01e2b` (canonical), mọi cặp `n_paired ≥ 30`, artifact `paired_stats.json`.",
        ),
        (
            "#### 4.12.4 Chi phí vận hành — số re-run 2026-11-20",
            "#### 4.12.4 Chi phí vận hành — SASRec cập nhật 2026-11-26, 4 baseline re-run 2026-11-20",
        ),
        (
            "Re-run 5 notebook để lấy novelty/diversity nên `total_seconds` thay đổi nhẹ so với §4.7 (cùng máy, cùng `local[4]`, cùng seed — chênh do dao động I/O). Bảng §4.7 vẫn giữ làm bản gốc; **bảng dưới là bản dùng cho báo cáo cuối** vì cùng một đợt run với novelty/diversity.",
            "Re-run 5 notebook để lấy novelty/diversity nên `total_seconds` thay đổi nhẹ so với §4.7 (cùng máy, cùng `local[4]`, cùng seed — chênh do dao động I/O). Bảng §4.7 vẫn giữ làm bản gốc; **bảng dưới là bản dùng cho báo cáo cuối**. Dòng SASRec+CE lấy từ run sửa target `20261126_122314_13_sasrec_ce_9ff61016` (§4.10b); 4 baseline giữ re-run 2026-11-20.",
        ),
        (
            "| 13 SASRec+CE (mới) | `20261126_122314_13_sasrec_ce_9ff61016` |",
            "| 13 SASRec+CE (canonical sau sửa target) | `20261126_122314_13_sasrec_ce_9ff61016` |",
        ),
        (
            "Nguồn: key `friedman` trong `runs/<run_id>/outputs/comparison.json`, block `(b3)` trong `rq1_answer.md`.",
            "Nguồn: key `friedman` trong `runs/<run_id>/outputs/comparison.json` (canonical `20261126_134605_09_compare_and_reversal_6b0b99be`), block `(b3)` trong `rq1_answer.md`.",
        ),
    ],
    "docs/Project/Main/System_Context.md": [
        (
            "| Kiểm định cặp (20 cặp) | `20261118_151202_12_paired_stats_9b864f59` |",
            "| Kiểm định cặp (20 cặp, canonical) | `20261126_134612_12_paired_stats_54c01e2b` (nền `20261118_151202_..._9b864f59`) |",
        ),
    ],
    "docs/Project/Plans/Research/Implementation/05_Benchmark_Chi_Phi_Van_Hanh_RQ3.md": [
        (
            "| Kiểm định cặp (20 cặp) | `20261118_151202_12_paired_stats_9b864f59` | `outputs/paired_stats.json` (bản 6 cặp cũ: `20261118_021517_..._f77a212b`) |",
            "| Kiểm định cặp (20 cặp, canonical) | `20261126_134612_12_paired_stats_54c01e2b` | `outputs/paired_stats.json` (nền `20261118_151202_..._9b864f59`; bản 6 cặp cũ: `20261118_021517_..._f77a212b`) |",
        ),
        (
            "7. **Chi phí phần thống kê gần bằng 0**: run 09 bản 5 model (`20261118_151159_..._1e0f72fa`) tổng **0,88 s** (cộng `duration_seconds` mọi cell trong `manifest.json`: 0,008+0,007+0,006+0,831+0,017+0,009+0,003), run 12 bản 20 cặp (`20261118_151202_..._9b864f59`) **0,48 s** (0,418 + 0,064) — chỉ đọc `.npz`/ JSON đã lưu. Wilcoxon + 95% CI + rank-biserial r cho 20 cặp (lớn nhất 158.692 user ghép) không đáng kể so với 107,1 s của một split ALS → **kiểm định cặp không thể lý do bỏ qua**.",
            "7. **Chi phí phần thống kê gần bằng 0**: run 09 bản 5 model (`20261118_151159_..._1e0f72fa`) tổng **0,88 s** (cộng `duration_seconds` mọi cell trong `manifest.json`: 0,008+0,007+0,006+0,831+0,017+0,009+0,003), run 12 bản 20 cặp (`20261118_151202_..._9b864f59`) **0,48 s** (0,418 + 0,064); rerun canonical 2026-11-26: 09 `20261126_134605_..._6b0b99be` **3,78 s**, 12 `20261126_134612_..._54c01e2b` **0,846 s** — chỉ đọc `.npz`/ JSON đã lưu. Wilcoxon + 95% CI + rank-biserial r cho 20 cặp (lớn nhất 158.692 user ghép) không đáng kể so với 107,1 s của một split ALS → **kiểm định cặp không thể lý do bỏ qua**.",
        ),
        (
            "- [ ] Bảng slide 12: bold tốt nhất, underline nhì, `(*)` p<0,05 — lấy nguồn dấu sao từ `paired_stats.json` (run `20261118_151202_..._9b864f59`).",
            "- [ ] Bảng slide 12: bold tốt nhất, underline nhì, `(*)` p<0,05 — lấy nguồn dấu sao từ `paired_stats.json` (run canonical `20261126_134612_..._54c01e2b`).",
        ),
        (
            "Run id đợt này: `20261120_004801_06_..._cde8a34b` (MostPopular), `20261120_012429_08_..._73a9947b` (ALS), `20261120_004945_10_..._dc453187` (Random), `20261120_005139_11_..._979f28e2` (ItemKNN), `20261120_005943_13_..._f31d7945` (SASRec), ghép đối chiếu `20261120_012944_09_..._21d0811a`. Chi tiết chỉ số: `Metrics.md` §4.12.",
            "Run id đợt 2026-11-20: `20261120_004801_06_..._cde8a34b` (MostPopular), `20261120_012429_08_..._73a9947b` (ALS), `20261120_004945_10_..._dc453187` (Random), `20261120_005139_11_..._979f28e2` (ItemKNN), `20261120_005943_13_..._f31d7945` (SASRec trước sửa), ghép đối chiếu `20261120_012944_09_..._21d0811a`. **Run SASRec canonical sau sửa:** `20261126_122314_13_..._9ff61016`; ghép `20261126_134605_09_..._6b0b99be`; paired `20261126_134612_12_..._54c01e2b`. Chi tiết chỉ số: `Metrics.md` §4.10b + §4.12.",
        ),
    ],
}

for rel in FILES:
    path = ROOT / rel
    text = path.read_text(encoding="utf-8")
    original = text
    for old, new in REPLACEMENTS.get(rel, []):
        count = text.count(old)
        if count != 1:
            print(f"SKIP {rel}: expected 1, found {count} :: {old[:90]!r}")
            continue
        text = text.replace(old, new)
    if text != original:
        path.write_text(text, encoding="utf-8")
        print(f"OK {rel}")
    else:
        print(f"NOCHANGE {rel}")

