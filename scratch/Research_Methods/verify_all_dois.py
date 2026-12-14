from pathlib import Path
import json, time, urllib.request, urllib.error

DOIS = [
    ("01", "10.1145/3569930"),
    ("02", "10.1145/3637066"),
    ("03", "10.1145/3705328.3748164"),
    ("04", "10.1145/3773078.3831818"),
    ("05", "10.1145/3564284"),
    ("06", "10.1007/s11257-024-09406-0"),
    ("07", "10.1145/3705328.3748035"),
    ("08", "10.1145/3618107"),
    ("09", "10.1145/3460231.3478848"),
    ("10", "10.1145/3383313.3418479"),
]
out = Path("scratch/verify_all_dois.json")
records = []
for num, doi in DOIS:
    rec = {"num": num, "doi": doi}
    for api, url in [
        ("crossref", "https://api.crossref.org/works/" + doi),
        ("openalex", "https://api.openalex.org/works/https://doi.org/" + doi),
        ("s2", "https://api.semanticscholar.org/graph/v1/paper/DOI:" + doi + "?fields=title,authors,year,venue,journal,publicationTypes,externalIds,url"),
    ]:
        req = urllib.request.Request(url, headers={"User-Agent": "research-check/1.0 (mailto:test@example.com)"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.loads(r.read().decode("utf-8"))
            if api == "crossref":
                m = data["message"]
                rec[api] = {
                    "title": (m.get("title") or [None])[0],
                    "authors": [f"{a.get('given','')} {a.get('family','')}".strip() for a in m.get("author", [])],
                    "container": (m.get("container-title") or [None])[0],
                    "volume": m.get("volume"), "issue": m.get("issue"), "page": m.get("page"),
                    "article": m.get("article-number"),
                    "published": m.get("published", {}).get("date-parts", [[None]])[0][0],
                    "publisher": m.get("publisher"),
                }
            elif api == "openalex":
                loc = data.get("primary_location") or {}
                src = loc.get("source") or {}
                rec[api] = {
                    "title": data.get("title"), "year": data.get("publication_year"),
                    "date": data.get("publication_date"), "type": data.get("type"),
                    "source": src.get("display_name"), "issn_l": src.get("issn_l"),
                    "is_core": src.get("is_core"), "listed_in": src.get("listed_in"),
                    "host": src.get("host_organization_name"),
                    "biblio": data.get("biblio"),
                }
            else:
                rec[api] = data
        except Exception as e:
            rec[api] = {"error": repr(e)}
        time.sleep(0.4)
    records.append(rec)
    cr = rec.get("crossref", {})
    oa = rec.get("openalex", {})
    print(num, doi, "::", cr.get("container"), cr.get("volume"), cr.get("issue"), cr.get("published"), "::", oa.get("source"), oa.get("is_core"), oa.get("listed_in"))
out.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
print("saved", out)

