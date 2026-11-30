from pathlib import Path
import json, re, urllib.request, time

outdir = Path(r"D:\Master Exers\Big Data\Recomendation_System\scratch")
ids = [
    ("daniil", "10.1145/3637066"),
    ("yalcin", "10.1016/j.ipm.2022.103100"),
]
for name, doi in ids:
    req = urllib.request.Request(
        "https://api.openalex.org/works/https://doi.org/" + doi,
        headers={"User-Agent": "research-check/1.0 (mailto:test@example.com)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode("utf-8"))
        keep = {
            "id": data.get("id"),
            "doi": data.get("doi"),
            "title": data.get("title"),
            "publication_year": data.get("publication_year"),
            "publication_date": data.get("publication_date"),
            "type": data.get("type"),
            "cited_by_count": data.get("cited_by_count"),
            "primary_location": data.get("primary_location"),
            "authorships": [
                {"author": a.get("author", {}).get("display_name"), "institutions": [i.get("display_name") for i in a.get("institutions", [])]}
                for a in data.get("authorships", [])
            ],
        }
        (outdir / f"metadata_{name}.json").write_text(json.dumps(keep, indent=2, ensure_ascii=False), encoding="utf-8")
        print(name, "OK", keep["title"], keep["publication_date"], [a["author"] for a in keep["authorships"]])
    except Exception as e:
        print(name, "ERR", repr(e))
    time.sleep(1)

