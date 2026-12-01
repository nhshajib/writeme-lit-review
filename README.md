# WriteMe Lit Review

**A Claude assistant that helps you write a literature review, step by step.**

### 🌐 [Visit the website →](https://nhshajib.github.io/writeme-lit-review/)

Tell it about your research. It asks a few questions, reads your papers one at a time, keeps its notes in an Excel sheet, and then writes the review from those notes in your citation style.

It never makes up papers or findings. Everything it writes can be traced back to a paper you gave it, down to the page number.

---

## Contents

- [What it does](#what-it-does)
- [Before you start](#before-you-start)
- [Install](#install)
- [Quick start](#quick-start)
- [User guide](#user-guide)
- [What you get](#what-you-get)
- [Tips](#tips)
- [FAQ](#faq)
- [Troubleshooting](#troubleshooting)

---

## What it does

| Step | What happens | Your part |
|---|---|---|
| 1. Your project | Asks for your topic, research questions, field, purpose and word count | Answer a few questions |
| 2. Setup | Asks for your citation style and theoretical framework, and whether you need help finding papers | Pick from the options |
| 3. Papers | Takes your PDFs, or searches for papers and gives you a shortlist | Upload PDFs or approve the shortlist |
| 4. Reading | Reads each paper and saves notes to `evidence-matrix.xlsx` | Nothing, just wait |
| 5. Plan | Groups the papers into themes and gaps and proposes an outline | Approve or change the outline |
| 6. Writing | Writes the review and the reference list, then checks its own work | Read and edit |

It stops after each step so you stay in control.

---

## Before you start

You need:

- **Claude Code**, in the terminal, the desktop app or VS Code ([get it here](https://claude.com/claude-code)). Alternatively, a **claude.ai** account with Skills turned on (see [Option B](#option-b-claudeai)).
- **Python 3.9 or newer**, which most computers already have.
- Two small Python packages, installed with one command:

  ```bash
  pip install openpyxl pypdf
  ```

- **Your papers as PDFs**, or just a topic if you want help finding papers.

---

## Install

### Option A: Claude Code (recommended)

Open Claude Code and type these two commands, one at a time:

```
/plugin marketplace add nhshajib/writeme-lit-review
```

```
/plugin install writeme-lit-review@writeme-lit-review
```

Restart Claude Code. That's it.

**To update later:**

```
/plugin marketplace update writeme-lit-review
```

### Option B: claude.ai

1. Download this repository: green **Code** button → **Download ZIP**.
2. Unzip it, open `plugins/writeme-lit-review/skills/`, and zip the `lit-review` folder on its own.
3. On claude.ai, go to **Settings → Capabilities**, make sure **Code execution** is on, then upload `lit-review.zip` under **Skills**.

---

## Quick start

1. Make a folder for your review and put your PDFs in it:

   ```
   my-review/
     paper1.pdf
     paper2.pdf
     ...
   ```

2. Open Claude Code in that folder.
3. Type:

   > Help me write a literature review.

4. Answer the questions. When it asks for papers, say *"the PDFs are in this folder"*.

---

## User guide

### Step 1: Tell it about your project

It asks about:

- your **topic** and working title
- your **research questions** (if they're still rough, it helps you tighten them)
- your **field** and what the review is **for** (thesis chapter, journal article, assignment and so on)
- the **length** you need, and any required headings
- **limits** such as years, countries or study types

> **Tip:** the more specific your research questions are, the better the review will be.

### Step 2: Setup

It asks about:

- **Citation style**: APA 7, Harvard, Chicago, MLA, IEEE, Vancouver, or LaTeX/BibTeX
- **Theoretical framework**: tell it yours, or ask it to suggest some after it has read the papers
- **Review type**: narrative (most common), integrative, scoping or systematic
- **Help finding papers**:
  - *I have all my papers*
  - *I have some, help me find more*
  - *I need help finding papers*

### Step 3: Papers

**If you have papers:** point it to your PDFs. A Zotero or Mendeley export (`.bib` or `.ris`) also works. It lists the papers and tells you about any it can't read.

**If you need papers:** it suggests search terms for you to edit, searches the free [OpenAlex](https://openalex.org) database, and shows a shortlist with a reason for each paper. You choose which ones to keep. It downloads the free PDFs it can find and tells you which ones to get through your library.

### Step 4: Reading (the long part)

It reads each paper in full and writes a row in `evidence-matrix.xlsx`:

| Column | Example |
|---|---|
| Reference | Smith, J. (2021). *Title*. Journal, 12(3), 45–67 |
| Aim, method, sample | RCT, 240 university students, UK |
| Key findings | Revision quality improved, d = 0.42 [p. 9] |
| Limitations | Single university; no long-term follow-up |
| Link to your framework | Supports the "autonomy" construct |
| Relevance to your research questions | RQ1: direct evidence |
| Key quotes | "…" [p. 12] |
| Reading notes | Contradicts Lee (2019) on… |

It posts a short progress line for each paper:

```
✓ 3/12  Smith (2021): RCT, N=240, supports RQ1
```

Open the Excel file at any time to check its work.

### Step 5: Outline

Once every paper is read, it suggests themes, points out gaps in the research, and writes an outline. **Nothing gets written until you approve it.**

### Step 6: Writing

It writes the review in your style and length. Each section compares papers with each other rather than summarising them one by one. At the end it lists anything you should double-check.

### Already have a draft?

Type `/lit-critique my-draft.md` to get feedback on structure, argument and citations. Add `revise` to get an edited copy; your original is never changed.

---

## What you get

Everything is saved in a `lit-review/` folder:

```
lit-review/
  project.md             your answers from steps 1 and 2
  evidence-matrix.xlsx   notes on every paper
  outline.md             the approved outline
  literature-review.md   the finished review
```

Want Word or LaTeX instead? Just ask: *"give me this as a Word document"*.

---

## Tips

- **Stopped halfway?** Open Claude Code in the same folder and say *"continue my literature review"*. It picks up where it left off.
- **Scanned PDFs** (photos of pages) can't be read. Run them through OCR first, for example with Adobe Acrobat's "Recognize Text".
- **Lots of papers?** Around 10–40 works best in one go. For more, do it in batches.
- **Check the Excel file** before approving the outline. Fixing a row there is easier than fixing a paragraph later.

---

## FAQ

**Will it make up references?**
No. It only cites papers in your Excel sheet. If it thinks you are missing an important paper, it labels it *"suggested, not verified"* and never cites it.

**Can I use it for a systematic review?**
Yes. Choose "systematic" in step 2. It keeps a search log and records why each paper was excluded, which you need for a PRISMA diagram. You are still responsible for following your field's systematic review protocol.

**Is my work private?**
Your files stay on your computer, except for what Claude reads during the conversation. Paper searches send only your search terms to OpenAlex.

**Is it allowed for my thesis or assignment?**
Check your university's AI policy. Treat the output as a draft you check, rewrite and take responsibility for.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `openpyxl is required` | Run `pip install openpyxl` |
| A PDF is marked **LOWTEXT** | The PDF is scanned. Run OCR on it, or skip it |
| Paper search fails | Your network may block `api.openalex.org`. Ask Claude to use web search instead, or add the papers yourself |
| The skill doesn't start | Restart Claude Code after installing, or start it directly with `/writeme-lit-review:lit-review` |

Found a bug or have an idea? [Open an issue](https://github.com/nhshajib/writeme-lit-review/issues).

---

<details>
<summary><b>For developers</b></summary>

```
.claude-plugin/marketplace.json          marketplace listing
plugins/writeme-lit-review/
  .claude-plugin/plugin.json             plugin manifest
  commands/lit-critique.md               /lit-critique command
  skills/lit-review/
    SKILL.md                             the 6-step workflow and rules
    references/                          searching, reading, drafting, reviewing, citation styles
    scripts/extract_pdf_text.py          PDF → text with page markers
    scripts/matrix.py                    create and update evidence-matrix.xlsx
    scripts/search_papers.py             OpenAlex search (no API key)
    assets/project-template.md
```

The website lives in `docs/` (served by GitHub Pages). After changing the skill, rebuild the claude.ai download:

```bash
cd plugins/writeme-lit-review/skills && rm -f ../../../docs/lit-review.zip && zip -qr ../../../docs/lit-review.zip lit-review -x '*/__pycache__/*'
```

Validate after changes:

```bash
claude plugin validate .
claude plugin validate plugins/writeme-lit-review
```

</details>

## License

MIT
