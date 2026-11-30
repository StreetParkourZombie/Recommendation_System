from pathlib import Path

p = Path(r"D:\Master Exers\Big Data\Recomendation_System\docs\Project\Plans\Research\Others\TEMP.md")
data = p.read_bytes()
data = data.replace(b"\r\r\n", b"\r\n")
data = data.replace(" giữ nguyên.\r\r\n".encode("utf-8"), " giữ nguyên.\r\n".encode("utf-8"))
p.write_bytes(data)
print("normalized", p)
