---
name: lit-review
description: Guided, step-by-step literature review writer. Interviews the user about their research project, then citation style, theoretical framework and whether they need help finding articles; collects or searches for papers; reads each paper one by one and records structured notes in an Excel evidence matrix; and once every paper is logged, writes the literature review from those notes. Use when the user wants to write a literature review, related-work, background or theoretical-framework chapter, wants help finding or reading papers for a review, or wants to resume a review project. Triggers include "lit review", "literature review", "related work", "review of the literature", "help me find papers", "read these papers and take notes", "evidence matrix".
---

# Guided literature review

The skill works in **six stages, in order**. Each stage ends at a **gate**. At a gate, stop, show the user what you have, and wait for their answer before starting the next stage. Never skip ahead to writing because the user supplied files early. Collect the setup answers first.

```
1 Project → 2 Setup → 3 Sources → 4 Read & log (one paper at a time) → 5 Plan → 6 Write
```

## Asking questions

- Use the structured question tool if one is available (for example `AskUserQuestion`). Otherwise ask in a short numbered list.
- Ask one stage's questions at a time. Never put all the questions in one message.
- If the user already answered something earlier in the conversation, or it is in `project.md`, don't ask again. Confirm it in one line instead.
- When the user says "you decide", pick a sensible option, say what you picked, and carry on.

## Project folder and resuming

Keep all state in a folder called `lit-review/` in the working directory (or a path the user chooses):

```
lit-review/
  project.md              # answers from stages 1–2, kept up to date
  sources/                # the user's PDFs (or wherever they already are)
  extracted/              # text extracted from each PDF, with page markers
  evidence-matrix.xlsx    # one row per paper + notes (the working memory)
  outline.md              # stage 5
  literature-review.md    # stage 6 (or .tex / .docx if requested)
```

**At the start of every invocation**, check for `lit-review/project.md`. If it exists, read it and the matrix summary (`matrix.py summary`), tell the user which stage they reached, and offer to continue from there.

Helper scripts are in `scripts/` next to this file. In Claude Code, use `${CLAUDE_PLUGIN_ROOT}/skills/lit-review/scripts/`. Call that path `$S` below.

---

## Stage 1: Research project

Ask about:

1. **Topic and working title** of the research project
2. **Research question(s)** or aim. If these are still vague, help sharpen them into 1–3 answerable questions.
3. **Discipline/field**, and **what the review is for**: thesis/dissertation chapter, journal article, related-work section, grant proposal, or coursework
4. **Target length** (words) and any **required structure** or headings
5. **Scope limits**: years, geography, population, languages, study types

**Gate:** write `lit-review/project.md` using the template in `assets/project-template.md`, show a 3–5 line summary, and confirm it with the user.

## Stage 2: Setup

Ask about:

1. **Citation style.** There is no default. Offer APA 7, Harvard, Chicago author-date, MLA 9, IEEE, Vancouver, or LaTeX/BibTeX `\cite{}`. If the user's institution or journal dictates the style, use theirs.
2. **Theoretical or conceptual framework.** Ask whether they have one (for example Self-Determination Theory, TAM or Activity Theory) and which constructs matter. If they don't have one, offer to suggest 2–3 candidates once papers are read. Never assign one silently.
3. **Review type**: narrative (the default), integrative, scoping, or systematic. For systematic or scoping reviews, note that the search strategy and PRISMA-style counts must be recorded.
4. **Help with articles.** Which applies:
   - **A.** "I have all my papers": go to stage 3A
   - **B.** "I have some, help me find more": stage 3B, then 3A
   - **C.** "I need help finding papers": stage 3B, then 3A

**Gate:** update `project.md` and confirm.

## Stage 3: Sources

### 3A: Collect files

Ask the user for their papers: uploaded PDFs, a folder path, a Zotero/Mendeley export (`.bib`/`.ris`), or DOIs. Then:

- Make an inventory (`file → author, year, title`). Flag duplicates, files that can't be read, and `.bib` entries that have no PDF.
- Run `python3 $S/extract_pdf_text.py <pdfs> --out lit-review/extracted/`. Tell the user about any files marked `LOWTEXT` (probably scanned): ask for an OCR'd copy, or skip the file.
- Create the matrix: `python3 $S/matrix.py init lit-review/evidence-matrix.xlsx --project lit-review/project.md`

**Gate:** show the inventory (N papers ready, any problems) and ask whether to start reading.

### 3B: Search for papers

Follow `references/searching.md`. In short: agree on search terms with the user, search with `scripts/search_papers.py` (OpenAlex, real metadata only) or web search, screen the results against the scope from stage 1, and present a shortlist table for the user to approve. Then get the full texts: open-access links where available, otherwise ask the user to download them through their library. Then continue with 3A.

## Stage 4: Read and log, one paper at a time

For **each paper in turn**, follow `references/reading-papers.md`:

1. Read its extracted text (the whole paper; for long papers read in chunks, and never stop at the abstract).
2. Fill in one matrix row: bibliographic details, aim, method, sample, findings with page locators, limitations, how it relates to the **framework from stage 2**, how it relates to each **research question**, quotations worth using, and your notes.
3. Write the row immediately: `python3 $S/matrix.py add lit-review/evidence-matrix.xlsx --json row.json`
4. Post one progress line: `✓ 3/12 Smith (2021): RCT, N=240, supports RQ1; tension with Lee (2019)`

Do **not** ask for confirmation after every paper. Just carry on to the next one. Stop early only if a file is unreadable or clearly out of scope; if so, ask whether to skip it (it is logged with `status = excluded` and a reason).

The Excel file is the memory of the review. After a paper is logged, rely on its row, not on the full text, so the context doesn't fill up. If the conversation gets long or is resumed, carry on from `matrix.py summary`.

**Gate:** once every paper is logged, give a short reading report: papers logged and excluded, and the main patterns you noticed. Then send the Excel file to the user.

## Stage 5: Plan

Working **only from the matrix** (`matrix.py dump`):

- Assign each paper to themes, and fill the `themes` column with `matrix.py update`.
- Group the papers into 3–7 themes that answer the research questions and connect to the framework. For each theme, note the papers that support, contradict or qualify it.
- Identify gaps: population, method, conflicting results, theory, or out-of-date evidence.
- Write `outline.md`: the section headings, the claim each section makes, the papers each section uses, and a word budget per section.

**Gate:** show the outline. Writing starts only after the user approves it or adjusts it.

## Stage 6: Write

Follow `references/drafting.md` (structure, synthesis-style paragraphs) and `references/citation-styles.md` for the chosen style. Then run the self-check in `references/reviewing.md` on your own draft, fix what it finds, and deliver:

- `literature-review.md` (or `.tex` / `.docx` on request)
- a reference list containing exactly the works cited
- **Notes for the author**: items still marked `[?]`, judgement calls, and suggested next readings (unverified works clearly labelled as such)

The user can also bring an existing draft for critique at any time. In that case use `references/reviewing.md` directly (the `/lit-critique` command).

---

## Rules that apply throughout

1. **Never invent sources.** Cite only papers that are in the matrix. Anything else stays a suggestion and is labelled unverified.
2. **Never invent findings.** Every claim about a paper must be traceable to its matrix row and that row's page locator.
3. **Copy numbers exactly.** Sample sizes, effect sizes, p-values and quotations are copied as they appear, never rounded or merged.
4. **Mark gaps.** Use `[?]` for missing or uncertain metadata; never guess a year, venue or DOI.
5. **Synthesize, don't summarize.** The written review is organized by theme or claim, not paper by paper.
