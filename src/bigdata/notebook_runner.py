"""Chạy cell notebook locally để tạo bản .executed.ipynb có output thật (không cần nbclient/Jupyter)."""
from __future__ import annotations
import contextlib, io, json, sys, time, types
from pathlib import Path
from typing import Any

class _DisplayObj:
    def __init__(self, mime: str, data: str):
        self.mime, self.data = mime, data

def _install_fake_display(capture: list[_DisplayObj]):
    ipy = types.ModuleType("IPython"); disp = types.ModuleType("IPython.display")
    class SVG:
        def __init__(self, data=None, filename=None):
            self.data = data or Path(filename).read_text(encoding="utf-8")
    class Image:
        def __init__(self, data=None, filename=None):
            self.filename = filename; self.data = data
    class HTML:
        def __init__(self, data): self.data = data
    def display(x):
        if isinstance(x, SVG): capture.append(_DisplayObj("image/svg+xml", x.data))
        elif isinstance(x, Image):
            b = x.data if x.data else Path(x.filename).read_bytes()
            import base64
            capture.append(_DisplayObj("image/png", base64.b64encode(b).decode("ascii")))
        elif isinstance(x, HTML): capture.append(_DisplayObj("text/html", x.data))
    disp.SVG, disp.Image, disp.HTML, disp.display = SVG, Image, HTML, display
    ipy.display = disp
    saved = {k: sys.modules.get(k) for k in ("IPython", "IPython.display")}
    sys.modules["IPython"], sys.modules["IPython.display"] = ipy, disp
    return saved

class _Tee:
    def __init__(self, *streams): self.streams = streams
    def write(self, s):
        for st in self.streams: st.write(s); st.flush()
    def flush(self):
        for st in self.streams: st.flush()

def execute_notebook(src: str | Path, dst: str | Path, *, cells_limit: int | None = None,
                     overrides: dict[str, Any] | None = None, tee: bool = False) -> dict[str, Any]:
    src, dst = Path(src), Path(dst)
    nb = json.loads(src.read_text(encoding="utf-8"))
    ns: dict[str, Any] = {"__name__": "__main__", "__file__": str(src), **(overrides or {})}
    ran = 0
    for idx, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") != "code": continue
        if cells_limit is not None and ran >= cells_limit: break
        ran += 1
        src_text = "".join(cell["source"])
        out, err, disp = io.StringIO(), io.StringIO(), []
        saved = _install_fake_display(disp)
        t0 = time.perf_counter()
        try:
            stdout_sink = _Tee(out, sys.__stdout__) if tee else out
            stderr_sink = _Tee(err, sys.__stderr__) if tee else err
            with contextlib.redirect_stdout(stdout_sink), contextlib.redirect_stderr(stderr_sink):
                exec(compile(src_text, f"{src.name}:cell{idx}", "exec"), ns)
            status = "OK"
        except Exception as e:
            status = f"ERROR {type(e).__name__}: {e}"
        finally:
            for k, v in saved.items():
                if v is None: sys.modules.pop(k, None)
                else: sys.modules[k] = v
        ms = round((time.perf_counter() - t0) * 1000, 1)
        outputs: list[dict[str, Any]] = []
        if out.getvalue(): outputs.append({"output_type": "stream", "name": "stdout", "text": out.getvalue().splitlines(True)})
        if err.getvalue(): outputs.append({"output_type": "stream", "name": "stderr", "text": err.getvalue().splitlines(True)})
        for d in disp:
            data = {d.mime: ([d.data] if d.mime == "image/svg+xml" else d.data)}
            data["text/plain"] = [f"<{d.mime}>"]
            outputs.append({"output_type": "display_data", "data": data, "metadata": {}})
        cell["outputs"] = outputs
        cell["execution_count"] = ran
        cell["metadata"] = {**cell.get("metadata", {}), "exec_ms": ms, "status": status}
        if status.startswith("ERROR"):
            cell["outputs"].append({"output_type": "error", "ename": status.split(":")[0],
                                    "evalue": status, "traceback": [status]})
            break
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"src": str(src), "dst": str(dst), "cells_run": ran, "status": status}
