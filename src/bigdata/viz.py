"""Biểu đồ SVG bằng stdlib — không cần matplotlib (VM Dataproc không outbound).

`save_and_display()` vừa lưu `.svg` vào `figures/`, vừa gọi `IPython.display.SVG`
để hiện inline trong Jupyter. Khi chạy qua `notebook_runner`, display được giả lập
để nhét thẳng output `image/svg+xml` vào file `.executed.ipynb`.
"""
from __future__ import annotations
import html
from pathlib import Path
from typing import Sequence

PALETTE = [(80,200,140),(245,160,70),(110,170,250),(220,110,150),(160,140,240),(120,210,210)]

def _esc(s: Any) -> str: return html.escape(str(s))

# Biểu đồ cột dọc: nhãn + giá trị, tự chia tỷ lệ theo giá trị lớn nhất.
def svg_bar(title: str, items: Sequence[tuple[str, float]], *, subtitle: str = "",
            width: int = 1000, height: int = 420, unit: str = "") -> str:
    items = list(items)
    mx = max([float(v) for _, v in items] + [1.0])
    left, top, plot_w, plot_h = 180, 90, width - 240, height - 150
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             '<rect width="100%" height="100%" fill="#121826"/>',
             f'<text x="28" y="42" fill="#ebf2ff" font-family="Segoe UI,Arial" font-size="24" font-weight="bold">{_esc(title)}</text>']
    if subtitle:
        parts.append(f'<text x="28" y="68" fill="#a0b2cd" font-family="Segoe UI,Arial" font-size="14">{_esc(subtitle)}</text>')
    n = max(len(items), 1); gap = 12; bw = max(18, (plot_w - gap*(n-1)) / n)
    for i, (label, val) in enumerate(items):
        x = left + i*(bw+gap); bh = (float(val)/mx)*plot_h; y = top + plot_h - bh
        c = PALETTE[i % len(PALETTE)]
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="6" fill="rgb{c}"/>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="{y-8:.1f}" fill="#ebf2ff" font-family="Segoe UI,Arial" font-size="13" text-anchor="middle">{_esc(val)}{_esc(unit)}</text>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="{top+plot_h+24:.1f}" fill="#c8d4ea" font-family="Segoe UI,Arial" font-size="12" text-anchor="middle">{_esc(label)}</text>')
    parts.append(f'<line x1="{left}" y1="{top+plot_h}" x2="{left+plot_w}" y2="{top+plot_h}" stroke="#7896c8" stroke-width="2"/>')
    parts.append('</svg>')
    return "\n".join(parts)

# Các hộp trạng thái nối mũi tên: before → fault → recover.
def svg_timeline(title: str, stages: Sequence[tuple[str, Sequence[str]]], *, subtitle: str = "",
                 width: int = 1400, height: int = 430) -> str:
    stages = list(stages); n = max(len(stages), 1)
    margin, gap = 40, 24
    bw = (width - 2*margin - gap*(n-1)) / n
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             '<rect width="100%" height="100%" fill="#121826"/>',
             f'<text x="{margin}" y="42" fill="#ebf2ff" font-family="Segoe UI,Arial" font-size="24" font-weight="bold">{_esc(title)}</text>']
    if subtitle:
        parts.append(f'<text x="{margin}" y="68" fill="#a0b2cd" font-family="Segoe UI,Arial" font-size="14">{_esc(subtitle)}</text>')
    for i, (head, lines) in enumerate(stages):
        x = margin + i*(bw+gap); y = 120; box_h = height - 190
        c = PALETTE[i % len(PALETTE)]
        parts.append(f'<rect x="{x:.1f}" y="{y}" width="{bw:.1f}" height="{box_h}" rx="16" fill="#1e283e" stroke="rgb{c}" stroke-width="3"/>')
        parts.append(f'<text x="{x+18:.1f}" y="{y+36}" fill="rgb{c}" font-family="Segoe UI,Arial" font-size="18" font-weight="bold">{_esc(head)}</text>')
        for j, line in enumerate(lines):
            parts.append(f'<text x="{x+18:.1f}" y="{y+74+j*30}" fill="#e1e8f5" font-family="Segoe UI,Arial" font-size="15">{_esc(line)}</text>')
        if i + 1 < n:
            ax = x + bw + 4; ay = y + box_h/2
            parts.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{ax+gap-8:.1f}" y2="{ay:.1f}" stroke="#7896c8" stroke-width="4"/>')
            parts.append(f'<polygon points="{ax+gap-4:.1f},{ay:.1f} {ax+gap-16:.1f},{ay-8:.1f} {ax+gap-16:.1f},{ay+8:.1f}" fill="#7896c8"/>')
    parts.append('</svg>')
    return "\n".join(parts)

# Nhiều series trong cùng nhóm (ví dụ split × model).
def svg_grouped_bars(title: str, groups: Sequence[str], series: dict[str, Sequence[float]], *, subtitle: str = "") -> str:
    width, height, left, top, plot_w, plot_h = 1100, 460, 170, 95, 890, 310
    mx = max([float(v) for vals in series.values() for v in vals] + [1.0])
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             '<rect width="100%" height="100%" fill="#121826"/>',
             f'<text x="28" y="42" fill="#ebf2ff" font-family="Segoe UI,Arial" font-size="24" font-weight="bold">{_esc(title)}</text>']
    if subtitle: parts.append(f'<text x="28" y="68" fill="#a0b2cd" font-family="Segoe UI,Arial" font-size="14">{_esc(subtitle)}</text>')
    k = max(len(series), 1); ng = max(len(groups), 1); gw = plot_w / ng; bw = (gw - 20) / k
    for gi, g in enumerate(groups):
        gx = left + gi*gw + 10
        for si, (name, vals) in enumerate(series.items()):
            v = float(vals[gi]) if gi < len(vals) else 0.0
            bh = (v/mx)*plot_h; x = gx + si*bw; y = top + plot_h - bh
            c = PALETTE[si % len(PALETTE)]
            parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(bw-4,2):.1f}" height="{bh:.1f}" rx="4" fill="rgb{c}"/>')
            parts.append(f'<text x="{x+bw/2:.1f}" y="{y-6:.1f}" fill="#ebf2ff" font-family="Segoe UI,Arial" font-size="11" text-anchor="middle">{v:.4g}</text>')
        parts.append(f'<text x="{gx+gw/2:.1f}" y="{top+plot_h+28:.1f}" fill="#c8d4ea" font-family="Segoe UI,Arial" font-size="13" text-anchor="middle">{_esc(g)}</text>')
    for si, name in enumerate(series):
        parts.append(f'<rect x="{left+si*150}" y="{height-36}" width="14" height="14" fill="rgb{PALETTE[si%len(PALETTE)]}"/>')
        parts.append(f'<text x="{left+si*150+22}" y="{height-24}" fill="#c8d4ea" font-family="Segoe UI,Arial" font-size="13">{_esc(name)}</text>')
    parts.append('</svg>')
    return "\n".join(parts)

def save_and_display(svg: str, path: str | Path, caption: str = "") -> Path:
    p = Path(path); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(svg, encoding="utf-8")
    try:
        from IPython.display import SVG, display
        display(SVG(data=svg))
    except Exception:
        print(f"[SVG] {p}" + (f" — {caption}" if caption else ""), flush=True)
    return p
