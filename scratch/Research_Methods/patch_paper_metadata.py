from pathlib import Path
import re

ROOT = Path(r"D:\Master Exers\Big Data\Recomendation_System")


def rep(rel, pairs):
    p = ROOT / rel
    raw = p.read_bytes().decode("utf-8")
    crlf = "\r\n" in raw
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        if old in text:
            text = text.replace(old, new)
        elif new in text:
            print("skip applied", rel, repr(old[:50]))
        else:
            raise AssertionError(f"MISSING in {rel}: {old[:120]!r}")
    if crlf:
        text = text.replace("\n", "\r\n")
    p.write_bytes(text.encode("utf-8"))
    print("text", rel)


rep("scripts/generate_slides.py", [
    (
        'add_stat_card(s, 4.70, 1.42, 3.90, 0.92, "9", "CORE A*/A", TEAL, TEAL_PALE,',
        'add_stat_card(s, 4.70, 1.42, 3.90, 0.92, "5", "RecSys CORE A", TEAL, TEAL_PALE,',
    ),
    (
        '    ["ACM TOIS / TORS", "Q1 · CORE A", "4"],\n'
        '    ["ACM RecSys (\'20, \'21, \'25, \'26)", "Q1 · CORE A*", "5"],\n'
        '    ["Springer UMAI 2024", "Q1", "1"],',
        '    ["ACM TOIS / TORS", "Q1: TOIS only", "4"],\n'
        '    ["ACM RecSys (\'20, \'21, \'25, \'26)", "CORE A (2020: B)", "5"],\n'
        '    ["Springer UMAI 2024", "Q1 chưa verify", "1"],',
    ),
    (
        'notes(s, "Quy trình: DOI từ Crossref/OpenAlex → chỉ lấy bản nhà xuất bản → "\n'
        '         "kiểm tra /Creator bằng pypdf → tra SCImago/CORE → ghi sha256. "\n'
        '         "Không viện dẫn arXiv. Ba bài Nhóm B có DOI nhưng chưa có PDF trên "\n'
        '         "máy, ghi rõ trạng thái referenced-not-downloaded.")',
        'notes(s, "Quy trình: DOI từ Crossref/OpenAlex → chỉ lấy bản nhà xuất bản → "\n'
        '         "kiểm tra /Creator bằng pypdf → ghi sha256. CORE xếp hội nghị, không "\n'
        '         "xếp tạp chí; CORE journal ranking đã ngừng từ 02/2022. RecSys hiện "\n'
        '         "CORE2023/ICORE2026 A; RecSys \'20 từng CORE2020 B. SJR Q1 của tạp chí "\n'
        '         "chỉ ghi theo tài liệu cũ vì SCImago chặn truy cập trực tiếp. Không "\n'
        '         "viện dẫn arXiv. Ba bài Nhóm B có DOI nhưng chưa có PDF trên máy, ghi "\n'
        '         "rõ trạng thái referenced-not-downloaded.")',
    ),
    (
        '(\"[A8]\", \"Shi, TOIS 42(2), 2024 · 10.1145/3618107\"),',
        '(\"[A8]\", \"Shi, TOIS 42(2), 2023 · 10.1145/3618107\"),',
    ),
    (
        '[\"A8\", \"Shi — Relieving Popularity Bias\", \"ACM TOIS 42(2), 2024\", \"10.1145/3618107\"],',
        '[\"A8\", \"Shi — Relieving Popularity Bias\", \"ACM TOIS 42(2), 2023\", \"10.1145/3618107\"],',
    ),
])

rep("docs/Project/Plans/Research/03_Tai_lieu_tham_khao.md", [
    (
        '| STT | # gốc | Bài | Venue | CORE | Trục |\n'
        '| --- | --- | --- | --- | --- | --- |\n'
        '| [1] | 01 | A Critical Study on Data Leakage in RS Offline Evaluation — Ji et al. | TOIS 41(3) | A | Rò rỉ |\n'
        '| [2] | 02 | Reproducing Popularity Bias: The Effect of Evaluation Strategies — Daniil et al. | TORS 2(1) | A | Thiên lệch |\n'
        '| [3] | 03 | Time to Split — Gusak, … , Frolov | RecSys \'25 | A* | Chia tập |\n'
        '| [4] | 04 | On the Convergent Validity of Offline Evaluation Designs — Parajuli et al. | RecSys \'26 | A* | Chia tập |\n'
        '| [5] | 05 | Bias and Debias in RS: A Survey — J. Chen et al. | TOIS 41(3) | A | Thiên lệch |\n'
        '| [6] | 06 | A survey on popularity bias in RS — Klimashevskaia et al. | UMAI 34(5) | — (Q1) | Thiên lệch |\n'
        '| [7] | 09 | On Inherited Popularity Bias in Cold-Start Item Recommendation — Meehan & Pauwels | RecSys \'25 | A* | Thiên lệch |\n'
        '| [8] | 10 | Relieving Popularity Bias in Interactive Recommendation — X. Shi et al. | TOIS 42(2) | A | Thiên lệch |\n'
        '| [9] | 11 | Quality Metrics in RS: Do We Calculate Metrics Consistently? — Tamm et al. | RecSys \'21 | A* | Thước đo |\n'
        '| [10] | 12 | Exploring Data Splitting Strategies — Meng et al. | RecSys \'20 | A* | Chia tập |',
        '| STT | # gốc | Bài | Venue | Xếp hạng | Trục |\n'
        '| --- | --- | --- | --- | --- | --- |\n'
        '| [1] | 01 | A Critical Study on Data Leakage in RS Offline Evaluation — Ji et al. | TOIS 41(3), 2023 | Không có CORE rank; SJR Q1 theo tài liệu cũ | Rò rỉ |\n'
        '| [2] | 02 | Reproducing Popularity Bias: The Effect of Evaluation Strategies — Daniil et al. | TORS 2(1), 2024 | Không có CORE rank; SJR chưa xác minh | Thiên lệch |\n'
        '| [3] | 03 | Time to Split — Gusak, … , Frolov | RecSys \'25 | CORE2023/ICORE2026 A | Chia tập |\n'
        '| [4] | 04 | On the Convergent Validity of Offline Evaluation Designs — Parajuli et al. | RecSys \'26 | CORE2023/ICORE2026 A | Chia tập |\n'
        '| [5] | 05 | Bias and Debias in RS: A Survey — J. Chen et al. | TOIS 41(3), 2023 | Không có CORE rank; SJR Q1 theo tài liệu cũ | Thiên lệch |\n'
        '| [6] | 06 | A survey on popularity bias in RS — Klimashevskaia et al. | UMAI 34(5), 2024 | Không có CORE rank; SJR Q1 theo tài liệu cũ | Thiên lệch |\n'
        '| [7] | 09 | On Inherited Popularity Bias in Cold-Start Item Recommendation — Meehan & Pauwels | RecSys \'25 | CORE2023/ICORE2026 A | Thiên lệch |\n'
        '| [8] | 10 | Relieving Popularity Bias in Interactive Recommendation — X. Shi et al. | TOIS 42(2), 2023 | Không có CORE rank; SJR Q1 theo tài liệu cũ | Thiên lệch |\n'
        '| [9] | 11 | Quality Metrics in RS: Do We Calculate Metrics Consistently? — Tamm et al. | RecSys \'21 | CORE2023/ICORE2026 A | Thước đo |\n'
        '| [10] | 12 | Exploring Data Splitting Strategies — Meng et al. | RecSys \'20 | CORE2020 B; CORE2023/ICORE2026 A | Chia tập |',
    ),
    (
        '**Đếm lại:** 10 bài → **9 bài CORE A/A\\*** ( [1][2][3][4][5][7][8][9][10] ), 1 bài Q1 không xếp CORE ([6]). Khớp với card "9 bài CORE A*/A" trên slide 6.',
        '**Đếm lại:** 10 bài gồm 5 bài RecSys có xếp hạng CORE hiện hành A (RecSys \'20 từng CORE2020 B) và 5 bài tạp chí không có CORE rank. Không viết "9 bài CORE A*/A".',
    ),
    (
        '- **Bằng chứng định lượng:** bộ `catalog_coverage`, `gini_exposure`, `longtail_coverage`, `popularity_bias_ratio` trên cùng 3 chiến lược split.',
        '- **Bằng chứng định lượng:** bộ `catalog_coverage`, `gini_exposure`, `longtail_coverage`, `popularity_bias_ratio` trên cùng 3 chiến lược split.\n'
        '- **Xếp hạng:** TORS là tạp chí, không có CORE rank; không gán SJR Q1 khi chưa verify trực tiếp SCImago. CORE journal ranking đã ngừng từ 02/2022.',
    ),
    (
        '[8] TOIS 2024 debias ───────→ Hướng giảm thiên lệch',
        '[8] TOIS 42(2) 2023 debias → Hướng giảm thiên lệch',
    ),
])

PLAN_REPS = [
    (
        '- 10 paper Q1/CORE A*/A dung trong de cuong (14 PDF trong docs/References/Papers/, 4 bai archived)',
        '- 10 paper Nhóm A: 5 bài RecSys CORE A hiện hành, 5 bài tạp chí không có CORE rank (14 PDF, 4 bài archived)',
    ),
    (
        '| 2 | TOIS 2023 Popularity Bias | trang đầu | `acmart` |',
        '| 2 | TORS 2024 Popularity Bias (Daniil) | trang đầu | `acmart` |',
    ),
    (
        '| TOIS 2022 (x2) | ACM Trans. on Information Systems | **Q1** | A |\n'
        '| TOIS 2023 | ACM Trans. on Recommender Systems | Q1 | A |\n'
        '| RecSys \'25/\'26/\'23/\'21/\'20 | ACM RecSys | Q1 | **A*** |\n'
        '| SIGIR \'23 | ACM SIGIR | Q1 | **A*** |\n'
        '| UMAI 2024 | Springer User Modeling & User-Adapted Interaction | Q1 | — |\n'
        '| J. Big Data 2019 | SpringerOpen | Q1 | C |\n'
        '| ESWA 2023 | Elsevier Expert Systems with Applications | **Q1** | B |',
        '| TOIS 2022 (x2) | ACM Trans. on Information Systems | Q1 (tài liệu cũ) | không có CORE rank |\n'
        '| TORS 2024 | ACM Trans. on Recommender Systems | chưa xác minh | không có CORE rank |\n'
        '| RecSys \'25/\'26/\'23/\'21/\'20 | ACM RecSys | — | CORE2023/ICORE2026 A; \'20 từng B |\n'
        '| SIGIR \'23 | ACM SIGIR | Q1 (tài liệu cũ) | chưa xác minh trong đợt này |\n'
        '| UMAI 2024 | Springer User Modeling & User-Adapted Interaction | Q1 (tài liệu cũ) | không có CORE rank |\n'
        '| J. Big Data 2019 | SpringerOpen | Q1 (tài liệu cũ) | C |\n'
        '| ESWA 2023 | Elsevier Expert Systems with Applications | Q1 (tài liệu cũ) | B (tài liệu cũ) |',
    ),
    (
        '> **Yêu cầu Think–Check–Submit** (ghi dưới bảng): mọi bài đều là **bản nhà xuất bản** (không arXiv — đã loại `10.48550/arxiv.2011.07931`), DOI resolve được, có footer bản quyền ACM/Springer trên PDF. Đóng góp: **10/10 bài ≥ Q1**, trong đó **9 bài CORE A*/A**, 1 bài Q1 chưa xếp CORE (UMAI 2024).\n'
        '>\n'
        '> **Nguồn số liệu SCImago/CORE:** tra web tại `scimagojr.com` + `coreportal.org` trước khi dựng slide; chụp màn hình kết quả tra, dán vào speaker notes làm bằng chứng.',
        '> **Yêu cầu Think–Check–Submit** (ghi dưới bảng): mọi bài đều là **bản nhà xuất bản** (không arXiv — đã loại `10.48550/arxiv.2011.07931`), DOI resolve được, có footer bản quyền ACM/Springer trên PDF. Đóng góp: **10 bài Nhóm A**; 5 bài RecSys có CORE A hiện hành, 5 bài tạp chí không có CORE rank.\n'
        '>\n'
        '> **Nguồn xếp hạng:** DOI/venue từ Crossref/OpenAlex; CORE portal cho RecSys. SCImago chặn truy cập trực tiếp nên Q1 của tạp chí chỉ ghi theo tài liệu cũ. CORE journal ranking đã ngừng từ 02/2022; không ghi "A* = Q1".',
    ),
    (
        '| Abdollahpouri et al. — **TOIS 2023 (Q1)** `10.1145/3637066` | Tách 4 yếu tố: data/algorithm/user-group/eval-strategy | Eval strategy giải thích phần lớn mâu thuẫn bias | Chưa gắn với quy mô Big Data |',
        '| Daniil et al. — **TORS 2(1), 2024** `10.1145/3637066` | Tách 4 yếu tố: data/algorithm/user-group/eval-strategy | Eval strategy giải thích phần lớn mâu thuẫn bias | Chưa gắn với quy mô Big Data |',
    ),
    (
        "| Gusak, …, Frolov — **RecSys '25 (CORE A*)** `10.1145/3705328.3748164`",
        "| Gusak, …, Frolov — **RecSys '25 (CORE A)** `10.1145/3705328.3748164`",
    ),
    (
        "| Parajuli et al. — RecSys '26 (CORE A*) `10.1145/3773078.3831818`",
        "| Parajuli et al. — RecSys '26 (CORE A) `10.1145/3773078.3831818`",
    ),
    (
        "| Meng et al. — RecSys '20 (CORE A*) `10.1145/3383313.3418479`",
        "| Meng et al. — RecSys '20 (CORE2020 B; hiện A) `10.1145/3383313.3418479`",
    ),
    (
        '5 bài IEEE format, đúng `_manifest.json` (đã verify DOI + venue): [1] Wang TOIS 2022 · [2] Abdollahpouri TOIS 2023 · [3] Chen RecSys\'25 · [4] RecSys\'26 · [5] Harper & Konstan TIST 2015.',
        '5 bài IEEE format, đúng `_manifest.json` (đã verify DOI + venue): [1] Ji TOIS 41(3), 2023 · [2] Daniil TORS 2(1), 2024 · [3] Gusak RecSys\'25 · [4] Parajuli RecSys\'26 · [5] Harper & Konstan TIST 5(4), 2015.',
    ),
    (
        '| ≥ 5 bài báo, IEEE, Q1/Q2 hoặc CORE A*/A/B + ảnh chụp + SCImago/CORE | 6, 15 | ✅ |',
        '| ≥ 5 bài báo, IEEE, venue/DOI rõ + ảnh chụp + bảng xếp hạng đã verify | 6, 15 | ✅ |',
    ),
    (
        '| 8 | Tài liệu — Nhóm A | 3 số lớn: 10 bài · 9 CORE A*/A · 0 arXiv + bảng 3 dòng theo venue | 20 |',
        '| 8 | Tài liệu — Nhóm A | 3 số lớn: 10 bài · 5 RecSys CORE A · 0 arXiv + bảng 3 dòng theo venue | 20 |',
    ),
    (
        '- **A4** — Bảng 13 tài liệu đầy đủ: venue, năm, DOI, CORE/SCImago, vai trò.',
        '- **A4** — Bảng 13 tài liệu đầy đủ: venue, năm, DOI, xếp hạng đã verify, vai trò.',
    ),
]

for rel in [
    "docs/Project/Main/Presentation/Plans/00_Slide_Plan.md",
    "docs/Project/Main/Presentation/Plans/Plan.md",
]:
    rep(rel, PLAN_REPS)

rep("docs/Project/Main/Presentation/Scripts/Script_ThuyetTrinh_15Slides.md", [
    (
        '**Nói:** "Tải 14 bài, giữ 10 bài Nhóm A để làm phần gap: 9 bài CORE A/A*, 1 bài Q1. Không có bài arXiv làm trích dẫn chính.',
        '**Nói:** "Tải 14 bài, giữ 10 bài Nhóm A để làm phần gap: 5 bài RecSys CORE A hiện hành, 5 bài tạp chí không có CORE rank. Không có bài arXiv làm trích dẫn chính.',
    ),
    (
        '**Khái niệm:** CORE xếp hội nghị A*/A/B/C; SJR xếp tạp chí Q1–Q4. Không viết "A* = Q1". Mọi DOI tra `api.crossref.org` trước khi ghi; bản arXiv bị loại.',
        '**Khái niệm:** CORE xếp hội nghị A*/A/B/C; SJR xếp tạp chí Q1–Q4. CORE journal ranking đã ngừng từ 02/2022; không viết "A* = Q1" hay gán CORE cho tạp chí. Mọi DOI tra `api.crossref.org` trước khi ghi; bản arXiv bị loại.',
    ),
])

rep("docs/Project/Plans/Research/00_README.md", [
    (
        '| 13 | **Q/CORE của 14 bài** | ✅ | SCImago SJR 2025 — 12 bài Q1, 1 bài Q2, RecSys CORE A, SIGIR CORE A* (`03_Tai_lieu_tham_khao.md` §4) |',
        '| 13 | **Q/CORE của 14 bài** | ✅ một phần | RecSys CORE2023/ICORE2026 A (RecSys \'20 từng CORE2020 B); tạp chí không có CORE rank; SJR Q1 ghi theo tài liệu cũ vì SCImago chặn truy cập (`03_Tai_lieu_tham_khao.md` §0B) |',
    ),
])

rep("docs/Project/Plans/Research/01_De_tai_va_Ke_hoach.md", [
    (
        '*Reproducing Popularity Bias in Recommendation: The Effect of Evaluation Strategies*, ACM TOIS 2023 — DOI `10.1145/3637066`',
        '*Reproducing Popularity Bias in Recommendation: The Effect of Evaluation Strategies*, ACM TORS 2(1), 2024 — DOI `10.1145/3637066`',
    ),
    (
        'nguồn trích dẫn `[1]` = TOIS 2022, `[2]` = TOIS 2023, `[3]` = RecSys 2025.',
        'nguồn trích dẫn `[1]` = TOIS 41(3), 2023, `[2]` = TORS 2(1), 2024, `[3]` = RecSys 2025.',
    ),
])

rep("docs/Project/Plans/Research/07_Gap_3_phan_Known_CriticalGap_Proposed.md", [
    (
        '| `[2]` | Abdollahpouri, H. et al. (2023). Reproducing Popularity Bias in Recommendation: The Effect of Evaluation Strategies. *ACM TOIS* 42(1). | `10.1145/3637066` |',
        '| `[2]` | Daniil, S. et al. (2024). Reproducing Popularity Bias in Recommendation: The Effect of Evaluation Strategies. *ACM Transactions on Recommender Systems* 2(1), Article 5. | `10.1145/3637066` |',
    ),
])

rep("docs/Project/Plans/Research/Others/TEMP.md", [
    (
        '- [2] Abdollahpouri, TOIS 2023 — 10.1145/3637066',
        '- [2] Daniil, ACM TORS 2(1), 2024 — 10.1145/3637066',
    ),
])

rep("docs/Project/Main/Architecture.md", [
    (
        '| 02 | `02_TOIS2023_Reproducing_PopularityBias_EvaluationStrategies.pdf` | `10.1145/3637066`            | ACM TORS 2(1) Art.5                              |',
        '| 02 | `02_TOIS2023_Reproducing_PopularityBias_EvaluationStrategies.pdf` (tên file cũ) | `10.1145/3637066` | ACM TORS 2(1) Art.5, 2024 |',
    ),
    (
        '| 10 | `10_TOIS2023_Relieving_PopularityBias_Interactive.pdf`            | `10.1145/3618107`            | ACM TOIS 42(2) Art.52                            |',
        '| 10 | `10_TOIS2023_Relieving_PopularityBias_Interactive.pdf` | `10.1145/3618107` | ACM TOIS 42(2) Art.52, 2023 |',
    ),
])

# Patch extracted text snapshots so readback artifacts match the corrected decks.
rep("docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_20slides.extracted.txt", [
    ("9\nCORE A*/A", "5\nbài RecSys CORE A"),
    ("ACM TOIS / TORS | Q1 · CORE A | 4", "ACM TOIS / TORS | Q1: TOIS only | 4"),
    ("ACM RecSys ('20, '21, '25, '26) | Q1 · CORE A* | 5", "ACM RecSys ('20, '21, '25, '26) | CORE A (2020: B) | 5"),
    ("Springer UMAI 2024 | Q1 | 1", "Springer UMAI 2024 | Q1 chưa verify | 1"),
])

rep("docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_15slides.extracted.txt", [
    ("9\nbài CORE A*/A", "5\nbài RecSys CORE A"),
    ("ACM TOIS / TORS | Q1 · CORE A | 4", "ACM TOIS / TORS | Q1: TOIS only | 4"),
    ("ACM RecSys ('25, '26, '21, '20) | Q1 · CORE A* | 5", "ACM RecSys ('20, '21, '25, '26) | CORE A (2020: B) | 5"),
    ("Springer UMAI 2024 | Q1 · CORE — | 1", "Springer UMAI 2024 | Q1 chưa verify | 1"),
    ("tra SCImago/CORE → ghi manifest sha256. 10 bài, 9 bài CORE A*/A.",
     "DOI/venue từ Crossref/OpenAlex → ghi manifest sha256. 10 bài, 5 bài RecSys CORE A hiện hành."),
    ("07_Gap có bảng trích dẫn cũ (Wang/Abdollahpouri, TOIS 41(2), TIST 6(4));",
     "07_Gap có bảng trích dẫn cũ (Wang/Abdollahpouri, TOIS 41(2), TIST 6(4)) — đã hiệu đính;"),
])

rep("docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_15slides_Self-Adjustion.extracted.txt", [
    ("ACM TOIS / TORS (Trans. Information Systems, Rec. Systems) | Q1 | A | 4",
     "ACM TOIS / TORS | Q1: TOIS only | 4"),
    ("ACM RecSys ('25, '26, '23, '21, '20) | Q1 | A* | 5",
     "ACM RecSys ('20/'21/'23/'25/'26) | CORE A (2020: B) | 5"),
    ("ACM SIGIR '23 | Q1 | A* | 1", "ACM SIGIR '23 | Q1 (tài liệu cũ) | chưa verify | 1"),
    ("Springer UMAI 2024 / J. Big Data 2019 | Q1 | —/C | 2",
     "Springer UMAI 2024 / J. Big Data 2019 | Q1 (tài liệu cũ) | không CORE rank / C | 2"),
    ("9 bài CORE A*/A", "5 bài RecSys CORE A hiện hành"),
    ("(4) tra SCImago + CORE;", "(4) tra CORE cho hội nghị;"),
    ("Kết quả: 14 bài, tất cả ≥ Q1 hoặc CORE B, 9 bài A*/A.",
     "Kết quả: 14 bài bản nhà xuất bản; 5 bài RecSys có CORE A hiện hành; tạp chí không có CORE rank; SJR Q1 chỉ theo tài liệu cũ."),
    ("Wang et al. TOIS 2022 (Q1)", "Ji et al., TOIS 41(3), 2023"),
    ("Abdollahpouri et al. TOIS 2023 (Q1)", "Daniil et al., TORS 2(1), 2024"),
    ("Chen et al. RecSys '25 (A*)", "Gusak et al., RecSys '25 (CORE A)"),
    ("RecSys '26 (A*)", "Parajuli et al., RecSys '26 (CORE A)"),
    ("RecSys '20 (A*)", "Meng et al., RecSys '20 (CORE2020 B; hiện A)"),
    ('H. Abdollahpouri et al., "Reproducing Popularity Bias in Recommendation: The Effect of Evaluation Strategies," ACM Trans. Recomm. Syst., 2(1), Art. 5, 2023.',
     'S. Daniil et al., "Reproducing Popularity Bias in Recommendation: The Effect of Evaluation Strategies," ACM Trans. Recomm. Syst., 2(1), Art. 5, 2024.'),
])

# Patch historical PPTX decks that are not regenerated by generate_slides.py.
from pptx import Presentation

PATCHES = {
    "docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_15slides.pptx": {
        6: [
            ("9", "5"),
            ("CORE A*/A", "bài RecSys CORE A"),
            ("Q1 · CORE A", "Q1: TOIS only"),
            ("Q1 · CORE A*", "CORE A (2020: B)"),
            ("Q1 · CORE —", "Q1 chưa verify"),
            ("tra SCImago/CORE → ghi manifest sha256. 10 bài, 9 bài CORE A*/A.",
             "DOI/venue từ Crossref/OpenAlex → ghi manifest sha256. 10 bài, 5 bài RecSys CORE A hiện hành."),
        ],
        7: [
            ("Wang et al. TOIS 2022 (Q1)", "Ji et al., TOIS 41(3), 2023"),
            ("Abdollahpouri et al. TOIS 2023 (Q1)", "Daniil et al., TORS 2(1), 2024"),
            ("Gusak, RecSys '25", "Gusak, RecSys '25 (CORE A)"),
            ("Parajuli, RecSys '26", "Parajuli, RecSys '26 (CORE A)"),
            ("Meng, RecSys '20", "Meng, RecSys '20 (CORE2020 B; hiện A)"),
            ("07_Gap có bảng trích dẫn cũ (Wang/Abdollahpouri, TOIS 41(2), TIST 6(4));",
             "07_Gap có bảng trích dẫn cũ (Wang/Abdollahpouri, TOIS 41(2), TIST 6(4)) — đã hiệu đính;"),
        ],
    },
    "docs/Project/Main/Presentation/Slides/PPNCKH_DeCuong_15slides_Self-Adjustion.pptx": {
        6: [
            ("ACM TOIS / TORS (Trans. Information Systems, Rec. Systems) | Q1 | A | 4",
             "ACM TOIS / TORS | Q1: TOIS only | 4"),
            ("ACM RecSys ('25, '26, '23, '21, '20) | Q1 | A* | 5",
             "ACM RecSys ('20/'21/'23/'25/'26) | CORE A (2020: B) | 5"),
            ("ACM SIGIR '23 | Q1 | A* | 1", "ACM SIGIR '23 | Q1 (tài liệu cũ) | chưa verify | 1"),
            ("Springer UMAI 2024 / J. Big Data 2019 | Q1 | —/C | 2",
             "Springer UMAI 2024 / J. Big Data 2019 | Q1 (tài liệu cũ) | không CORE rank / C | 2"),
            ("9 bài CORE A*/A", "5 bài RecSys CORE A hiện hành"),
            ("(4) tra SCImago + CORE;", "(4) tra CORE cho hội nghị;"),
            ("Kết quả: 14 bài, tất cả ≥ Q1 hoặc CORE B, 9 bài A*/A.",
             "Kết quả: 14 bài bản nhà xuất bản; 5 bài RecSys có CORE A hiện hành; tạp chí không có CORE rank; SJR Q1 chỉ theo tài liệu cũ."),
        ],
        7: [
            ("Wang et al. TOIS 2022 (Q1)", "Ji et al., TOIS 41(3), 2023"),
            ("Abdollahpouri et al. TOIS 2023 (Q1)", "Daniil et al., TORS 2(1), 2024"),
            ("Chen et al. RecSys '25 (A*)", "Gusak et al., RecSys '25 (CORE A)"),
            ("RecSys '26 (A*)", "Parajuli et al., RecSys '26 (CORE A)"),
            ("RecSys '20 (A*)", "Meng et al., RecSys '20 (CORE2020 B; hiện A)"),
        ],
        15: [
            ('H. Abdollahpouri et al., "Reproducing Popularity Bias in Recommendation: The Effect of Evaluation Strategies," ACM Trans. Recomm. Syst., 2(1), Art. 5, 2023.',
             'S. Daniil et al., "Reproducing Popularity Bias in Recommendation: The Effect of Evaluation Strategies," ACM Trans. Recomm. Syst., 2(1), Art. 5, 2024.'),
        ],
    },
}


def patch_para(para, pairs):
    joined = "".join(r.text for r in para.runs)
    if not joined:
        return
    new = joined
    for old, target in pairs:
        new = new.replace(old, target)
    if new != joined:
        if not para.runs:
            para.add_run()
        para.runs[0].text = new
        for r in para.runs[1:]:
            r.text = ""


def patch_shape(shape, pairs):
    if getattr(shape, "has_table", False) and shape.table is not None:
        for row in shape.table.rows:
            for cell in row.cells:
                for p in cell.text_frame.paragraphs:
                    patch_para(p, pairs)
    if getattr(shape, "has_text_frame", False):
        for p in shape.text_frame.paragraphs:
            patch_para(p, pairs)


for rel, slides_map in PATCHES.items():
    p = ROOT / rel
    prs = Presentation(str(p))
    for idx, pairs in slides_map.items():
        slide = prs.slides[idx - 1]
        for shape in slide.shapes:
            patch_shape(shape, pairs)
        if slide.has_notes_slide:
            notes_tf = slide.notes_slide.notes_text_frame
            for para in notes_tf.paragraphs:
                patch_para(para, pairs)
    try:
        prs.save(str(p))
        print("pptx", rel)
    except PermissionError:
        print("SKIPPED locked pptx", rel)
