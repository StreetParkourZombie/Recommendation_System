# -*- coding: utf-8 -*-
from io import open
from pathlib import Path

BASE = Path(r"D:\Master Exers\Big Data\Recomendation_System")


def apply(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count == 0 and new in text:
        print("SKIP", path.relative_to(BASE), old[:70])
        return
    if count != 1:
        raise SystemExit("Expected one occurrence: %s :: %r (found %d)" % (path, old[:80], count))
    path.write_text(text.replace(old, new), encoding="utf-8", newline="")
    print("OK", path.relative_to(BASE), old[:70])


S = BASE / "docs/Project/Main/System_Context.md"
apply(S, "| `runs/<run_id>/outputs/comparison.json` | so sánh **5 mô hình** × 3 split (notebook 09, run `20261118_151159_..._1e0f72fa`) |",
      "| `runs/<run_id>/outputs/comparison.json` | so sánh **5 mô hình** × 3 split (notebook 09, run `20261126_134605_..._6b0b99be`) |")
apply(S, "| `runs/<run_id>/outputs/paired_stats.json` | 20 cặp kiểm định Wilcoxon + 95% CI + rank-biserial r (notebook 12, run `20261118_151202_..._9b864f59`) |",
      "| `runs/<run_id>/outputs/paired_stats.json` | 20 cặp kiểm định Wilcoxon + 95% CI + rank-biserial r (notebook 12, run `20261126_134612_..._54c01e2b`) |")
apply(S, "> **Bản chính thức hiện nay là §12.2b + [`Metrics.md`](Metrics.md) §4.10–4.11**: 20 cặp kiểm định trên 5 model, run `20261118_151202_12_paired_stats_9b864f59`.",
      "> **Bản chính thức hiện nay là §12.2b + [`Metrics.md`](Metrics.md) §4.10–4.11**: 20 cặp kiểm định trên 5 model, run `20261126_134612_12_paired_stats_54c01e2b`.")
apply(S,
      "SASRec `20261126_122314_13_sasrec_ce_9ff61016` (**sau sửa lỗi lệch mục tiêu 1 bước ở `SeqData.batch`**; run cũ `20261118_144646_...8225755a` / `20261120_005943_...f31d7945` giữ làm truy vết, xem `MetErrors/python.md` §5).",
      "SASRec `20261126_122314_13_sasrec_ce_9ff61016` (**sau sửa lỗi lệch mục tiêu 1 bước ở `SeqData.batch`**; NDCG `0,1570 / 0,1596 / 0,0904`; run cũ `20261118_144646_...8225755a` / `20261120_005943_...f31d7945` giữ làm truy vết, xem `MetErrors/python.md` §5).")
apply(S,
      "Nguồn run per-user cuối: MostPopular `20261118_144642_...eaa120f4`, ALS `20261118_144944_...aaf45746`, Random `20261118_144717_...d8644ac1`, ItemKNN `20261118_150305_...0b7511ee`, SASRec `20261126_122314_...9ff61016` (sau sửa lỗi target shift). Artifact: `paired_stats.json` (20 cặp).",
      "Nguồn run per-user cuối: MostPopular `20261120_004801_...cde8a34b`, ALS `20261120_012429_...73a9947b`, Random `20261120_004945_...dc453187`, ItemKNN `20261120_005139_...979f28e2`, SASRec `20261126_122314_...9ff61016` (sau sửa lỗi target shift). Artifact: `paired_stats.json` (20 cặp, 8 cặp SASRec mới).")

P = BASE / "docs/Project/Plans/Research/01_De_tai_va_Ke_hoach.md"
apply(P, "### 7.3b Số chính thức — đường C/D/E (2026-11-20, `runs/20261120_012944_09_compare_and_reversal_21d0811a`)",
      "### 7.3b Số chính thức — đường F sau sửa SASRec (2026-11-26, `runs/20261126_134605_09_compare_and_reversal_6b0b99be`)")
apply(P, "| NDCG@10 — SASRec+CE | 0,0163 | 0,0187 | 0,0067 |",
      "| NDCG@10 — SASRec+CE | 0,1570 | 0,1596 | 0,0904 |")
apply(P,
      "> Đọc bảng này: **thứ hạng giữa 5 model không đảo khi so với sàn**, nhưng ngôi đầu đổi chỗ ItemKNN ↔ ALS ở 2/3 split (`best_model_reversals_found = 2`) — khác biệt nhỏ hơn sai số thực hành.",
      "> Đọc bảng này: SASRec dẫn temporal + LOO, thua ItemKNN/ALS ở random (SLI 98,92%). Ngôi đầu ItemKNN ↔ ALS ở cặp kinh điển đổi chỗ 2/3 split; SASRec không có bằng chứng thắng tuyệt đối (1 seed, tuning 0, eval subset).")

for rel in [
    "docs/Project/Main/Presentation/Plans/00_Slide_Plan.md",
    "docs/Project/Main/Presentation/Plans/Plan.md",
]:
    F = BASE / rel
    apply(F, "| SASRec+CE (GPU) | 0,0163 | 0,0188 | 0,0067 |",
          "| SASRec+CE (GPU, sau sửa) | 0,1570 | 0,1596 | 0,0904 |")
    apply(F, "2. `fig_interaction.png` đã đọc từ `runs\\20261120_012944_09_compare_and_reversal_21d0811a` — giữ, nhưng đổi hardcode path thành tham số `--run`.",
          "2. `fig_interaction.png` đọc từ `runs\\20261126_134605_09_compare_and_reversal_6b0b99be` — giữ, nhưng đổi hardcode path thành tham số `--run`.")
    apply(F, "| 2 | Thêm `--run` CLI, mặc định `20261120_012944_09_compare_and_reversal_21d0811a` |",
          "| 2 | Thêm `--run` CLI, mặc định `20261126_134605_09_compare_and_reversal_6b0b99be` |")

SC = BASE / "docs/Project/Main/Presentation/Scripts/Script_ThuyetTrinh_15Slides.md"
apply(SC, "Số thật ngày 20/11/2026.", "Số thật ngày 26/11/2026.")
apply(SC, "SASRec 0,0163 / 0,0187 / 0,0067.", "SASRec 0,1570 / 0,1596 / 0,0904 (sau sửa target).")
apply(SC,
      "SASRec thấp là điều kiện GPU local + 1 seed + tuning_budget=0, không phải bằng chứng SOTA yếu.",
      "SASRec dẫn temporal + LOO, thua ItemKNN/ALS ở random (SLI 98,92%); GPU local, 1 seed, tuning_budget=0, eval subset — không phải bằng chứng SOTA yếu.")
apply(SC,
      "| SASRec thấp, SOTA hư à? | Không. GPU local, seed 42, tuning_budget=0; em gọi là đối chuẩn, không phải mô hình thắng. |",
      "| SASRec có thắng tuyệt đối không? | Không. Sau sửa target: dẫn temporal + LOO, thua ItemKNN/ALS ở random (SLI 98,92%); seed 42, tuning_budget=0, eval subset; em gọi là đối chuẩn, không phải mô hình thắng tuyệt đối. |")
print("DONE")
