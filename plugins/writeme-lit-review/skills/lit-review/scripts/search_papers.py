#!/usr/bin/env python3
"""Search scholarly literature via OpenAlex (no API key needed).

Usage:
  search_papers.py "query terms" [--from YEAR] [--to YEAR] [--limit N]
                   [--type article|review|...] [--oa-only] [--out results.csv]
  search_papers.py --doi 10.xxxx/yyyy

Prints a numbered list; with --out also writes a CSV. Only metadata returned
by OpenAlex is shown, so every result is a real, resolvable record.
Standard library only.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.openalex.org/works"
UA = "writeme-lit-review/0.2 (literature review helper)"


def _get(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as exc:
        sys.exit(f"OpenAlex returned HTTP {exc.code} for {url}")
    except urllib.error.URLError as exc:
        sys.exit(f"could not reach OpenAlex ({exc.reason}); use another search tool")


def abstract_from_index(inv: dict | None) -> str:
    if not inv:
        return ""
    positions = [(pos, word) for word, idxs in inv.items() for pos in idxs]
    return " ".join(word for _, word in sorted(positions))


def simplify(work: dict) -> dict:
    authors = [a.get("author", {}).get("display_name", "")
               for a in work.get("authorships", [])]
    loc = work.get("primary_location") or {}
    source = (loc.get("source") or {}).get("display_name", "")
    oa = work.get("open_access") or {}
    best = work.get("best_oa_location") or {}
    doi = (work.get("doi") or "").replace("https://doi.org/", "")
    return {
        "title": work.get("title") or work.get("display_name") or "",
        "authors": "; ".join(a for a in authors if a),
        "year": work.get("publication_year") or "",
        "venue": source,
        "type": work.get("type") or "",
        "doi": doi,
        "cited_by": work.get("cited_by_count", 0),
        "is_oa": oa.get("is_oa", False),
        "oa_pdf": best.get("pdf_url") or oa.get("oa_url") or "",
        "openalex_id": work.get("id", ""),
        "abstract": abstract_from_index(work.get("abstract_inverted_index")),
    }


def search(args) -> list[dict]:
    filters = []
    if args.year_from:
        filters.append(f"from_publication_date:{args.year_from}-01-01")
    if args.year_to:
        filters.append(f"to_publication_date:{args.year_to}-12-31")
    if args.type:
        filters.append(f"type:{args.type}")
    if args.oa_only:
        filters.append("is_oa:true")
    params = {"search": args.query, "per-page": min(args.limit, 200)}
    if filters:
        params["filter"] = ",".join(filters)
    data = _get(f"{API}?{urllib.parse.urlencode(params)}")
    total = data.get("meta", {}).get("count", "?")
    print(f"{total} total hits for {args.query!r}; showing {len(data.get('results', []))}\n")
    return [simplify(w) for w in data.get("results", [])]


def print_results(results: list[dict]):
    for i, r in enumerate(results, 1):
        first = r["authors"].split(";")[0] if r["authors"] else "[?]"
        more = " et al." if r["authors"].count(";") >= 1 else ""
        oa = " [OA PDF]" if r["oa_pdf"] else (" [OA]" if r["is_oa"] else "")
        print(f"{i}. {first}{more} ({r['year'] or '[?]'}). {r['title']}. "
              f"{r['venue'] or '[?]'}. doi:{r['doi'] or '[?]'} | cited {r['cited_by']}{oa}")
        if r["abstract"]:
            ab = r["abstract"]
            print(f"   {ab[:300]}{'…' if len(ab) > 300 else ''}")


def main():
    p = argparse.ArgumentParser(description="Search OpenAlex for papers")
    p.add_argument("query", nargs="?")
    p.add_argument("--doi")
    p.add_argument("--from", dest="year_from", type=int)
    p.add_argument("--to", dest="year_to", type=int)
    p.add_argument("--limit", type=int, default=25)
    p.add_argument("--type", help="OpenAlex work type, e.g. article, review")
    p.add_argument("--oa-only", action="store_true")
    p.add_argument("--out", help="write results to CSV")
    args = p.parse_args()

    if args.doi:
        doi = args.doi.replace("https://doi.org/", "")
        results = [simplify(_get(f"{API}/doi:{urllib.parse.quote(doi)}"))]
    elif args.query:
        results = search(args)
    else:
        p.error("give a query or --doi")

    print_results(results)
    if args.out and results:
        with open(args.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
            w.writeheader()
            w.writerows(results)
        print(f"\nwrote {len(results)} rows to {args.out}")


if __name__ == "__main__":
    main()
