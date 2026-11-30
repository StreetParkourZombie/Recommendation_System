from pathlib import Path

ROOT = Path(r"D:\Master Exers\Big Data\Recomendation_System")

NEW_SASREC = "20261126_122314_13_sasrec_ce_9ff61016"
NEW_COMPARE = "20261126_134605_09_compare_and_reversal_6b0b99be"
NEW_PAIRED = "20261126_134612_12_paired_stats_54c01e2b"
OLD_SASREC = "20261118_144646_13_sasrec_ce_8225755a"
OLD_COMPARE = "20261118_151159_09_compare_and_reversal_1e0f72fa"


def replace(repo_path: str, replacements: list[tuple[str, str, str]]) -> None:
    path = ROOT / repo_path
    text = path.read_text(encoding="utf-8")
    original = text
    for label, old, new in replacements:
        count = text.count(old)
        if count != 1:
            raise AssertionError(f"{repo_path} :: {label} expected 1, found {count}")
        text = text.replace(old, new, 1)
    if text == original:
        print(f"NOCHANGE {repo_path}")
        return
    path.write_text(text, encoding="utf-8", newline="")
    print(f"OK {repo_path}")


replace(
    "docs/Project/Plans/Research/00_README.md",
    [
        (
            "status 2026-11-26",
            "**Trạng thái (2026-11-20):** Dataset chốt",
            "**Trạng thái (2026-11-26):** Dataset chốt",
        ),
        (
            "canonical run ids + slide source",
            "**Bổ sung 2026-11-20:** 06/08/10/11/13 rerun lấy `novelty10`/`diversity10`, 09 rerun lấy `friedman`; 15/15 fixture metrics PASS; Serendipity KHÔNG đo. Xem `../../Main/Metrics.md` §4.12. **Slide hiện hành:** `../../Main/Presentation/Slides/PPNCKH_DeCuong_20slides.pptx` — 20 trang chính + 4 phụ lục, số trên slide lấy từ `audit_report.json` (đường E).",
            "**Bổ sung 2026-11-26:** SASRec+CE chạy lại sau sửa lỗi lệch mục tiêu 1 bước (`SeqData.batch`), run `" + NEW_SASREC + "`; compare `" + NEW_COMPARE + "`; paired `" + NEW_PAIRED + "`. Bổ sung 2026-11-20: 06/08/10/11/13 rerun lấy `novelty10`/`diversity10`, 09 rerun lấy `friedman`; 15/15 fixture metrics PASS; Serendipity KHÔNG đo. Xem `../../Main/Metrics.md` §4.10b + §4.11 + §4.12. **Slide hiện hành:** `../../Main/Presentation/Slides/PPNCKH_DeCuong_20slides.pptx` — 20 trang chính + 4 phụ lục, số chất lượng trên slide lấy từ canonical `comparison.json` (đường E-fix), không phải `audit_report.json`.",
        ),
    ],
)

replace(
    "docs/Project/Plans/Research/01_De_tai_va_Ke_hoach.md",
    [
        (
            "How Much SASRec run",
            "notebook 13 đã chạy 3 split, run `" + OLD_SASREC + "`",
            "notebook 13 đã chạy 3 split, run `" + NEW_SASREC + "` (sau sửa target; run cũ `" + OLD_SASREC + "` giữ truy vết)",
        ),
        (
            "risk row SASRec run",
            "; SASRec+CE đã chạy 3 split trên GPU local RTX 4050, run `" + OLD_SASREC + "` |",
            "; SASRec+CE đã chạy 3 split trên GPU local RTX 4050, run `" + NEW_SASREC + "` (run cũ `" + OLD_SASREC + "` giữ truy vết) |",
        ),
    ],
)

replace(
    "docs/Project/Plans/Research/06_Du_phong_va_phuong_an_B.md",
    [
        (
            "Metrics section",
            "| SASRec+CE đã chạy 3 split (xem `Metrics.md` §4.10) |",
            "| SASRec+CE đã chạy 3 split (xem `Metrics.md` §4.10b + §4.11) |",
        ),
    ],
)

replace(
    "docs/Project/Plans/Research/08_Tao_tac_SLI_va_giao_thuc_audit.md",
    [
        (
            "compare source",
            "(`als_summary.json`), đối chuẩn bởi `runs/" + OLD_COMPARE + "/outputs/comparison.json`.",
            "(`als_summary.json`), đối chuẩn bởi `runs/" + NEW_COMPARE + "/outputs/comparison.json` (canonical sau sửa SASRec; bản `" + OLD_COMPARE + "` giữ truy vết).",
        ),
    ],
)

replace(
    "docs/Project/Plans/Research/Implementation/00_README.md",
    [
        (
            "status SASRec run",
            "; SASRec+CE đã đo 3 split, run `" + OLD_SASREC + "`.",
            "; SASRec+CE đã đo 3 split, run `" + NEW_SASREC + "` (sau sửa target; run cũ `" + OLD_SASREC + "` giữ truy vết).",
        ),
    ],
)

replace(
    "docs/Project/Plans/Research/Implementation/06_Huong_Dan_Chay_SASRec_va_MRR.md",
    [
        (
            "full run note",
            "nhưng **Full 3 split đã chạy xong** (`" + OLD_SASREC + "`, 3/3 split COMPLETED). Số smoke không được đưa vào slide.",
            "nhưng **Full 3 split đã chạy xong** (`" + NEW_SASREC + "`, 3/3 split COMPLETED sau sửa lỗi lệch mục tiêu 1 bước ở `src/audit/sasrec.py::SeqData.batch`; run cũ `" + OLD_SASREC + "` giữ truy vết). Số smoke không được đưa vào slide.",
        ),
        (
            "MRR table row",
            "| 13 | SASRec | đã đo 3 split, run `" + OLD_SASREC + "` | xem A.4 |",
            "| 13 | SASRec | đã đo 3 split, run `" + NEW_SASREC + "` | xem A.4 |",
        ),
    ],
)
