from pathlib import Path
import re
from pypdf import PdfReader
root = Path(r"D:\Master Exers\Big Data\Recomendation_System\docs\References\Papers")
for f in sorted(root.glob("*.pdf")):
    try:
        r = PdfReader(str(f))
        parts=[]
        for p in r.pages:
            try:
                parts.append(p.extract_text() or "")
            except Exception as e:
                parts.append(f"[PAGE_ERR {type(e).__name__}]")
        txt = " ".join(parts)
        hits=set()
        for pat in [r'https?://[^\s)\]},;]+', r'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+']:
            for m in re.findall(pat, txt, re.I):
                hits.add(m.rstrip('.,;'))
        keys=['dataset','movielens','amazon','yelp','library-thing','last.fm','lastfm','citeulike','book-crossing','netflix','github','zenodo','code is available','source code','our code','implementation']
        ctx=[]
        flat=re.sub(r'\s+',' ',txt)
        for k in keys:
            for m in re.finditer(re.escape(k), flat, re.I):
                a=max(0,m.start()-160); b=min(len(flat),m.end()+220)
                ctx.append(flat[a:b])
                if len(ctx)>=18: break
            if len(ctx)>=18: break
        print("\n=== "+f.name+" pages "+str(len(r.pages))+" ===")
        for h in sorted(hits): print("URL "+h)
        seen=set()
        for c in ctx:
            if c not in seen:
                seen.add(c); print("CTX "+c)
    except Exception as e:
        print("\n=== "+f.name+" ERROR "+type(e).__name__+": "+str(e)+" ===")

