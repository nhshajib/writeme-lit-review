# Review: critiquing and improving a draft

Used in two ways: as the self-check at the end of stage 6, and on its own when the user brings an existing draft (`/lit-critique`). For a self-check, run passes 1–3 and fix the issues directly rather than writing a report.

Goal: give the author a prioritized, actionable critique and, if asked, a revised version. Do not rewrite the author's argument into a different one.

## 1. Clarify the ask

Do they want critique only, critique plus suggested edits, or a full revision? What stage is the draft at, what is the venue, and what is the deadline? Use the default if they don't say: critique plus suggested edits for the top issues.

## 2. Read the draft in three passes

**Pass 1: architecture**
- Is there a clear review question or argument, stated early?
- Is the organizing principle (thematic, methodological, chronological) coherent and signposted?
- Does each section make a claim about the literature, or does it only summarize?
- Do the gaps follow from the evidence presented, and do they lead to the author's study?

**Pass 2: evidence and citations**
- Annotated-bibliography patterns: runs of "Author (year) found…" paragraphs.
- Claims with no citation, or with a citation that does not seem to support the claim. If the user supplied the sources, check against them and quote the relevant passage.
- Over-claiming: causal language from correlational designs, generalizing from one context.
- Coverage: missing counter-evidence, over-reliance on a few sources or authors, recency. Only name specific missing works if you can verify they exist (see the rules in `SKILL.md`). Otherwise describe the kind of source that is missing.
- Citation hygiene: mismatches between the in-text citations and the reference list, inconsistent style, missing DOIs, wrong years.

**Pass 3: prose**
- Paragraph topic sentences, transitions and hedging calibrated to the evidence
- Register and tense consistency, and discipline conventions
- Concision: repetition, throat-clearing, long quotations that should be paraphrased

## 3. Report

Structure the critique as:

1. **Overall assessment**: 2–4 sentences on what works and the single most important fix.
2. **Priority issues**: at most 5, ordered by impact. For each, give the location (section or paragraph), the problem, why it matters, and a concrete fix (with a rewritten example where useful).
3. **Citation audit table**: `in-text citation | in reference list? | supports claim? | issue`.
4. **Line-level suggestions**: grouped by section, as tracked-change style `~~old~~ → new` or a quoted before/after.
5. **Notes for the author**: anything you could not verify.

## 4. Revising (if asked)

- Keep the author's argument, sources and voice. Mark substantive changes in a change log at the end.
- Never add citations the author did not provide unless they are verified, and list any you added.
- Deliver the revision as a new file (e.g. `draft-revised.md`), leaving the original untouched.
