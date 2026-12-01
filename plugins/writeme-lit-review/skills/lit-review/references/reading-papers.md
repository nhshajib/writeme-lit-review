# Stage 4: reading a paper and logging it

Work through the papers one at a time, in inventory order (or the order the user prefers).

## Reading

- Open `lit-review/extracted/<file>.txt`. Read the whole thing: the introduction for the aim, the method, the results, the discussion and the limitations. Papers over about 30 pages can be read in chunks by page markers.
- Skim the reference list only to note works that appear often (these may be candidates for the user to add later).
- Note the page (`=== Page N ===`) for every finding you record.

## The row to log

Write a JSON object with these keys (any key may be left empty; use `[?]` for metadata that is unknown). Save it to a temp file, or pipe it to `matrix.py add --json -`.

| Key | What to record |
|---|---|
| `id` | Citation key: reuse the BibTeX key if there is one, else `Smith2021` (add a/b for duplicates) |
| `file` | Source filename |
| `authors` | As printed: `Smith, J. A.; Lee, K.` |
| `year` | |
| `title` | |
| `venue` | Journal, conference or publisher |
| `volume_issue_pages` | e.g. `12(3), 45–67` |
| `doi` | Only if printed in the paper or bib entry. Never construct one. |
| `type` | empirical-quantitative, empirical-qualitative, mixed-methods, systematic-review, review, theoretical, methods, other |
| `aim_rq` | The paper's stated aim or research questions |
| `context_sample` | Country, setting, population, N, dataset |
| `method` | Design, instruments, analysis |
| `key_findings` | 1–4 findings, numbers copied exactly, each with a locator: `Peer feedback improved revision scores (d = 0.42) [p.9]` |
| `limitations` | As stated by the authors. Add your own with the prefix `Reviewer:` |
| `framework_link` | How the paper uses, supports, challenges or ignores the theoretical framework from `project.md` |
| `rq_relevance` | One line per research question: `RQ1: direct evidence…; RQ2: n/a` |
| `key_quotes` | 0–3 short verbatim quotations with page numbers, worth using in the review |
| `themes` | Leave empty (filled in stage 5) |
| `relevance` | high / medium / low for this review |
| `status` | `included`, or `excluded` with a reason in `notes` |
| `full_text_read` | yes / abstract-only |
| `notes` | Your reading notes: what this paper adds, how it connects to or conflicts with papers already logged, and doubts about your extraction. 3–8 sentences. |

## Quality bar for each row

- Every finding has a page locator.
- Every number matches the PDF.
- `notes` compares the paper to earlier rows ("contradicts Lee2019 on…; same instrument as Ng2022"). These cross-links are what make stage 5 possible.
- If you could only read part of the paper (corrupt pages or images), set `full_text_read` and say which part in `notes`.

## Excluding a paper

If a paper falls outside the scope from stage 1 (wrong population, a non-research piece, or a duplicate), still log it with `status: excluded` and a reason in `notes`. This keeps the inclusion decisions transparent, and gives the counts needed for a PRISMA flow in systematic reviews.
