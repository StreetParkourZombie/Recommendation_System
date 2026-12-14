# -*- coding: utf-8 -*-
"""GPU cost benchmark for the registered recommender baselines.

Measures one protocol on one GPU machine with explicit cost telemetry:
phase wall-clock, CPU time, RSS, disk I/O, GPU memory, and task/item counters.
Writes only to reports/. Never overwrites runs/*/outputs or canonical quality.

Usage:
  .\\.venv\\Scripts\\python.exe scripts\\20_gpu_cost_benchmark.py --smoke
  .\\.venv\\Scripts\\python.exe scripts\\20_gpu_cost_benchmark.py
"""
from __future__ import annotations

import argparse
import csv
import gc
import json
import os
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import psutil
import pyarrow.parquet as pq
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

SPLITS = Path(r"D:\recsys_data") / "splits"
PROTOCOL_ID = "project_protocol_v1"
SEED = 42
TOP_K = 10
RELEVANCE = 4.0
MIN_TRAIN = 5
MODEL_ORDER = ["MostPopular", "Random", "ALS_implicit", "ItemKNN_cosine", "SASRec_CE"]
SPLIT_ORDER = ["random80_20", "temporal_global", "leave_one_out"]

torch.sparse.check_sparse_tensor_invariants.enable()
if not torch.cuda.is_available():
    raise SystemExit("CUDA required for this benchmark")
DEVICE = torch.device("cuda", 0)
torch.cuda.init()
PROC = psutil.Process(os.getpid())


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def mb(value: int | float) -> float:
    return round(float(value) / (1024 * 1024), 2)


def gpu_snapshot() -> dict:
    snap = {
        "torch_version": torch.__version__,
        "cuda_build": torch.version.cuda,
        "cuda_available": bool(torch.cuda.is_available()),
        "device": str(DEVICE),
    }
    if torch.cuda.is_available():
        i = DEVICE.index or 0
        snap.update(
            {
                "gpu_name": torch.cuda.get_device_name(i),
                "gpu_total_mib": mb(torch.cuda.get_device_properties(i).total_memory),
                "gpu_capability": ".".join(map(str, torch.cuda.get_device_capability(i))),
                "peak_allocated_mib": mb(torch.cuda.max_memory_allocated(i)),
                "peak_reserved_mib": mb(torch.cuda.max_memory_reserved(i)),
            }
        )
    return snap


def reset_peak() -> None:
    if torch.cuda.is_available():
        torch.cuda.reset_peak_memory_stats(DEVICE)


def sync() -> None:
    if torch.cuda.is_available():
        torch.cuda.synchronize(DEVICE)


def disk_io() -> dict:
    c = psutil.disk_io_counters()
    return {
        "read_bytes": int(c.read_bytes),
        "write_bytes": int(c.write_bytes),
        "read_count": int(c.read_count),
        "write_count": int(c.write_count),
    }


def io_delta(before: dict, after: dict) -> dict:
    return {
        "disk_read_bytes": int(after["read_bytes"] - before["read_bytes"]),
        "disk_write_bytes": int(after["write_bytes"] - before["write_bytes"]),
        "disk_read_ops": int(after["read_count"] - before["read_count"]),
        "disk_write_ops": int(after["write_count"] - before["write_count"]),
    }


class Meter:
    """Context manager: wall, CPU, RSS, disk, GPU peak for one phase."""

    def __init__(self, task: str):
        self.task = task
        self.d = {}
        self.io0 = None
        self.t0 = None

    def __enter__(self):
        gc.collect()
        reset_peak()
        sync()
        self.io0 = disk_io()
        self.d["cpu0"] = sum(PROC.cpu_times())
        self.d["rss0_mb"] = mb(PROC.memory_info().rss)
        self.t0 = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        sync()
        cpu1 = sum(PROC.cpu_times())
        rss1 = mb(PROC.memory_info().rss)
        gpu = gpu_snapshot()
        cpu0 = self.d.pop("cpu0")
        rss0 = self.d.pop("rss0_mb")
        self.d.update(
            {
                "wall_seconds": round(time.perf_counter() - self.t0, 2),
                "cpu_seconds": round(cpu1 - cpu0, 2),
                "rss_start_mb": rss0,
                "rss_end_mb": rss1,
                "gpu_peak_allocated_mib": gpu.get("peak_allocated_mib", 0),
                "gpu_peak_reserved_mib": gpu.get("peak_reserved_mib", 0),
                "status": "FAILED" if exc_type else "OK",
            }
        )
        self.d.update(io_delta(self.io0, disk_io()))
        return False


def list_parquet(strategy: str, sub: str) -> list[Path]:
    files = sorted((SPLITS / strategy / sub).glob("*.parquet"))
    if not files:
        raise FileNotFoundError(f"No parquet files in {SPLITS / strategy / sub}")
    return files


def load_split_tensors(strategy: str, max_users: int | None) -> tuple[dict, int]:
    train_files = list_parquet(strategy, "train")
    test_files = list_parquet(strategy, "test")
    parts = []
    train_rows_kept = 0
    for idx, path in enumerate(train_files + test_files):
        table = pq.read_table(path, columns=["userId", "movieId", "rating", "timestamp"])
        part = {
            "userId": table["userId"].to_numpy(),
            "movieId": table["movieId"].to_numpy(),
            "rating": table["rating"].to_numpy(),
            "timestamp": table["timestamp"].to_numpy(),
        }
        if max_users is not None:
            keep = part["userId"] <= max_users
            part = {k: v[keep] for k, v in part.items()}
        if idx < len(train_files):
            train_rows_kept += int(part["userId"].shape[0])
        parts.append(part)
    merged = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
    return merged, train_rows_kept


def prepare(strategy: str, max_users: int | None) -> tuple[dict, dict]:
    train_files = list_parquet(strategy, "train")
    test_files = list_parquet(strategy, "test")
    parquet_bytes = sum(p.stat().st_size for p in train_files + test_files)
    parquet_rows = sum(
        pq.ParquetFile(p).metadata.num_rows for p in train_files + test_files
    )
    with Meter(f"load_split::{strategy}") as m_load:
        arrays, train_rows = load_split_tensors(strategy, max_users)
        uid = torch.as_tensor(arrays["userId"].astype(np.int64), device=DEVICE)
        mid = torch.as_tensor(arrays["movieId"].astype(np.int64), device=DEVICE)
        rating = torch.as_tensor(arrays["rating"].astype(np.float32), device=DEVICE)
        ts = torch.as_tensor(arrays["timestamp"].astype(np.int64), device=DEVICE)
        is_train = torch.zeros(uid.numel(), dtype=torch.bool, device=DEVICE)
        is_train[: min(train_rows, uid.numel())] = True
        positive = is_train & (rating >= RELEVANCE)
        sync()
    with Meter(f"prepare_index::{strategy}") as m_prep:
        users, ui = torch.unique(uid, return_inverse=True)
        items, ii = torch.unique(mid, return_inverse=True)
        eligible_mask = torch.bincount(ui[is_train], minlength=users.numel()) >= MIN_TRAIN
        eligible_ids = users[eligible_mask]
        test_pos = (~is_train) & positive
        truth_pairs = torch.stack([ui[test_pos], ii[test_pos]], dim=1)
        truth_pairs = truth_pairs[
            torch.isin(truth_pairs[:, 0], torch.where(eligible_mask)[0])
        ]
        truth_unique = torch.unique(truth_pairs, dim=0)
        seen_pairs = torch.stack([ui[is_train], ii[is_train]], dim=1)
        seen_unique = torch.unique(seen_pairs, dim=0)
        pos_pairs = torch.unique(
            torch.stack([ui[positive], ii[positive]], dim=1), dim=0
        )
        pos_rating = rating[positive]
        # Keep rating aligned with pos_pairs: recompute via pair sort.
        pair_key = pos_pairs[:, 0] * int(items.numel()) + pos_pairs[:, 1]
        all_key = ui[positive] * int(items.numel()) + ii[positive]
        order = torch.argsort(all_key)
        pos_rating_sorted = rating[positive][order]
        pos_rating = pos_rating_sorted[
            torch.searchsorted(all_key[order], pair_key)
        ]
        sync()
        tasks = {
            "parquet_files": len(train_files) + len(test_files),
            "parquet_bytes": int(parquet_bytes),
            "parquet_rows": int(parquet_rows),
            "rows_loaded": int(uid.numel()),
            "train_rows": int(is_train.sum()),
            "test_rows": int((~is_train).sum()),
            "positive_train_pairs": int(pos_pairs.shape[0]),
            "eligible_users": int(eligible_ids.numel()),
            "truth_pairs": int(truth_unique.shape[0]),
            "seen_pairs": int(seen_unique.shape[0]),
            "unique_items": int(items.numel()),
        }
    tensors = {
        "uid": uid,
        "mid": mid,
        "rating": rating,
        "ts": ts,
        "is_train": is_train,
        "positive": positive,
        "ui": ui,
        "ii": ii,
        "users": users,
        "items": items,
        "eligible_ids": eligible_ids,
        "truth_unique": truth_unique,
        "seen_unique": seen_unique,
        "pos_pairs": pos_pairs,
        "pos_rating": pos_rating,
    }
    return tensors, {"load": m_load.d, "prepare_index": m_prep.d, "tasks": tasks}


def truth_map(t: dict) -> dict[int, set[int]]:
    users = t["users"].cpu().tolist()
    items = t["items"].cpu().tolist()
    truth: dict[int, set[int]] = {}
    for u, i in t["truth_unique"].cpu().tolist():
        truth.setdefault(int(users[u]), set()).add(int(items[i]))
    return truth


def seen_map(t: dict) -> dict[int, set[int]]:
    users = t["users"].cpu().tolist()
    items = t["items"].cpu().tolist()
    seen: dict[int, set[int]] = {}
    for u, i in t["seen_unique"].cpu().tolist():
        seen.setdefault(int(users[u]), set()).add(int(items[i]))
    return seen


def ranking_cost(recs: dict[int, list[int]], truth: dict[int, set[int]]) -> float:
    from src.audit.metrics import mean_metric, ndcg_at_k

    score, _ = mean_metric(recs, truth, ndcg_at_k, TOP_K)
    return round(float(score), 4)


def topk_rows(scores: torch.Tensor, blocked: list[int]) -> torch.Tensor:
    if blocked:
        b = torch.tensor([blocked], dtype=torch.long, device=scores.device)
        scores = scores.scatter(1, b, float("-inf"))
    kk = min(TOP_K, scores.shape[1])
    return torch.topk(scores, k=kk, dim=1).indices


def run_mostpopular(t: dict) -> tuple[dict, dict]:
    items = t["items"]
    with Meter("fit::MostPopular") as m_fit:
        counts = torch.bincount(t["ii"][t["positive"]], minlength=items.numel())
        top = torch.argsort(-counts.to(torch.float32), stable=True)[:TOP_K]
    with Meter("score::MostPopular") as m_score:
        top_items = [int(v) for v in items[top].cpu().tolist()]
        rec = {int(u): list(top_items) for u in t["eligible_ids"].cpu().tolist()}
    with Meter("evaluate::MostPopular") as m_eval:
        score = ranking_cost(rec, truth_map(t))
    return {
        "ndcg10_probe": score,
        "predictions": len(rec),
        "fit_task": "count positive interactions per item, stable argsort",
        "score_task": "broadcast same top-10 to every eligible user",
        "seen_exclusion": "not applied by design (MostPopular baseline)",
        "fit": m_fit.d,
        "score": m_score.d,
        "evaluate": m_eval.d,
    }, {"fit": 1, "score": len(rec), "evaluate": len(rec)}


def run_random(t: dict) -> tuple[dict, dict]:
    items = t["items"]
    n_items = int(items.numel())
    users = t["eligible_ids"].cpu().tolist()
    seen = seen_map(t)
    pos = {int(i): p for p, i in enumerate(items.cpu().tolist())}
    with Meter("fit::Random") as m_fit:
        sync()
    g = torch.Generator(device=DEVICE).manual_seed(SEED)
    with Meter("score::Random") as m_score:
        rec = {}
        for u in users:
            blocked = [pos[i] for i in seen.get(int(u), ()) if i in pos]
            mask = torch.ones(n_items, dtype=torch.bool, device=DEVICE)
            if blocked:
                mask[torch.tensor(blocked, dtype=torch.long, device=DEVICE)] = False
            candidates = torch.where(mask)[0]
            k = min(TOP_K, candidates.numel())
            pick = candidates[
                torch.randperm(candidates.numel(), generator=g, device=DEVICE)[:k]
            ]
            rec[int(u)] = [int(items[p]) for p in pick.cpu().tolist()]
    with Meter("evaluate::Random") as m_eval:
        score = ranking_cost(rec, truth_map(t))
    return {
        "ndcg10_probe": score,
        "predictions": len(rec),
        "fit_task": "none (seed fixed)",
        "score_task": "masked uniform top-10 on GPU tensor indices",
        "seen_exclusion": "PASS (blocked in mask)",
        "fit": m_fit.d,
        "score": m_score.d,
        "evaluate": m_eval.d,
    }, {"fit": 0, "score": len(rec), "evaluate": len(rec)}


def _factor_solve(
    pos_pairs: torch.Tensor,
    pos_rating: torch.Tensor,
    n_target: int,
    n_source: int,
    other: torch.Tensor,
    reg: float,
    alpha: float,
    max_iter: int,
    seed: int,
    pair_chunk: int = 200_000,
    solve_chunk: int = 4096,
) -> torch.Tensor:
    """GPU implicit ALS closed-form solve for one side.

    c_ui = 1 + alpha*r_ui (matches Spark implicitPrefs with the rating column).
    Gram_u = V^T V + alpha * sum_{i in pos(u)} r_ui * v_i v_i^T + reg I.
    rhs_u  = sum_{i in pos(u)} (1 + alpha*r_ui) * v_i.
    """
    rank = int(other.shape[1])
    g = torch.Generator(device=DEVICE).manual_seed(seed)
    X = (torch.randn(n_target, rank, generator=g, device=DEVICE) * 0.1).float()
    eye = torch.eye(rank, device=DEVICE)
    base = other.t() @ other + reg * eye
    tu, si = pos_pairs[:, 0].long(), pos_pairs[:, 1].long()
    P = int(tu.numel())
    for _ in range(max_iter):
        gram = base.unsqueeze(0).expand(n_target, rank, rank).clone()
        rhs = torch.zeros(n_target, rank, device=DEVICE)
        for a in range(0, P, pair_chunk):
            b = min(a + pair_chunk, P)
            t, s, r = tu[a:b], si[a:b], pos_rating[a:b]
            v = other[s]
            ov = v.unsqueeze(2) * v.unsqueeze(1)
            gram.index_add_(0, t, ov * (alpha * r).unsqueeze(1).unsqueeze(2))
            rhs.index_add_(0, t, v * (1.0 + alpha * r).unsqueeze(1))
        solved = torch.empty_like(X)
        for a in range(0, n_target, solve_chunk):
            b = min(a + solve_chunk, n_target)
            solved[a:b] = torch.linalg.solve(
                gram[a:b], rhs[a:b].unsqueeze(2)
            ).squeeze(2)
        X = solved
    return X


def run_als(t: dict) -> tuple[dict, dict]:
    rank, max_iter, reg, alpha = 16, 8, 0.05, 10.0
    users = t["users"]
    items = t["items"]
    n_u, n_i = int(users.numel()), int(items.numel())
    pos_pairs, pos_rating = t["pos_pairs"], t["pos_rating"]
    with Meter("fit::ALS_implicit") as m_fit:
        V = (torch.randn(n_i, rank, generator=torch.Generator(device=DEVICE).manual_seed(SEED), device=DEVICE) * 0.1).float()
        for _ in range(max_iter):
            U = _factor_solve(pos_pairs, pos_rating, n_u, n_i, V, reg, alpha, 1, SEED + 1)
            rev = torch.stack([pos_pairs[:, 1], pos_pairs[:, 0]], dim=1)
            V = _factor_solve(rev, pos_rating, n_i, n_u, U, reg, alpha, 1, SEED + 2)
        sync()
    user_pos = {int(u): p for p, u in enumerate(users.cpu().tolist())}
    seen = seen_map(t)
    pos_item = {int(i): p for p, i in enumerate(items.cpu().tolist())}
    eval_users = [int(u) for u in t["eligible_ids"].cpu().tolist()]
    with Meter("score::ALS_implicit") as m_score:
        rec = {}
        chunk = 2048
        for start in range(0, len(eval_users), chunk):
            block = eval_users[start : start + chunk]
            idx = torch.tensor([user_pos[u] for u in block], dtype=torch.long, device=DEVICE)
            scores = U[idx] @ V.t()
            for offset, u in enumerate(block):
                blocked = [pos_item[i] for i in seen.get(u, ()) if i in pos_item]
                top = topk_rows(scores[offset : offset + 1], blocked)[0]
                rec[u] = [int(items[p]) for p in top.cpu().tolist()]
    with Meter("evaluate::ALS_implicit") as m_eval:
        score = ranking_cost(rec, truth_map(t))
    return {
        "ndcg10_probe": score,
        "predictions": len(rec),
        "fit_task": f"GPU implicit ALS {max_iter} sweeps, rank={rank}, reg={reg}, alpha={alpha}, confidence=1+alpha*rating",
        "score_task": "GPU batched U·V^T + top-10 with seen mask",
        "seen_exclusion": "PASS (masked before topk)",
        "fit": m_fit.d,
        "score": m_score.d,
        "evaluate": m_eval.d,
    }, {"fit": max_iter * 2, "score": len(eval_users), "evaluate": len(eval_users)}


def run_itemknn(t: dict) -> tuple[dict, dict]:
    k_neighbors, min_co = 100, 2
    item_block = 2048
    items = t["items"]
    n_i = int(items.numel())
    n_u = int(t["users"].numel())
    pp = t["pos_pairs"]
    with Meter("fit::ItemKNN_cosine") as m_fit:
        # Item-blocked GPU co-count. Never materialise the full n_items x
        # n_items matrix (would exceed 6 GB VRAM). For each item block build
        # both orientations explicitly so sparse.mm never sees a transposed
        # COO operand on CUDA.
        pop = torch.bincount(pp[:, 1], minlength=n_i).clamp(min=1).float()
        inv = 1.0 / torch.sqrt(pop)
        nbr_idx = torch.full((n_i, k_neighbors), -1, dtype=torch.long, device=DEVICE)
        nbr_w = torch.full((n_i, k_neighbors), float("-inf"), device=DEVICE)
        for a in range(0, n_i, item_block):
            b = min(a + item_block, n_i)
            take = (pp[:, 1] >= a) & (pp[:, 1] < b)
            loc = pp[take, 1] - a
            usrs = pp[take, 0]
            if loc.numel() == 0:
                continue
            ones = torch.ones(loc.numel(), device=DEVICE)
            r_usr = torch.sparse_coo_tensor(
                torch.stack([usrs, loc]), ones, size=(n_u, b - a), device=DEVICE
            ).coalesce()
            r_itm = torch.sparse_coo_tensor(
                torch.stack([loc, usrs]), ones, size=(b - a, n_u), device=DEVICE
            ).coalesce()
            co = torch.sparse.mm(r_itm, r_usr).to_dense()
            scale = inv[a:b]
            w = co * scale.unsqueeze(0) * scale.unsqueeze(1)
            w = w.masked_fill(co < min_co, float("-inf"))
            w.fill_diagonal_(float("-inf"))
            k = min(k_neighbors, b - a)
            cand_w, cand_local = torch.topk(w, k=k, dim=1)
            cand_idx = cand_local + a
            merge_w = torch.cat([nbr_w[a:b], cand_w], dim=1)
            merge_idx = torch.cat([nbr_idx[a:b], cand_idx], dim=1)
            order = torch.argsort(-merge_w, dim=1, stable=True)[:, :k_neighbors]
            nbr_w[a:b] = torch.gather(merge_w, 1, order)
            nbr_idx[a:b] = torch.gather(merge_idx, 1, order)
            del r_usr, r_itm, co, w, cand_w, cand_local, merge_w, merge_idx, order
        nbr_w = nbr_w.masked_fill(~torch.isfinite(nbr_w), 0.0)
        sync()
    seen = seen_map(t)
    pos_item = {int(i): p for p, i in enumerate(items.cpu().tolist())}
    eval_users = [int(u) for u in t["eligible_ids"].cpu().tolist()]
    with Meter("score::ItemKNN_cosine") as m_score:
        rec = {}
        for u in eval_users:
            cols = [pos_item[i] for i in seen.get(u, ()) if i in pos_item]
            if not cols:
                rec[u] = []
                continue
            ci = torch.tensor(cols, dtype=torch.long, device=DEVICE)
            flat_idx, flat_w = nbr_idx[ci].reshape(-1), nbr_w[ci].reshape(-1)
            valid = flat_idx >= 0
            if not bool(valid.any()):
                rec[u] = []
                continue
            flat_idx, flat_w = flat_idx[valid], flat_w[valid]
            uniq, inv_idx = torch.unique(flat_idx, return_inverse=True)
            agg = torch.zeros(uniq.numel(), device=DEVICE).scatter_add_(0, inv_idx, flat_w)
            keep = ~torch.isin(uniq, ci)
            uniq, agg = uniq[keep], agg[keep]
            if uniq.numel() == 0:
                rec[u] = []
                continue
            kk = min(TOP_K, uniq.numel())
            top = torch.topk(agg, k=kk).indices
            rec[u] = [int(items[p]) for p in uniq[top].cpu().tolist()]
    with Meter("evaluate::ItemKNN_cosine") as m_eval:
        score = ranking_cost(rec, truth_map(t))
    return {
        "ndcg10_probe": score,
        "predictions": len(rec),
        "fit_task": f"GPU item-blocked sparse co-count R^T·R (block={item_block} items) + cosine top-100 neighbors, min_co=2",
        "score_task": "GPU neighbor aggregation + top-10 with seen mask",
        "seen_exclusion": "PASS (masked after aggregation)",
        "fit": m_fit.d,
        "score": m_score.d,
        "evaluate": m_eval.d,
    }, {"fit": int(pp.shape[0]), "score": len(eval_users), "evaluate": len(eval_users)}


def run_sasrec(t: dict) -> tuple[dict, dict]:
    from src.audit import sasrec

    cfg = {
        "maxlen": 50,
        "hidden_units": 50,
        "num_blocks": 1,
        "num_heads": 1,
        "dropout_rate": 0.2,
        "lr": 1e-3,
        "batch_size": 32,
        "accum_steps": 4,
        "weight_decay": 0.0,
        "epochs": 20,
        "patience": 3,
        "loss": "cross_entropy_full_catalog_softmax",
    }
    train_pos = t["positive"]
    user_np = t["uid"][train_pos].cpu().numpy()
    item_np = t["mid"][train_pos].cpu().numpy()
    ts_np = t["ts"][train_pos].cpu().numpy()
    with Meter("fit_prep::SASRec_CE") as m_prep:
        vocab, vocab_pos = sasrec.build_vocab(item_np)
        n_items = int(vocab.size)
        seqs = sasrec.build_sequences(
            user_np,
            np.asarray([vocab_pos[int(i)] for i in item_np], dtype=np.int64),
            ts_np,
            max_len=cfg["maxlen"],
        )
    all_users = sorted(seqs)
    rng = np.random.default_rng(SEED)
    val_mask = rng.random(len(all_users)) < 0.1
    val_users = {all_users[i] for i in np.where(val_mask)[0]}
    seqs_fit = {u: seqs[u] for u in all_users if u not in val_users}
    seqs_val = {u: seqs[u] for u in all_users if u in val_users}
    data_fit, data_val = sasrec.SeqData(seqs_fit), sasrec.SeqData(seqs_val)
    net = sasrec.make_model(
        torch, n_items, cfg["hidden_units"], cfg["maxlen"], cfg["num_blocks"],
        cfg["num_heads"], cfg["dropout_rate"], DEVICE,
    )
    with Meter("fit::SASRec_CE") as m_fit:
        _, history, meta = sasrec.train_model(
            torch, net, data_fit, data_val, n_items, DEVICE,
            epochs=cfg["epochs"], lr=cfg["lr"], batch_size=cfg["batch_size"],
            accum_steps=cfg["accum_steps"], weight_decay=cfg["weight_decay"],
            patience=cfg["patience"], seed=SEED, k_eval=TOP_K,
        )
    truth = truth_map(t)
    seen = seen_map(t)
    eval_users = [u for u in truth if u in seqs and truth[u]]
    with Meter("score::SASRec_CE") as m_score:
        raw = sasrec.recommend_topk(
            torch, net, seqs, eval_users, seen, vocab_pos, n_items, DEVICE,
            k=TOP_K, chunk=128,
        )
        rec = {u: [int(v) for v in arr] for u, arr in raw.items()}
    with Meter("evaluate::SASRec_CE") as m_eval:
        score = ranking_cost(rec, truth)
    return {
        "ndcg10_probe": score,
        "predictions": len(rec),
        "fit_task": f"SASRec+CE train {meta['epochs_run']} epochs, best={meta['best_epoch']}",
        "score_task": "GPU full-catalog top-10 with seen mask",
        "seen_exclusion": "PASS (masked before topk)",
        "params": int(sum(p.numel() for p in net.parameters())),
        "fit_prep": m_prep.d,
        "fit": m_fit.d,
        "score": m_score.d,
        "evaluate": m_eval.d,
    }, {"fit": int(meta["epochs_run"]), "score": len(eval_users), "evaluate": len(eval_users)}


def hardware_manifest() -> dict:
    out = {
        "recorded_at_utc": utc_now(),
        "hostname": platform.node(),
        "os": platform.platform(),
        "python": platform.python_version(),
        "python_executable": str(Path(sys.executable)),
        "cpu_logical": os.cpu_count(),
        "gpu": gpu_snapshot(),
    }
    if torch.cuda.is_available():
        try:
            nvidia = subprocess.run(
                ["nvidia-smi", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader,nounits"],
                capture_output=True, text=True, timeout=10, check=True,
            )
            out["nvidia_smi"] = nvidia.stdout.strip()
        except Exception as exc:
            out["nvidia_smi_error"] = str(exc)
    return out


RUNNERS = {
    "MostPopular": run_mostpopular,
    "Random": run_random,
    "ALS_implicit": run_als,
    "ItemKNN_cosine": run_itemknn,
    "SASRec_CE": run_sasrec,
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="limit to first 3,000 user IDs")
    ap.add_argument("--models", nargs="*", default=MODEL_ORDER, choices=MODEL_ORDER)
    ap.add_argument("--splits", nargs="*", default=SPLIT_ORDER, choices=SPLIT_ORDER)
    ap.add_argument("--resume", action="store_true", help="resume from an existing report, skipping COMPLETED model/split rows")
    args = ap.parse_args()
    max_users = 3000 if args.smoke else None
    REPORTS = ROOT / "reports"
    REPORTS.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    suffix = "_smoke" if args.smoke else ""
    out_json = REPORTS / f"gpu_cost_benchmark{suffix}.json"
    out_csv = REPORTS / f"gpu_cost_benchmark{suffix}.csv"

    itemknn_caveat = (
        "ItemKNN uses item-blocked GPU sparse co-count (block=2048 items) with dense block top-100; "
        "it is a cost-measurement implementation, not the canonical scipy driver implementation."
    )
    if args.resume and out_json.exists():
        result = json.loads(out_json.read_text(encoding="utf-8"))
        result["models"] = args.models
        result["splits"] = args.splits
        result["resumed_at_utc"] = utc_now()
        if itemknn_caveat not in result.get("caveats", []):
            result.setdefault("caveats", []).append(itemknn_caveat)
        done = {(r["model"], r["split"]) for r in result.get("rows", []) if r.get("status") == "COMPLETED"}
    else:
        result = {
            "benchmark_id": f"gpu_cost_{stamp}{suffix}",
            "created_at_utc": utc_now(),
            "protocol_id": PROTOCOL_ID,
            "seed": SEED,
            "top_k": TOP_K,
            "relevance_threshold": RELEVANCE,
            "fit_scope": "FULL all users in parquet" if max_users is None else f"SMOKE user IDs <= {max_users}",
            "purpose": "GPU-only cost benchmark; NOT a quality rerun and NOT comparable to prior CPU runs",
            "hardware": hardware_manifest(),
            "models": args.models,
            "splits": args.splits,
            "rows": [],
            "caveats": [
                "Quality `ndcg10_probe` is only a sanity check on this run's prepared tensors; canonical NDCG stays in comparison.json.",
                "All measured models run on one RTX 4050 laptop GPU; no CPU-vs-GPU runtime comparison is made.",
                "Random/MostPopular/ALS/ItemKNN use new GPU implementations implemented for cost measurement; numbers do not validate canonical model quality.",
                "RSS sampled at phase boundaries only; not a continuous peak-RSS trace.",
                "ALS confidence uses 1 + alpha*rating, matching Spark implicitPrefs on the rating column.",
                itemknn_caveat,
            ],
        }
        done = set()
    started = time.perf_counter()
    for strategy in args.splits:
        with Meter(f"prepare::{strategy}") as m_all_prep:
            tensors, prep = prepare(strategy, max_users)
        for model in args.models:
            if (model, strategy) in done:
                print(f"{stamp} {strategy} {model} SKIP_COMPLETED", flush=True)
                continue
            print(f"{stamp} {strategy} {model}", flush=True)
            try:
                with Meter(f"model::{model}::{strategy}") as m_total:
                    detail, counts = RUNNERS[model](tensors)
                record = {
                    "model": model,
                    "split": strategy,
                    "status": "COMPLETED",
                    "task_counts": counts,
                    "preparation": prep,
                    "preparation_total": m_all_prep.d,
                    "model_detail": detail,
                    "model_total": m_total.d,
                }
            except Exception as exc:
                record = {
                    "model": model,
                    "split": strategy,
                    "status": "FAILED",
                    "error": f"{type(exc).__name__}: {exc}",
                }
                print("FAILED", record["error"], flush=True)
            result["rows"].append(record)
            out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        del tensors
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
    result["finished_at_utc"] = utc_now()
    result["benchmark_wall_seconds"] = round(time.perf_counter() - started, 2)
    if args.resume:
        result["resume_session_wall_seconds"] = result["benchmark_wall_seconds"]
    result["hardware"]["gpu_after"] = gpu_snapshot()
    out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    fields = [
        "benchmark_id", "model", "split", "status",
        "ndcg10_probe", "total_wall_seconds", "fit_wall_seconds", "score_wall_seconds",
        "evaluate_wall_seconds", "cpu_seconds", "gpu_peak_mib", "rss_end_mb",
        "disk_read_bytes", "disk_write_bytes", "tasks",
    ]
    with out_csv.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for r in result["rows"]:
            d = r.get("model_detail", {})
            total = r.get("model_total", {})
            writer.writerow(
                {
                    "benchmark_id": result["benchmark_id"],
                    "model": r["model"],
                    "split": r["split"],
                    "status": r["status"],
                    "ndcg10_probe": d.get("ndcg10_probe", ""),
                    "total_wall_seconds": total.get("wall_seconds", ""),
                    "fit_wall_seconds": d.get("fit", {}).get("wall_seconds", ""),
                    "score_wall_seconds": d.get("score", {}).get("wall_seconds", ""),
                    "evaluate_wall_seconds": d.get("evaluate", {}).get("wall_seconds", ""),
                    "cpu_seconds": total.get("cpu_seconds", ""),
                    "gpu_peak_mib": total.get("gpu_peak_allocated_mib", ""),
                    "rss_end_mb": total.get("rss_end_mb", ""),
                    "disk_read_bytes": total.get("disk_read_bytes", ""),
                    "disk_write_bytes": total.get("disk_write_bytes", ""),
                    "tasks": json.dumps(r.get("task_counts", {}), ensure_ascii=False),
                }
            )
    print("OK", out_json, out_csv, result["benchmark_wall_seconds"], "seconds", flush=True)
    return 0 if all(r["status"] == "COMPLETED" for r in result["rows"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
