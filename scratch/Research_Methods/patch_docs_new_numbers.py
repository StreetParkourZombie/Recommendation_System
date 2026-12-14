# -*- coding: utf-8 -*-
from io import open
from pathlib import Path

BASE = Path(r"D:\Master Exers\Big Data\Recomendation_System")


def apply(path, old, new, marker=None):
    text = path.read_text(encoding="utf-8")
    if marker and marker in text:
        print("SKIP", path.relative_to(BASE), marker[:60])
        return
    count = text.count(old)
    if count == 0 and new in text:
        print("SKIP", path.relative_to(BASE), "already applied")
        return
    if count != 1:
        raise SystemExit("Expected one occurrence: %s :: %r (found %d)" % (path, old[:80], count))
    path.write_text(text.replace(old, new), encoding="utf-8", newline="")
    print("OK", path.relative_to(BASE), old[:60].replace("\n", " "))


M = BASE / "docs/Project/Main/Metrics.md"
apply(M,
      "Run `20261118_151202_12_paired_stats_9b864f59` — 20 cặp",
      "Run nền `20261118_151202_12_paired_stats_9b864f59` — 12 cặp nền; run tổng 20 cặp sau sửa SASRec `20261126_134612_12_paired_stats_54c01e2b`")
apply(M,
      "| SASRec + CE | 0,0381 | 0,0449 | 0,0043 | 0,0163 | 0,0188 | 0,0067 |",
      "| SASRec + CE (trước sửa) | 0,0381 | 0,0449 | 0,0043 | 0,0163 | 0,0188 | 0,0067 |")
apply(M,
      "`tuning_budget = 0`, 1 seed — SASRec **thua** 4 baseline về NDCG/MRR; không gọi là model thắng.",
      "`tuning_budget = 0`, 1 seed — bảng trên là số trước sửa lỗi target; số sau sửa ở §4.10b. Không dùng bảng này để kết luận SOTA.")
apply(M,
      "### 4.11 Kiểm định cặp mở rộng — 20 cặp, 5 model (run `20261118_151202_12_paired_stats_9b864f59`)",
      "### 4.10b SASRec sau sửa lỗi target (2026-11-26)\n\n"
      "Run mới `20261126_122314_13_sasrec_ce_9ff61016`; compare `20261126_134605_09_compare_and_reversal_6b0b99be`; paired `20261126_134612_12_paired_stats_54c01e2b`. Cùng seed 42, `tuning_budget = 0`, 1 block, 1 head, `hidden = 50`, `maxlen = 50`, eval subset user (`val_fraction_users = 0.1`), `seen_exclusion PASS` 3/3.\n\n"
      "| Split | NDCG@10 | MRR@10 | Novelty@10 | Diversity@10 | fit (s) | total (s) | best_epoch / epochs_run |\n"
      "|---|---:|---:|---:|---:|---:|---:|---|\n"
      "| `random80_20` | 0,1570 | 0,2979 | 10,8884 | 0,7190 | 1970,1 | 2056,0 | 12 / 15 |\n"
      "| `temporal_global` | 0,1596 | 0,3041 | 12,0500 | 0,7564 | 1013,6 | 1042,0 | 10 / 13 |\n"
      "| `leave_one_out` | 0,0904 | 0,0672 | 10,9307 | 0,7221 | 1756,6 | 1795,5 | 10 / 13 |\n\n"
      "Training histories không collapse: epoch 1 loss `7,30988 / 7,21111 / 7,25558`, val NDCG `0,03717 / 0,04318 / 0,04536`; val tăng tới best_epoch (`0,05783 / 0,06834 / 0,06625`) rồi sớm dừng. So sánh: SASRec dẫn temporal + LOO, thua ItemKNN/ALS trên `random80_20` (SLI 98,92%). Đây không phải bằng chứng SOTA yếu hơn bản chất: tuning 0, 1 seed, kiến trúc nhỏ, eval subset user, hardware khác 4 baseline.\n\n"
      "### 4.11 Kiểm định cặp mở rộng — 20 cặp, 5 model (run `20261126_134612_12_paired_stats_54c01e2b`)",
      marker="### 4.10b SASRec sau sửa lỗi target")
apply(M,
      "20 cặp nền giữ nguyên số ở §4.9. 8 cặp SASRec: p < 0,05 ở cả 8; SASRec thua MostPopular/ALS/ItemKNN (|r| = 0,450–0,942), thắng Random (r = 0,955 / 0,972) — nhưng so trên giao user, không phải toàn population, và `tuning_budget = 0`. Không kết luận SOTA yếu hơn bản chất; đây là chứng minh khả thi + minh bạch điều kiện chạy.",
      "20 cặp nền giữ nguyên số ở §4.9. 8 cặp SASRec sau sửa: mọi p < 0,05. Random: thắng MostPopular (`+0,0717`, r = 0,348), thắng Random (`+0,1567`, r = 0,996), thua ALS (`−0,1013`, r = −0,374) và ItemKNN (`−0,1112`, r = −0,356). LOO: thắng cả 4 (`+0,0721 / +0,0435 / +0,0903 / +0,0443`, r = 0,703 / 0,400 / 0,998 / 0,391). So trên giao user, không phải toàn population; `tuning_budget = 0`, 1 seed. Không kết luận SOTA yếu hơn bản chất.")
for old, new in [
    ("| `random80_20` | 20,9153 | 8,4909 | 9,2263 | 9,9637 | 11,7014 |", "| `random80_20` | 20,9153 | 8,4909 | 9,2263 | 9,9637 | 10,8884 |"),
    ("| `temporal_global` | 20,1790 | 8,4194 | 9,4513 | 10,8393 | 12,3186 |", "| `temporal_global` | 20,1790 | 8,4194 | 9,4513 | 10,8393 | 12,0500 |"),
    ("| `leave_one_out` | 21,0842 | 8,4907 | 9,2901 | 10,1006 | 11,5506 |", "| `leave_one_out` | 21,0842 | 8,4907 | 9,2901 | 10,1006 | 10,9307 |"),
    ("| `random80_20` | 0,8410 | 0,7648 | 0,7878 | 0,7440 | 0,8234 |", "| `random80_20` | 0,8410 | 0,7648 | 0,7878 | 0,7440 | 0,7190 |"),
    ("| `temporal_global` | 0,8296 | 0,7883 | 0,7921 | 0,7351 | 0,8149 |", "| `temporal_global` | 0,8296 | 0,7883 | 0,7921 | 0,7351 | 0,7564 |"),
    ("| `leave_one_out` | 0,8400 | 0,7648 | 0,7891 | 0,7472 | 0,8240 |", "| `leave_one_out` | 0,8400 | 0,7648 | 0,7891 | 0,7472 | 0,7221 |"),
    ("| `random80_20` | SASRec+CE | 491,9 | 558,2 |", "| `random80_20` | SASRec+CE | 1970,1 | 2056,0 |"),
    ("| `temporal_global` | SASRec+CE | 304,6 | 332,1 |", "| `temporal_global` | SASRec+CE | 1013,6 | 1042,0 |"),
    ("| `leave_one_out` | SASRec+CE | 524,4 | 564,1 |", "| `leave_one_out` | SASRec+CE | 1756,6 | 1795,5 |"),
    ("| 09 ghép đối chiếu | `20261120_012944_09_compare_and_reversal_21d0811a` |", "| 09 ghép đối chiếu (mới) | `20261126_134605_09_compare_and_reversal_6b0b99be` |"),
    ("| 13 SASRec+CE | `20261120_005943_13_sasrec_ce_f31d7945` |", "| 12 paired (mới) | `20261126_134612_12_paired_stats_54c01e2b` |\n| 13 SASRec+CE (mới) | `20261126_122314_13_sasrec_ce_9ff61016` |"),
    ("Run 2026-11-18 giữ nguyên truy vết, không trích số vào §4.12 (thiếu `novelty10`/`diversity10`).", "Run 2026-11-18 / 2026-11-20 giữ nguyên truy vết; số SASRec trước 2026-11-26 không trích vào báo cáo cuối."),
]:
    apply(M, old, new)

E = BASE / "docs/Project/Main/MetErrors/python.md"
apply(E,
      "- **Vấn đề:** SASRec+CE (đối chuẩn SOTA) cho NDCG@10 thấp hơn cả MostPopular ở cả 3 split: `0,0163 / 0,0188 / 0,0067` so với ItemKNN `0,2679 / 0,1409 / 0,0461`. Nghi vấn ban đầu là \"SOTA yếu hơn bản chất\" hoặc \"`tuning_budget = 0`\".",
      "- **Vấn đề (trước sửa):** SASRec+CE cho NDCG@10 `0,0163 / 0,0188 / 0,0067`, thấp hơn MostPopular `0,0852 / 0,0455 / 0,0183` và ItemKNN `0,2679 / 0,1409 / 0,0461`. Nghi vấn ban đầu \"SOTA yếu hơn bản chất\" là sai. Sau sửa, NDCG@10 `0,1570 / 0,1596 / 0,0904` (dẫn temporal + LOO, thua ItemKNN/ALS ở random).")
apply(E,
      "- **Truy vết:** run lỗi cũ giữ nguyên, **không ghi đè**: `runs/20261118_144646_13_sasrec_ce_8225755a` (số cũ trong `Metrics.md` §4.10) và `runs/20261120_005943_13_sasrec_ce_f31d7945` (đường E). Run sửa lỗi ghi ra run id mới.",
      "- **Truy vết:** run lỗi cũ giữ nguyên, **không ghi đè**: `runs/20261118_144646_13_sasrec_ce_8225755a` và `runs/20261120_005943_13_sasrec_ce_f31d7945`. Run sửa: `runs/20261126_122314_13_sasrec_ce_9ff61016`; compare `20261126_134605_09_compare_and_reversal_6b0b99be`; paired `20261126_134612_12_paired_stats_54c01e2b`.")

S = BASE / "docs/Project/Main/System_Context.md"
apply(S, "| L7 | `09_compare_and_reversal` | `20261118_151159_09_compare_and_reversal_1e0f72fa` |", "| L7 | `09_compare_and_reversal` | `20261126_134605_09_compare_and_reversal_6b0b99be` |")
apply(S, "| L12 | `12_paired_stats` | `20261118_151202_12_paired_stats_9b864f59` |", "| L12 | `12_paired_stats` | `20261126_134612_12_paired_stats_54c01e2b` |")
apply(S, "### 12.2b RQ1 — kiểm định cặp (notebook 12, run cuối `20261118_151202_12_paired_stats_9b864f59`, 20 cặp / 5 model)", "### 12.2b RQ1 — kiểm định cặp (notebook 12, run cuối `20261126_134612_12_paired_stats_54c01e2b`, 20 cặp / 5 model)")
apply(S,
      "| SASRec `20261126_122314_13_sasrec_ce_9ff61016` (**sau sửa lỗi lệch mục tiêu 1 bước ở `SeqData.batch`**; run cũ `20261118_144646_...8225755a` / `20261120_005943_...f31d7945` giữ làm truy vết, xem `MetErrors/python.md` §5).",
      "| SASRec `20261126_122314_13_sasrec_ce_9ff61016` (**sau sửa lỗi lệch mục tiêu 1 bước ở `SeqData.batch`**; NDCG `0,1570 / 0,1596 / 0,0904`; run cũ `20261118_144646_...8225755a` / `20261120_005943_...f31d7945` giữ làm truy vết, xem `MetErrors/python.md` §5).")
apply(S,
      "Nguồn run per-user cuối: MostPopular `20261118_144642_...eaa120f4`, ALS `20261118_144944_...aaf45746`, Random `20261118_144717_...d8644ac1`, ItemKNN `20261118_150305_...0b7511ee`, SASRec `20261126_122314_...9ff61016` (sau sửa lỗi target shift). Artifact: `paired_stats.json` (20 cặp).",
      "Nguồn run per-user cuối: MostPopular `20261120_004801_...cde8a34b`, ALS `20261120_012429_...73a9947b`, Random `20261120_004945_...dc453187`, ItemKNN `20261120_005139_...979f28e2`, SASRec `20261126_122314_...9ff61016` (sau sửa lỗi target shift). Artifact: `paired_stats.json` (20 cặp, 8 cặp SASRec mới).")

P = BASE / "docs/Project/Plans/Research/01_De_tai_va_Ke_hoach.md"
apply(P, "### 7.3b Số chính thức — đường C/D/E (2026-11-20, `runs/20261120_012944_09_compare_and_reversal_21d0811a`)", "### 7.3b Số chính thức — đường F sau sửa SASRec (2026-11-26, `runs/20261126_134605_09_compare_and_reversal_6b0b99be`)")
apply(P, "| NDCG@10 — SASRec+CE | 0,0163 | 0,0187 | 0,0067 |", "| NDCG@10 — SASRec+CE | 0,1570 | 0,1596 | 0,0904 |")
apply(P,
      "> Đọc bảng này: **thứ hạng giữa 5 model không đảo khi so với sàn**, nhưng ngôi đầu đổi chỗ ItemKNN ↔ ALS ở 2/3 split (`best_model_reversals_found = 2`) — khác biệt nhỏ hơn sai số thực hành.",
      "> Đọc bảng này: SASRec dẫn temporal + LOO, thua ItemKNN/ALS ở random (SLI 98,92%). Ngôi đầu ItemKNN ↔ ALS ở cặp kinh điển đổi chỗ 2/3 split; SASRec không có bằng chứng thắng tuyệt đối (1 seed, tuning 0, eval subset).")

SP = BASE / "docs/Project/Main/Presentation/Plans/00_Slide_Plan.md"
apply(SP, "| SASRec+CE (GPU) | 0,0163 | 0,0188 | 0,0067 |", "| SASRec+CE (GPU, sau sửa) | 0,1570 | 0,1596 | 0,0904 |")
apply(SP, "| 2 | Thêm `--run` CLI, mặc định `20261120_012944_09_compare_and_reversal_21d0811a` |", "| 2 | Thêm `--run` CLI, mặc định `20261126_134605_09_compare_and_reversal_6b0b99be` |")
apply(BASE / "docs/Project/Main/Presentation/Plans/Plan.md", "| SASRec+CE (GPU) | 0,0163 | 0,0188 | 0,0067 |", "| SASRec+CE (GPU, sau sửa) | 0,1570 | 0,1596 | 0,0904 |")

SC = BASE / "docs/Project/Main/Presentation/Scripts/Script_ThuyetTrinh_15Slides.md"
apply(SC, "SASRec 0,0163 / 0,0187 / 0,0067", "SASRec 0,1570 / 0,1596 / 0,0904 (sau sửa target)")
apply(SC,
      "SASRec thấp là điều kiện GPU local + 1 seed + tuning_budget=0, không phải bằng chứng SOTA yếu.",
      "SASRec dẫn temporal + LOO, thua ItemKNN/ALS ở random (SLI 98,92%); 1 seed, tuning_budget=0, eval subset — không phải bằng chứng SOTA yếu.")
print("DONE")
