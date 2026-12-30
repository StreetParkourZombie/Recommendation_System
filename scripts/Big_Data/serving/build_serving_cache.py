#!/usr/bin/env python3
"""Tạo lại cache serving tối giản từ MovieLens ml-25m local (chạy 1 lần, ~2.5 phút).

Sinh:
  popular_top200.json  — top 200 movieId theo số lượt đánh giá trên 25.000.095 dòng
  movie_titles.json    — ánh xạ movieId -> title từ movies.csv
  user_pop_mask.json   — 162.541 user: {n, avg, mask} (bit i = đã đánh giá top[i])

Cache lưu tại $TMPDIR/recsys_serving_cache (ngoài repo để không đẩy dữ liệu user).
"""
from __future__ import annotations
import json, time
from pathlib import Path

RAW = Path("D:/recsys_data/raw/ml-25m")
OUT = Path(__file__).resolve().parent
CACHE = Path("C:/Users/PC/AppData/Local/hermes/cache/scratch/recsys_serving_cache")
CACHE.mkdir(parents=True, exist_ok=True)


def main():
    t0 = time.time(); counts = {}; total = 0
    with (RAW / "ratings.csv").open(encoding="utf-8", buffering=1 << 20) as f:
        next(f)
        for line in f:
            p = line.split(",", 2)
            m = int(p[1]); counts[m] = counts.get(m, 0) + 1; total += 1
    top = sorted(counts.items(), key=lambda x: (-x[1], x[0]))[:200]
    (OUT / "popular_top200.json").write_text(
        json.dumps({"total_ratings": total, "movies": len(counts), "top": top}), encoding="utf-8")
    pidx = {mid: i for i, (mid, _) in enumerate(top)}

    titles = {}
    with (RAW / "movies.csv").open(encoding="utf-8") as f:
        next(f)
        for line in f:
            mid, rest = line.split(",", 1)
            titles[mid] = rest.rsplit(",", 1)[0].strip()
    (OUT / "movie_titles.json").write_text(json.dumps(titles, ensure_ascii=False), encoding="utf-8")

    t1 = time.time(); users = {}
    with (RAW / "ratings.csv").open(encoding="utf-8", buffering=1 << 20) as f:
        next(f)
        for line in f:
            p = line.split(",", 3)
            u = int(p[0]); m = int(p[1]); r = float(p[2])
            e = users.get(u)
            if e is None: e = users[u] = [0, 0.0, 0]
            e[0] += 1; e[1] += r
            i = pidx.get(m)
            if i is not None: e[2] |= (1 << i)
    (CACHE / "user_pop_mask.json").write_text(json.dumps(
        {str(u): {"n": e[0], "avg": round(e[1] / e[0], 3), "mask": e[2]} for u, e in users.items()}),
        encoding="utf-8")
    print(f"CACHE_OK ratings={total} movies={len(counts)} users={len(users)} "
          f"t_pop={t1-t0:.1f}s t_mask={time.time()-t1:.1f}s", flush=True)


if __name__ == "__main__": main()
