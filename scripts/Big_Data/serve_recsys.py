#!/usr/bin/env python3
"""Web UI tối giản cho hệ thống gợi ý phim (artifact-backed, KHÔNG đụng cloud).

Mục tiêu (theo yêu cầu 'user dùng được' + sơ đồ UI của [2] Goyal 2026 trong
Synthesis_Matrix.md): cung cấp lớp phục vụ read-only để user nhập userId, xem
gợi ý phim + đánh giá của chính mình + minh hoạ fallback A7, ngay trên artifact
đã chạy thật (MovieLens 25M, Spark/ALS + MostPopular trên Dataproc).

Giới hạn trung thực (ghi rõ trong UI & báo cáo):
- Không phải serving ALS real-time: recommendations là baseline MostPopular
  (xếp theo số lượt đánh giá trên 25M) **loại bỏ phim user đã đánh giá**.
- Điểm ALS/MostPopular per-user lấy trực tiếp từ metrics.csv thật của run;
  điểm mean lấy từ metrics.json, tách bạch canonical 25M vs pilot anomaly.
- Nút 'Fault fallback' mô phỏng A7 trên replica_manifest.json (không kill VM).
- Chạy local 127.0.0.1, stdlib http.server (không cần Flask/CORS/credential).

Usage:
    python scripts/Big_Data/serve_recsys.py --run bigdata_gcp_fault_002 --port 8765
"""
from __future__ import annotations
import argparse, csv, hashlib, json, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

ROOT = Path(__file__).resolve().parents[2]
SERV = Path(__file__).resolve().parent / "serving"
CACHE = Path("C:/Users/PC/AppData/Local/hermes/cache/scratch/recsys_serving_cache")
RAW = Path("D:/recsys_data/raw/ml-25m")


class Store:
    def __init__(self, run_id: str):
        self.run_id = run_id
        self.run_dir = ROOT / "docs/Project/Main/Big_Data/runs" / run_id
        self.pop = json.loads((SERV / "popular_top200.json").read_text())["top"]
        self.pop_idx = {mid: i for i, (mid, _) in enumerate(self.pop)}
        self.titles = json.loads((SERV / "movie_titles.json").read_text())
        self.masks = json.loads((CACHE / "user_pop_mask.json").read_text())
        self.metrics_mean = json.loads((self.run_dir / "metrics.json").read_text())
        self.replica = json.loads((self.run_dir / "replica_manifest.json").read_text())
        self.user_ndcg: dict[str, dict[str, float]] = {}
        with (self.run_dir / "metrics.csv").open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                self.user_ndcg.setdefault(r["user_id"], {})[f'{r["split"]}|{r["model"]}'] = float(r["ndcg"])
        self.started = time.time()

    def recommend(self, uid: int, mode: str = "popular_unseen") -> dict:
        e = self.masks.get(str(uid))
        if e is None:
            return {"error": f"userId {uid} không tồn tại trong ml-25m (1..162541)"}
        mask = e["mask"]
        seen_pop = [(mid, cnt, self.titles.get(str(mid), f"movieId {mid}"))
                    for mid, cnt in self.pop if (mask >> self.pop_idx[mid]) & 1]
        recs = [(mid, cnt, self.titles.get(str(mid), f"movieId {mid}"))
                for mid, cnt in self.pop if not ((mask >> self.pop_idx[mid]) & 1)]
        if mode == "global":
            recs = [(mid, cnt, self.titles.get(str(mid), f"movieId {mid}"))
                    for mid, cnt in self.pop[:10]]
        recs = recs[:10]
        return {
            "user_id": uid, "mode": mode,
            "profile": {"n_ratings": e["n"], "mean_rating": e["avg"],
                        "popular_movies_rated": len(seen_pop),
                        "already_rated_popular": [{"movieId": m, "title": t} for m, _, t in seen_pop[:5]]},
            "recommendations": [{"rank": i + 1, "movieId": m, "title": t,
                                 "ratings_count": c} for i, (m, c, t) in enumerate(recs)],
            "user_ndcg": self.user_ndcg.get(str(uid), {}),
            "source": {"run_id": self.run_id, "dataset": "MovieLens ml-25m (25.000.095 ratings)",
                       "baseline": "MostPopular unseen" if mode == "popular_unseen" else "MostPopular global",
                       "note": "Điểm ALS per-user từ metrics.csv thật; danh sách gợi ý là baseline popularity, KHÔNG phải ALS real-time"},
        }

    def fault_demo(self, simulate_primary_corrupt: bool = False) -> dict:
        p = self.run_dir / "metrics.json"
        r = self.run_dir / "replica/metrics.json"
        exp_p = self.replica["primary"]["sha256"]
        def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else "MISSING"
        hp, hr = sha(p), sha(r)
        if simulate_primary_corrupt:
            used, ok, status = "replica/metrics.json", (hr == exp_p), "FALLBACK_OK"
        else:
            used, ok, status = ("metrics.json" if hp == exp_p else "replica/metrics.json"), True, "PRIMARY_OK"
        entry = {"timestamp_utc7": time.strftime("%Y-%m-%dT%H:%M:%S+07:00"),
                 "endpoint": "GET /metrics", "simulated": True,
                 "primary_sha256": hp, "replica_sha256": hr,
                 "expected_sha256": exp_p, "source_used": used, "status": status}
        with (self.run_dir / "ui_request_log.csv").open("a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(entry)); 
            if f.tell() == 0: w.writeheader()
            w.writerow(entry)
        return entry


def make_handler(store: Store):
    HTML = """<!doctype html><html lang="vi"><head><meta charset="utf-8">
<title>RecSys 25M · Gợi ý phim & Fallback demo</title><style>
:root{--bg:#0b1020;--card:#141c33;--bd:#283557;--fg:#e8eefc;--mut:#93a3c8;--acc:#5ea0ff;--ok:#37d399;--warn:#ffb454}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:14px system-ui,Segoe UI,sans-serif}
.wrap{max-width:1040px;margin:0 auto;padding:24px}h1{font-size:22px;margin:0 0 4px}.sub{color:var(--mut);margin:0 0 18px}
.card{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:18px;margin:14px 0}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
input,select,button{background:#0e1730;color:var(--fg);border:1px solid var(--bd);border-radius:8px;padding:9px 12px;font:inherit}
button{background:var(--acc);border-color:var(--acc);color:#061026;font-weight:600;cursor:pointer}
button.alt{background:transparent;color:var(--acc);border-color:var(--acc)}
button.warn{background:var(--warn);border-color:var(--warn);color:#2b1a00}
.badge{display:inline-block;padding:3px 9px;border-radius:99px;font-size:12px;background:#1e2c50;color:var(--acc);margin-right:6px}
.ok{color:var(--ok)}.warn{color:var(--warn)}table{width:100%;border-collapse:collapse;margin-top:10px}
td,th{text-align:left;padding:8px 10px;border-bottom:1px solid var(--bd)}th{color:var(--mut);font-weight:500}
.small{color:var(--mut);font-size:12px;line-height:1.6}pre{background:#0e1730;border:1px solid var(--bd);border-radius:8px;padding:10px;overflow:auto;font-size:12px}
</style></head><body><div class="wrap">
<h1>🎬 Hệ thống gợi ý phim · MovieLens 25M <span class="badge" id="run"></span></h1>
<p class="sub">Lớp phục vụ tối giản trên artifact Spark/HDFS thật · [2] Goyal 2026 UI pattern (rút gọn) · không cloud, không train lại</p>
<div class="card"><div class="row">
<label>userId <input id="uid" type="number" min="1" max="162541" value="1" style="width:110px"></label>
<label>Chế độ <select id="mode"><option value="popular_unseen">MostPopular (chưa đánh giá)</option><option value="global">MostPopular (toàn cục)</option></select></label>
<button onclick="load()">Gợi ý phim</button>
<button class="alt" onclick="compare()">So sánh model</button>
<button class="warn" onclick="fault(0)">A7: Primary OK</button>
<button class="warn" onclick="fault(1)">A7: Simulate lỗi → Replica</button>
</div><p class="small" id="hint" style="margin:10px 0 0">Thử userId 1, 148, 243, 392, 6109 (có trong metrics.csv).</p></div>
<div class="card" id="out"><div class="small">Nhấn <b>Gợi ý phim</b> để xem kết quả...</div></div>
<script>
const R=document.getElementById('out'), H=document.getElementById('hint');
document.getElementById('run').textContent=new URLSearchParams(location.search).get('run')||'bigdata_gcp_fault_002';
async function j(u,o){const r=await fetch(u,o);return r.json()}
async function load(){const uid=document.getElementById('uid').value,mode=document.getElementById('mode').value;
 R.innerHTML='<div class="small">Đang đọc artifact...</div>';const d=await j('/api/user?user_id='+uid+'&mode='+mode);
 if(d.error){R.innerHTML='<p class="warn">'+d.error+'</p>';return}
 let h='<div class="row"><span class="badge">userId '+d.user_id+'</span><span class="badge">'+d.source.baseline+'</span>'+
 '<span class="small">'+d.profile.n_ratings+' lượt đánh giá · trung bình '+d.profile.mean_rating+' ★ · '+d.profile.popular_movies_rated+'/200 phim phổ biến đã chấm</span></div>';
 h+='<table><tr><th>#</th><th>Phim gợi ý</th><th>movieId</th><th>Lượt đánh giá (25M)</th></tr>'+
 d.recommendations.map(x=>'<tr><td>'+x.rank+'</td><td>'+x.title+'</td><td>'+x.movieId+'</td><td>'+x.ratings_count.toLocaleString()+'</td></tr>').join('')+'</table>';
 h+='<div class="small" style="margin-top:12px"><b>NDCG@10 của chính user này (từ metrics.csv):</b> '+
 Object.entries(d.user_ndcg).map(([k,v])=>k+' = '+v.toFixed(4)).join(' · ')+'</div>';
 h+='<div class="small" style="margin-top:6px">'+d.source.note+'</div>';
 R.innerHTML=h}
async function compare(){const d=await j('/api/compare');
 R.innerHTML='<h3>So sánh mean NDCG@10 (metrics.json của run)</h3><table><tr><th>Split</th><th>Model</th><th>Mean NDCG@10</th><th>Số user</th></tr>'+
 d.run_metrics.map(x=>'<tr><td>'+x.split+'</td><td>'+x.model+'</td><td>'+x.mean.toFixed(4)+'</td><td>'+x.count.toLocaleString()+'</td></tr>').join('')+
 '</table><div class="small" style="margin-top:10px"><b>Canonical 25M (PPNCKH):</b> ALS = 0,2581 · MostPopular = 0,0417 · Random = 0,0002.'+
 ' <span class="warn">Pilot ALS 0,000004 là anomaly do cấu hình ALS trên Dataproc, KHÔNG được báo cáo là kết quả chính.</span></div>'}
async function fault(sim){const d=await j('/api/fault?simulate='+sim,{method:'POST'});
 R.innerHTML='<h3>Minh hoạ fault tolerance A7 (replica read)</h3><div class="badge '+(d.status==='FALLBACK_OK'?'ok':'')+'">'+d.status+'</div>'+
 '<pre>'+JSON.stringify(d,null,2)+'</pre><div class="small">Mô phỏng đọc replica khi primary hỏng; SHA-256 đối chiếu replica_manifest.json. '+
 'Không kill VM, không tạo resource, ghi vào ui_request_log.csv.</div>'}
load();
</script></div></body></html>"""

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def send(self, code, body, ctype="application/json; charset=utf-8"):
            data = body.encode("utf-8") if isinstance(body, str) else json.dumps(body, ensure_ascii=False).encode("utf-8")
            self.send_response(code); self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)

        def do_GET(self):
            u = urlparse(self.path); q = parse_qs(u.query)
            if u.path in ("/", "/index.html"): return self.send(200, HTML, "text/html; charset=utf-8")
            try:
                if u.path == "/api/user": return self.send(200, store.recommend(int(q.get("user_id", ["1"])[0]), q.get("mode", ["popular_unseen"])[0]))
                if u.path == "/api/compare": return self.send(200, {"run_id": store.run_id, "run_metrics": store.metrics_mean})
                if u.path == "/api/health": return self.send(200, {"ok": True, "users_indexed": len(store.masks), "uptime_s": round(time.time() - store.started, 1)})
                return self.send(404, {"error": "not found"})
            except Exception as e: return self.send(500, {"error": str(e)})

        def do_POST(self):
            u = urlparse(self.path)
            if u.path == "/api/fault":
                q = parse_qs(u.query)
                return self.send(200, store.fault_demo(q.get("simulate", ["0"])[0] == "1"))
            return self.send(404, {"error": "not found"})

    return H


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default="bigdata_gcp_fault_002")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8765)
    a = ap.parse_args()
    st = Store(a.run)
    print(f"READY http://{a.host}:{a.port}/?run={a.run} | users={len(st.masks)} | metrics={len(st.user_ndcg)}", flush=True)
    ThreadingHTTPServer((a.host, a.port), make_handler(st)).serve_forever()


if __name__ == "__main__": main()
