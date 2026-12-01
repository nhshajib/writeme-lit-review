# Citation style quick reference

Load this file only after a style has been chosen. When a target journal or university has its own guide, its guide overrides these rules. When unsure about an edge case, follow the official manual and tell the author.

## APA 7 (author-date)

- In text: `(Smith, 2020)`, `(Smith & Lee, 2020)`, `(Smith et al., 2020)` for three or more authors; narrative form `Smith (2020)`. Use `p. 12` for quotes. Order multiple citations alphabetically, separated by `;`.
- Journal article: `Smith, J. A., & Lee, K. (2020). Title in sentence case. *Journal Name in Title Case*, *12*(3), 45–67. https://doi.org/xx`
- Book: `Smith, J. A. (2020). *Title in sentence case* (2nd ed.). Publisher.`
- Reference list alphabetical by first author, with hanging indent.

## Harvard (generic author-date)

- In text: `(Smith 2020)` or `(Smith 2020, p. 12)`; `Smith and Lee (2020)`; `et al.` for 3+ (some variants: 4+).
- Article: `Smith, J.A. and Lee, K. (2020) 'Title', *Journal Name*, 12(3), pp. 45–67. doi:xx.`
- Variants differ between institutions. Ask for the institution's guide if precision matters.

## Chicago 17 author-date

- In text: `(Smith 2020, 12)`; `(Smith and Lee 2020)`; `et al.` for 4+.
- Article: `Smith, John A., and Kim Lee. 2020. "Title in Title Case." *Journal Name* 12 (3): 45–67. https://doi.org/xx.`

## MLA 9

- In text: `(Smith 12)`; `(Smith and Lee 12)`; `(Smith et al. 12)` for 3+.
- Works Cited: `Smith, John A., and Kim Lee. "Title in Title Case." *Journal Name*, vol. 12, no. 3, 2020, pp. 45–67, https://doi.org/xx.`

## IEEE (numbered)

- In text: `[1]`, `[1], [3]`, `[2]–[5]`, numbered in order of first appearance.
- Article: `[1] J. A. Smith and K. Lee, "Title in sentence case," *Abbrev. J. Name*, vol. 12, no. 3, pp. 45–67, 2020, doi: xx.`
- Conference: `[2] J. A. Smith, "Title," in *Proc. Conf. Abbrev.*, City, Country, 2020, pp. 1–8.`

## Vancouver (numbered, biomedical)

- In text: superscript or bracketed numbers in order of first appearance.
- Article: `1. Smith JA, Lee K. Title in sentence case. J Abbrev. 2020;12(3):45-67. doi:xx`
- List up to 6 authors, then `et al.`

## LaTeX / BibTeX

- Use `\cite{key}`, `\citet{key}` or `\citep{key}` (natbib), or `\parencite`/`\textcite` (biblatex), matching what the author's preamble already uses.
- Reuse the author's existing keys. New entries go in BibTeX form, with fields copied from the source, and `note = {[?] verify}` for any field you could not confirm.

## Universal checks

- Every in-text citation has a matching reference entry, and the reverse.
- Years, author spellings and title wording match the source.
- Include DOIs when the source shows one. Never construct a DOI.
