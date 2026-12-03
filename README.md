# DAC Authors Atlas

**Open the atlas: https://zebozebo702.github.io/DAC_atlas/**

A map of the people of **DAC (the ACM/IEEE Design Automation Conference)**, since 2025 also called
the Chips to Systems Conference: the oldest and largest conference on electronic design automation,
held every year since 1964.

- Every circle is a person who wrote a paper at DAC.
- A line joins two people who wrote a paper together. A thicker line means more joint papers.
- People linked by a chain of co-authors (a co-author of a co-author, and so on) form a *group*.
  The colours show the largest groups.

Click a circle to see the person's DAC papers and co-authors.
Type a name or a word of a title in the search box.

## What is inside

The atlas has the papers of DAC 2020 (57th) to DAC 2026 (63rd).
The exact numbers of the current build are in [`data/stats.json`](data/stats.json).

## Where the data come from

- **Papers and authors**: from **Crossref** (https://www.crossref.org), the registry of DOIs. The
  publishers of the proceedings (IEEE or ACM, depending on the year) list there every paper with its
  authors, and often the author's ORCID. `tools/import_crossref.py` turns it into one text file per
  year in [`data/programs/`](data/programs/). Records with no authors (committees, the chairs'
  message, awards, table of contents) are left out.
- **Dates and places** of the conferences: the DAC conference archive (https://dac.com/conference-archive)
  for 2001-2026, and the Wikipedia page of DAC for the places of 1983-2000.
  They are in [`data/workshops.yaml`](data/workshops.yaml).

## How a person is found

A person is found by the name, as in every conference atlas: spellings of one name are joined only
when there is exactly one way to do it. When one name belongs to two or more different ORCIDs
(for example "Wei Zhang"), the papers that carry an ORCID keep these namesakes apart.
The ORCIDs are listed at the end of [`data/people.yaml`](data/people.yaml); a fix (one person split
in two, or two people joined) is a line in the same file.

## Not in yet

- DAC 1964-2019.
- Keynotes, panels, special sessions and session chairs (Crossref lists the papers only).
- Affiliations.

## One of several conference atlases

This atlas is built with the same tools and the same data format as the other conference atlases
(for example the [IWLS Authors Atlas](https://github.com/ZeboZebo702/IWLS_ATLAS)). Every build also writes
[`docs/exchange.json`](docs/exchange.json) in the shared format described in
[`CONFERENCE-ATLAS.md`](CONFERENCE-ATLAS.md), so that a combined atlas can follow one person
across conferences.

## Files

| File | What it is |
|---|---|
| `data/atlas.yaml` | settings of this atlas: name, links, texts of the page |
| `data/programs/dac<year>.txt` | the papers of one conference ([format](data/programs/README.md)) |
| `data/workshops.yaml` | number, year, dates and place of every DAC |
| `data/people.yaml` | fixes, and the ORCIDs of the people |
| `data/authors.csv` | one line per person: name, papers, co-authors, group |
| `data/papers.csv` | one line per paper |
| `data/layout.json` | positions of the circles (kept between builds) |
| `docs/index.html`, `docs/atlas.js` | the web page (served by GitHub Pages) |
| `docs/exchange.json` | all data in the shared format of the conference atlases |
| `tools/` | the scripts below |

## Building it again

```
pip install -r requirements.txt
python3 tools/import_crossref.py crossref-dac.tsv 2020 2021 2022 2023 2024 2025 2026   # the papers, from a Crossref export
python3 tools/check_atlas.py           # are the data files correct?
python3 tools/build_atlas.py           # build docs/atlas.js, docs/exchange.json, data/*.csv, data/stats.json
python3 tools/build_atlas.py --layout  # the same, with new positions for everyone
```

The page uses [vis-network](https://visjs.github.io/vis-network/) for the drawing.

## Visit counter

The page counts visits with [GoatCounter](https://www.goatcounter.com/). It sets no cookies and
stores no personal data: only the page, the site a visitor came from, the country, the browser
and the screen size.
