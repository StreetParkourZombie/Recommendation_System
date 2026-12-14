import json, pathlib
p = pathlib.Path(r"C:\Users\PC\AppData\Local\Temp\opencode\chatgpt_share.json")
out = pathlib.Path(r"D:\Master Exers\Big Data\Recomendation_System\scratch\chat_share_messages.txt")
data = json.loads(p.read_text(encoding="utf-8"))
mapping = data.get("mapping", {})
rows = []
for mid, node in mapping.items():
    msg = node.get("message") or {}
    author = (msg.get("author") or {}).get("role")
    content = msg.get("content") or {}
    ctype = content.get("content_type")
    parts = content.get("parts") or []
    text = "\n".join(str(x) for x in parts if x)
    if not text.strip():
        text = str(content.get("text") or "")
    if author in ("user", "assistant") and text.strip():
        rows.append((msg.get("create_time") or 0, author, ctype, msg.get("recipient"), text))
rows.sort(key=lambda x: x[0])
with out.open("w", encoding="utf-8") as f:
    f.write(f"TITLE: {data.get('title')}\nCURRENT_NODE: {data.get('current_node')}\nMESSAGES: {len(rows)}\n\n")
    for i, (ts, author, ctype, recipient, text) in enumerate(rows, 1):
        f.write(f"\n===== {i} | {author} | {ctype} | recipient={recipient} | ts={ts} =====\n{text}\n")
print(f"TITLE={data.get('title')} MESSAGES={len(rows)} OUT={out}")
for i, (ts, author, ctype, recipient, text) in enumerate(rows, 1):
    print(f"{i}. {author} {ctype} recipient={recipient} len={len(text)} :: {text[:180].replace(chr(10),' | ')}")

