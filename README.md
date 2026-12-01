# writeme-lit-review

A Claude Code plugin (and plugin marketplace) that walks you through a literature review step by step:

1. **Project**: your topic, research questions, purpose, length and scope.
2. **Setup**: citation style, theoretical framework, review type, and whether you need help finding articles.
3. **Sources**: upload your PDFs, or let it search OpenAlex and build a shortlist for you to approve.
4. **Read & log**: it reads each paper one by one and records structured notes (findings with page numbers, method, sample, link to your framework and research questions, quotes, reading notes) in `evidence-matrix.xlsx`.
5. **Plan**: once every paper is logged, it groups them into themes and gaps and proposes an outline for you to approve.
6. **Write**: it writes the review from the Excel notes in your citation style, then checks its own draft.

It stops after each step for your input. All progress is saved in a `lit-review/` folder, so you can resume later. The skill never invents sources or findings: it cites only papers that are in your matrix, and marks anything uncertain with `[?]`.

## Install (Claude Code)

```
/plugin marketplace add nhshajib/writeme-lit-review
/plugin install writeme-lit-review@writeme-lit-review
```

## Use

Just ask, e.g. *"help me write a literature review"*. You can also start it directly with `/writeme-lit-review:lit-review`. To resume, ask again in the same folder.

To critique an existing draft: `/lit-critique chapter2.md` (add `revise` for a full revision).

## Use the skill on claude.ai

Zip the `plugins/writeme-lit-review/skills/lit-review` folder and upload it under **Settings → Capabilities → Skills**.

## Layout

```
.claude-plugin/marketplace.json          # marketplace listing
plugins/writeme-lit-review/
  .claude-plugin/plugin.json             # plugin manifest
  commands/lit-critique.md               # critique an existing draft
  skills/lit-review/
    SKILL.md                             # the 6-stage guided workflow + rules
    references/                          # searching, reading-papers, drafting, reviewing, citation styles
    scripts/extract_pdf_text.py          # PDF → text with page markers
    scripts/matrix.py                    # create/update evidence-matrix.xlsx
    scripts/search_papers.py             # OpenAlex search (no API key)
    assets/project-template.md
```

## Requirements

Python 3.9+, plus `pip install openpyxl pypdf` (or `pdftotext` from poppler-utils instead of pypdf). Searching needs network access to `api.openalex.org`.
