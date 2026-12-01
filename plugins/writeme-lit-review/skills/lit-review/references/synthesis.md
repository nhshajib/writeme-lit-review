# Synthesize: from papers to evidence matrix and themes

Goal: turn the user's sources into a structured, checkable evidence base and a proposed thematic structure, before any prose is written.

## 1. Inventory the sources

- List every file or entry provided: PDFs, `.bib`/`.ris` entries, DOIs, notes.
- Extract PDF text with `scripts/extract_pdf_text.py` (page markers let you cite locators).
- Match PDFs to bibliography entries where both exist. Report any PDF with no entry, any entry with no PDF, and any duplicates.
- For entries with no full text, work only from what is available (the abstract or the user's notes) and set `full_text_read` to `no`.

## 2. Extract each study into the evidence matrix

Use the columns in `assets/evidence-matrix-template.csv`. One row per source. For each row:

| Column | What to record |
|---|---|
| `id` | Citation key (reuse BibTeX keys when given; else `AuthorYear` with a, b, … suffixes) |
| `citation` | Authors, year, title, venue, DOI as found in the source, with `[?]` for anything missing |
| `type` | empirical-quantitative, empirical-qualitative, mixed, review, theoretical, methods, other |
| `aim_rq` | The study's stated aim or research question |
| `context_sample` | Population, setting, country, N, dataset |
| `method` | Design, data collection, analysis |
| `key_findings` | 1–3 main findings, with numbers copied exactly |
| `limitations` | As stated by the authors, plus any obvious ones you note (prefix yours with "Reviewer:") |
| `themes` | Theme tags (filled in during step 3) |
| `locator` | Page or section for each finding, e.g. `p.7; §4.2` |
| `full_text_read` | yes / abstract-only / notes-only |
| `notes` | Anything else, including doubts about the extraction |

Extract from what the source says, not from what you expect it to say. If the paper has no clear finding about something, leave the cell empty.

## 3. Build themes

- Start with open coding: tag each finding with short descriptive labels.
- Cluster the labels into 3–7 candidate themes that answer the user's research question. Name each theme as a claim or tension, e.g. "Gains fade after 6 months", not simply "Outcomes".
- For each theme, list supporting, contradicting and qualifying studies. Agreement, disagreement and the reasons for disagreement (method, sample, context, era) are the substance of a review.
- Mark methodological patterns that matter: dominant designs, small samples, single-country evidence, outdated data.

## 4. Identify gaps

Look for gaps of these kinds, and tie each one to specific rows of the matrix:

- **Population/context**: groups or settings that have not been studied
- **Methodological**: e.g. no longitudinal or causal designs, no validated measures
- **Empirical**: conflicting results that no study has resolved
- **Theoretical**: findings that no framework explains
- **Temporal**: evidence older than changes in the field

## 5. Deliver and check in

Produce:

1. `evidence-matrix.csv`
2. `synthesis.md` containing a source inventory (with problems flagged), each theme with its supporting and contradicting studies and a one-paragraph synthesis, the gaps, and a proposed outline for the review
3. Notes for the author

Then **stop and ask** whether the themes and outline fit before you draft the full review, unless the user already asked for the whole pipeline in one go.
