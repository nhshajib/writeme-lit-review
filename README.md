# writeme-lit-review

A Claude Code plugin (and plugin marketplace) for academic literature reviews:

- **Draft**: write a literature review or related-work section from a topic, notes, papers or an evidence matrix.
- **Synthesize**: extract findings from your PDFs or BibTeX into an evidence matrix, themes and gaps.
- **Review**: critique an existing draft for structure, argument, coverage and citation accuracy, and optionally revise it.

The skill never invents sources or findings. It cites only material you provide or that it has verified, and marks anything uncertain with `[?]`. It asks which citation style to use, unless it can infer one from your draft or `.bib` file.

## Install (Claude Code)

```
/plugin marketplace add nhshajib/writeme-lit-review
/plugin install writeme-lit-review@writeme-lit-review
```

## Use

The skill triggers automatically on requests like "write a lit review on…" or "synthesize these papers". You can also call it directly:

| Command | Purpose |
|---|---|
| `/lit-synthesize papers/*.pdf refs.bib` | Build `evidence-matrix.csv` and `synthesis.md` |
| `/lit-draft "peer feedback in L2 writing"` | Draft the review |
| `/lit-critique chapter2.md` | Critique a draft (add `revise` for a full revision) |

## Use the skill on claude.ai

Zip the `plugins/writeme-lit-review/skills/lit-review` folder and upload it under **Settings → Capabilities → Skills**.

## Layout

```
.claude-plugin/marketplace.json          # marketplace listing
plugins/writeme-lit-review/
  .claude-plugin/plugin.json             # plugin manifest
  commands/                              # /lit-draft, /lit-synthesize, /lit-critique
  skills/lit-review/
    SKILL.md                             # entry point: workflow routing + rules
    references/                          # drafting, synthesis, reviewing, citation styles
    scripts/extract_pdf_text.py          # PDF → text with page markers
    assets/evidence-matrix-template.csv
```

## Requirements

`scripts/extract_pdf_text.py` needs Python 3.9+ and either `pdftotext` (poppler-utils) or `pip install pypdf`.
