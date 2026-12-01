# Draft: writing the review

## Inputs

Write from `project.md` (research questions, framework, style, length), the approved `outline.md`, and the evidence matrix (`matrix.py dump`). Cite only papers that are in the matrix. If a section needs support that the matrix lacks, insert a placeholder like `[CITE: evidence that X]` and list it in the Notes for the author. Never fill a placeholder from memory.

If the user chose a theoretical framework, use it as the lens: introduce it early, and in each theme show how the evidence supports, extends or challenges its constructs.

## Choose an organizing structure

Choose the structure that best serves the research question, and say why in one line:

- **Thematic** (the default): sections are themes or claims, and studies are discussed wherever they bear on them.
- **Methodological**: when the debate centres on how the phenomenon is studied.
- **Chronological**: only when how the field developed over time is the point.
- **Theoretical/framework**: when competing models are the organizing tension.

## Standard skeleton

Adapt it to the venue. A related-work section in a CS paper is shorter and ends by positioning the paper's contribution. A thesis chapter is longer and ends with the research questions.

1. **Introduction**: scope, why it matters, the review question, how the literature was gathered (search strategy and inclusion criteria, essential for systematic and scoping reviews), and a roadmap.
2. **Body sections**, one per theme, each with:
   - a topic sentence that makes a claim about the literature
   - the evidence: studies grouped by agreement, with specifics (design, sample, effect) where they carry weight
   - tension: contradicting or qualifying studies, and why they might differ
   - a so-what sentence that connects the theme to the review question
3. **Synthesis/discussion**: patterns across themes and the overall state of the evidence, including its strength and quality.
4. **Gaps and directions**: concrete gaps tied to evidence, leading to the user's study or research questions if there is one.
5. **Conclusion**.
6. **References**, in the chosen style, containing only works cited in the text.

## Paragraph-level craft

- Lead with the idea, not the author: "Peer feedback improved revision quality in three classroom trials (Lee, 2019; Ortiz & Wu, 2021; Ng, 2022), but…" rather than "Lee (2019) found…. Ortiz and Wu (2021) found…".
- Use reporting verbs that are accurate: *found, reported, argued, proposed, suggested, demonstrated* each say something different about how strong a claim is. Write "demonstrated" only when the design supports it.
- Match hedging to the evidence: one small study *suggests*; a consistent body of evidence *indicates*.
- Make comparisons explicit: *in contrast*, *consistent with*, *extending*, *unlike … which used …*.
- Keep the author's voice and the discipline's conventions. If the user supplied their own prose, match its register, tense and person.

## Self-check before delivering

- [ ] Every in-text citation appears in the reference list, and every reference entry is cited.
- [ ] Every attributed claim is traceable to the matrix or source (spot-check the locators).
- [ ] Every number matches its source exactly.
- [ ] No paragraph is a single-study summary unless that study is pivotal.
- [ ] Every theme has a so-what, and the gaps lead to the review question.
- [ ] The word count is within the target.
- [ ] Notes for the author are included (placeholders, `[?]` fields, judgement calls).
