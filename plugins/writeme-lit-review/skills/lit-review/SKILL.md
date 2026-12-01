---
name: lit-review
description: Write, synthesize and critique academic literature reviews. Use when the user wants to draft a literature review (or a related-work / background / state-of-the-art section) from a topic, notes or a set of papers; to extract and synthesize findings from PDFs, BibTeX/RIS files or paper notes into an evidence matrix and themes; or to review and improve an existing literature review draft for coverage, structure, argument and citation accuracy. Triggers include "lit review", "literature review", "related work", "review of the literature", "synthesize these papers", "evidence matrix", "systematic/scoping/narrative review", and requests to critique or tighten a review chapter.
---

# Literature review

This skill supports three workflows. Work out which one the user wants (they may chain them), then load the matching reference file before starting.

| Workflow | Use when the user… | Reference |
|---|---|---|
| **Draft** | wants a new review or section written from a topic, notes, an outline or an evidence matrix | `references/drafting.md` |
| **Synthesize** | supplies PDFs, a `.bib`/`.ris` file or paper notes and wants findings extracted, compared and grouped | `references/synthesis.md` |
| **Review** | supplies an existing draft and wants critique, gap analysis or a revision | `references/reviewing.md` |

A common chain: **Synthesize → Draft → Review**. When the user hands over papers and asks for "a lit review", do the synthesis first and show them the evidence matrix and proposed themes before writing prose.

## Non-negotiable rules

1. **Never invent sources.** Cite only works the user provided, works you have actually read in this session (file, fetched page, search result with verifiable metadata), or works the user explicitly confirms. If you believe a well-known paper is relevant but cannot verify it, list it separately under "Suggested sources to verify" with no in-text citation, and never present it as read.
2. **Never invent findings.** Every claim attributed to a source must be traceable to that source's text. Keep a page or section locator in your notes (the evidence matrix has a column for it) so the user can check.
3. **Keep the numbers as they are.** Copy sample sizes, effect sizes, p-values, dates and quotations exactly. Quote verbatim, or paraphrase and say so. Do not round, "tidy" or combine numbers across studies unless asked, and then show the working.
4. **Flag uncertainty.** If a PDF is unreadable, truncated, scanned without OCR, or missing metadata (year, venue, DOI), say so, and mark that field `[?]` rather than guessing.
5. **Synthesis, not summary.** A review compares, contrasts and connects studies by theme, method or finding. Avoid paragraph-per-paper annotated bibliographies unless the user asks for one.

## Citation style

There is no default style. Before writing any citations:

1. If the user named a style, use it.
2. Otherwise infer it from what they provided: an existing draft's in-text citations, a `.bib`/`.csl` file, or a target journal or university whose guide you can identify. State what you inferred in one line ("Using APA 7, matching your draft.").
3. If nothing settles it, **ask** and offer the common choices: APA 7, Harvard, Chicago author-date, MLA 9, IEEE, Vancouver, or LaTeX `\cite{key}` with a BibTeX file.

Formatting rules for each style are in `references/citation-styles.md`. When the user works in LaTeX or supplied a `.bib`, prefer `\cite{key}` with their existing keys and produce reference entries as BibTeX.

## Before writing: scope questions

Ask only what you cannot infer, and batch the questions into one message:

- Purpose and audience: thesis chapter, journal article, grant background, coursework, or the related-work section of a paper
- Review type: narrative, integrative, scoping, systematic (if systematic, note PRISMA reporting expectations)
- Research question(s) or central argument the review must support
- Target length and structure constraints (word limit, required headings)
- Citation style (see above)
- Time window, disciplines, or inclusion/exclusion criteria

## Reading PDFs

Use `scripts/extract_pdf_text.py` to turn PDFs into text with page markers, so findings can carry page locators:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/lit-review/scripts/extract_pdf_text.py" paper1.pdf paper2.pdf --out extracted/
```

The script uses `pdftotext` when it is installed and falls back to `pypdf`. If it reports little or no text for a file, the PDF is probably scanned: tell the user and ask for an OCR'd copy instead of guessing its content. If `${CLAUDE_PLUGIN_ROOT}` is unset (for example when the skill is installed outside a plugin), use the script path next to this file.

## Output conventions

- Write deliverables to files (Markdown by default, LaTeX if the user works in LaTeX, `.docx` only if asked), not only into chat.
- Save the evidence matrix as `evidence-matrix.csv` (template: `assets/evidence-matrix-template.csv`) so the user can open it in a spreadsheet.
- End each deliverable with a short **Notes for the author** list: unverified items, `[?]` fields, judgement calls you made, and the gaps you found.
