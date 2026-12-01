# Stage 3B: helping the user find papers

The aim is a screened shortlist of real, verifiable papers that the user approves, followed by the full texts.

## 1. Build the search strategy with the user

- Split each research question into concepts (for example *population*, *intervention or phenomenon*, *outcome*).
- For each concept, list synonyms and related terms. Show them to the user and let them add or remove terms.
- Combine them into boolean queries: `("peer feedback" OR "peer review" OR "peer assessment") AND ("writing" OR "composition") AND (university OR "higher education")`
- Confirm the filters: year range, language, document types.
- Record the strategy in `project.md` under **Search log** (the query, the source, the date and the number of hits). Systematic and scoping reviews need this log.

## 2. Search

Primary: `scripts/search_papers.py`, which queries the OpenAlex scholarly index. It needs no API key and returns real metadata.

```bash
python3 $S/search_papers.py "peer feedback writing higher education" --from 2015 --limit 25 --out lit-review/search-results.csv
python3 $S/search_papers.py --doi 10.1234/abcd   # look up one DOI
```

Each result includes its title, authors, year, venue, DOI, citation count, open-access PDF link (if any) and abstract.

If OpenAlex is unreachable, use whatever search tool the environment provides (web search, a connected database tool, or Google Scholar through the browser). Record only papers whose metadata you actually saw in a result, and never fill gaps from memory.

Run 2–4 queries (main query, broader, narrower, framework-specific). Also follow citations: papers that are cited often by the user's existing PDFs, and recent papers that cite the key ones.

## 3. Screen

- Remove duplicates by DOI or title.
- Screen titles and abstracts against the stage 1 scope. Mark each paper **include**, **maybe** or **exclude**, with a one-phrase reason.
- Rank the papers by relevance to the research questions, then by recency and citation count.

## 4. Present the shortlist (gate)

Show a table: `# | Authors (Year) | Title | Venue | Why relevant | OA PDF? | Decision`. Typically show 10–30 papers. Ask the user to approve, remove or add papers.

## 5. Get full texts

- Where there is an open-access link: download it into `lit-review/sources/` if the network allows, and otherwise give the user the link.
- For the rest: list the DOIs and ask the user to download them through their library access and add them to `lit-review/sources/`.
- Papers available only as an abstract can be logged in stage 4 with `full_text_read: abstract-only`. Tell the user this limits how much weight they can carry.

Then return to stage 3A with the collected files.
