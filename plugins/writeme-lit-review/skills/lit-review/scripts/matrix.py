#!/usr/bin/env python3
"""Manage the literature review evidence matrix (Excel).

Subcommands:
  init    XLSX [--project project.md]   create the workbook (refuses to overwrite)
  add     XLSX --json FILE|-            add one paper row (JSON object); replaces
                                        an existing row with the same id
  update  XLSX --id ID --set key=value [--set ...]   edit fields of a row
  summary XLSX                          progress: counts, logged ids
  dump    XLSX [--fields a,b,...] [--all]   print included rows as compact text

Requires: openpyxl (pip install openpyxl).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Alignment, Font, PatternFill
except ImportError:
    sys.exit("openpyxl is required: pip install openpyxl")

SHEET = "Evidence Matrix"
PROJECT_SHEET = "Project"

# (key, header label, column width)
COLUMNS = [
    ("id", "ID", 14),
    ("file", "File", 22),
    ("authors", "Authors", 28),
    ("year", "Year", 7),
    ("title", "Title", 40),
    ("venue", "Venue", 24),
    ("volume_issue_pages", "Vol(Issue), Pages", 16),
    ("doi", "DOI", 24),
    ("type", "Study type", 18),
    ("aim_rq", "Aim / RQ", 40),
    ("context_sample", "Context & sample", 30),
    ("method", "Method", 34),
    ("key_findings", "Key findings [page]", 60),
    ("limitations", "Limitations", 40),
    ("framework_link", "Link to framework", 40),
    ("rq_relevance", "Relevance to RQs", 40),
    ("key_quotes", "Key quotes [page]", 50),
    ("themes", "Themes", 24),
    ("relevance", "Relevance", 10),
    ("status", "Status", 11),
    ("full_text_read", "Full text read", 12),
    ("notes", "Reading notes", 70),
]
KEYS = [k for k, _, _ in COLUMNS]
HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
WRAP = Alignment(wrap_text=True, vertical="top")


def _letter(i: int) -> str:
    from openpyxl.utils import get_column_letter
    return get_column_letter(i)


def _to_cell(value):
    if value is None:
        return ""
    if isinstance(value, (list, tuple)):
        return "\n".join(str(v) for v in value)
    if isinstance(value, dict):
        return "\n".join(f"{k}: {v}" for k, v in value.items())
    return value


def _load(path: Path):
    if not path.exists():
        sys.exit(f"{path} not found; run `matrix.py init {path}` first")
    wb = load_workbook(path)
    if SHEET not in wb.sheetnames:
        sys.exit(f"{path} has no '{SHEET}' sheet")
    return wb, wb[SHEET]


def _rows(ws):
    """Yield (row_number, dict) for each data row."""
    for r in range(2, ws.max_row + 1):
        values = [ws.cell(row=r, column=c).value for c in range(1, len(KEYS) + 1)]
        if all(v in (None, "") for v in values):
            continue
        yield r, dict(zip(KEYS, ["" if v is None else v for v in values]))


def _write_row(ws, r: int, data: dict):
    for c, key in enumerate(KEYS, 1):
        cell = ws.cell(row=r, column=c, value=_to_cell(data.get(key, "")))
        cell.alignment = WRAP


def cmd_init(args):
    path = Path(args.xlsx)
    if path.exists():
        sys.exit(f"{path} already exists; not overwriting")
    path.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = SHEET
    for c, (_, label, width) in enumerate(COLUMNS, 1):
        cell = ws.cell(row=1, column=c, value=label)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[_letter(c)].width = width
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = f"A1:{_letter(len(COLUMNS))}1"

    ps = wb.create_sheet(PROJECT_SHEET)
    ps.column_dimensions["A"].width = 120
    if args.project and Path(args.project).exists():
        for i, line in enumerate(Path(args.project).read_text(encoding="utf-8").splitlines(), 1):
            ps.cell(row=i, column=1, value=line)
    wb.save(path)
    print(f"created {path}")


def cmd_add(args):
    path = Path(args.xlsx)
    raw = sys.stdin.read() if args.json == "-" else Path(args.json).read_text(encoding="utf-8")
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        sys.exit(f"invalid JSON: {exc}")
    if not isinstance(data, dict) or not data.get("id"):
        sys.exit("JSON must be an object with a non-empty 'id'")
    unknown = sorted(set(data) - set(KEYS))
    if unknown:
        print(f"warning: ignoring unknown keys {unknown}", file=sys.stderr)
    data.setdefault("status", "included")

    wb, ws = _load(path)
    target = None
    for r, row in _rows(ws):
        if str(row["id"]) == str(data["id"]):
            target = r
            break
    action = "replaced" if target else "added"
    if target is None:
        target = ws.max_row + 1
    _write_row(ws, target, data)
    wb.save(path)
    total = sum(1 for _ in _rows(ws))
    print(f"{action} {data['id']} (row {target}); {total} papers logged")


def cmd_update(args):
    wb, ws = _load(Path(args.xlsx))
    changes = {}
    for item in args.set:
        if "=" not in item:
            sys.exit(f"--set expects key=value, got {item!r}")
        k, v = item.split("=", 1)
        if k not in KEYS:
            sys.exit(f"unknown field {k!r}; valid: {', '.join(KEYS)}")
        changes[k] = v
    for r, row in _rows(ws):
        if str(row["id"]) == args.id:
            row.update(changes)
            _write_row(ws, r, row)
            wb.save(args.xlsx)
            print(f"updated {args.id}: {', '.join(changes)}")
            return
    sys.exit(f"id {args.id!r} not found")


def cmd_summary(args):
    _, ws = _load(Path(args.xlsx))
    rows = [row for _, row in _rows(ws)]
    inc = [r for r in rows if str(r["status"]).lower() != "excluded"]
    exc = [r for r in rows if str(r["status"]).lower() == "excluded"]
    partial = [r for r in rows if str(r["full_text_read"]).lower() not in ("", "yes")]
    themed = [r for r in inc if str(r["themes"]).strip()]
    print(f"papers logged: {len(rows)}  included: {len(inc)}  excluded: {len(exc)}")
    print(f"not full text: {len(partial)}  with themes assigned: {len(themed)}/{len(inc)}")
    for r in rows:
        print(f"  - {r['id']} | {r['file']} | {r['status']}")


def cmd_dump(args):
    _, ws = _load(Path(args.xlsx))
    fields = args.fields.split(",") if args.fields else [
        "authors", "year", "type", "context_sample", "key_findings",
        "framework_link", "rq_relevance", "themes", "notes"]
    bad = [f for f in fields if f not in KEYS]
    if bad:
        sys.exit(f"unknown fields {bad}")
    for _, row in _rows(ws):
        if not args.all and str(row["status"]).lower() == "excluded":
            continue
        print(f"## {row['id']}")
        for f in fields:
            val = str(row[f]).strip()
            if val:
                print(f"{f}: {val}")
        print()


def main():
    p = argparse.ArgumentParser(description="Literature review evidence matrix (Excel)")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("init"); s.add_argument("xlsx"); s.add_argument("--project")
    s.set_defaults(func=cmd_init)
    s = sub.add_parser("add"); s.add_argument("xlsx"); s.add_argument("--json", required=True)
    s.set_defaults(func=cmd_add)
    s = sub.add_parser("update"); s.add_argument("xlsx"); s.add_argument("--id", required=True)
    s.add_argument("--set", action="append", required=True)
    s.set_defaults(func=cmd_update)
    s = sub.add_parser("summary"); s.add_argument("xlsx"); s.set_defaults(func=cmd_summary)
    s = sub.add_parser("dump"); s.add_argument("xlsx"); s.add_argument("--fields")
    s.add_argument("--all", action="store_true"); s.set_defaults(func=cmd_dump)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
