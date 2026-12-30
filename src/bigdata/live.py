"""Streaming log real-time cho Jupyter, có chế độ replay từ artifact thật (không tốn cloud).

Ý tưởng:
- `stream_command()` dùng Popen + đọc stdout từng dòng → Jupyter hiển thị ngay,
  giống log train model, đồng thời ghi nhật ký có timestamp vào `logs/*.log`.
- `stream_replay()` phát lại file log ĐÃ LƯU TRƯỚC ĐÓ để test/minh hoạ mà
  không tạo resource trả phí; gắn tag `[REPLAY]` để không nhầm với log LIVE.
- `run_or_replay()` là cổng thống nhất: `dry_run=True` → replay, `False` → LIVE.
"""
from __future__ import annotations
import subprocess, time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence

@dataclass
class StreamResult:
    rc: int
    log_path: Path | None
    lines: int
    mode: str

def _stamp() -> str:
    return time.strftime("%H:%M:%S")

def _emit(line: str, log_fp, tag: str = "") -> None:
    """In có flush=True để Jupyter cập nhật stream ngay; ghi cùng dòng vào file log."""
    out = f"[{_stamp()}]{tag} {line}".rstrip()
    try:
        print(out, flush=True)
    except UnicodeEncodeError:
        print(out.encode("ascii", "replace").decode("ascii"), flush=True)
    if log_fp:
        log_fp.write(out + "\n")
        log_fp.flush()

def stream_replay(path: str | Path, *, log_path: str | Path | None = None, tag: str = " REPLAY") -> StreamResult:
    """Phát lại log đã lưu thật để kiểm tra trực quan mà không tạo resource.

    Không bao giờ tự bịa log: nếu `path` không tồn tại thì raise FileNotFoundError
    ở `run_or_replay()`.
    """
    src = Path(path)
    dst = Path(log_path) if log_path else None
    if dst:
        dst.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with _null_ctx(dst) as fp, src.open("r", encoding="utf-8", errors="replace") as f:
        for line in f:
            _emit(line.rstrip("\n"), fp, tag)
            n += 1
    return StreamResult(0, dst, n, "replay")

class _null_ctx:
    def __init__(self, p): self.p = p; self.f = None
    def __enter__(self):
        if self.p:
            self.p.parent.mkdir(parents=True, exist_ok=True)
            self.f = self.p.open("w", encoding="utf-8")
            return self.f
        class _Sink:
            def write(self, s): pass
            def flush(self): pass
        return _Sink()
    def __exit__(self, *a):
        if self.f: self.f.close()

def stream_command(cmd: Sequence[str], *, cwd: str | Path | None = None,
                   log_path: str | Path | None = None, timeout: int | None = None,
                   tag: str = "", env: dict[str, str] | None = None) -> StreamResult:
    """Chạy lệnh thật, in từng dòng ngay khi có (Jupyter stream output) + lưu log.

    `env` dùng để truyền BIGDATA_LIVE_STREAM=1 xuống driver; `rc=124` nếu timeout
    (tiến trình con bị kill để không để lại cloud resource treo).
    """
    dst = Path(log_path) if log_path else None
    if dst:
        dst.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with _null_ctx(dst) as fp:
        p = subprocess.Popen(list(cmd), cwd=str(cwd) if cwd else None,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             text=True, encoding="utf-8", errors="replace", bufsize=1,
                             env=env)
        try:
            assert p.stdout is not None
            for line in p.stdout:
                _emit(line.rstrip("\n"), fp, tag)
                n += 1
            rc = p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            p.kill(); rc = 124
            _emit("TIMEOUT_KILLED", fp, " ERR")
    return StreamResult(rc, dst, n, "live")

def run_or_replay(cmd: Sequence[str], replay_file: str | Path | None, *, dry_run: bool,
                  cwd=None, log_path=None, timeout=None, env=None) -> StreamResult:
    if dry_run:
        if not replay_file or not Path(replay_file).exists():
            raise FileNotFoundError("dry_run=True cần replay_file có thật; không tự bịa log")
        return stream_replay(replay_file, log_path=log_path)
    return stream_command(cmd, cwd=cwd, log_path=log_path, timeout=timeout, env=env)
