---
description: Extract findings from PDFs/BibTeX into an evidence matrix, themes and gaps
argument-hint: "[PDF files, folder, or .bib file]"
---

Use the `lit-review` skill, **Synthesize** workflow (load `references/synthesis.md`).

Sources: $ARGUMENTS

If no sources are given, look for PDFs and `.bib`/`.ris` files in the current directory and confirm the list with the user. Produce `evidence-matrix.csv` and `synthesis.md`, then stop and ask whether to proceed to drafting.
