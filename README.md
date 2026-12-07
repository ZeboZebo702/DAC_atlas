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

The atlas has the papers of all 63 DAC conferences, from DAC 1964 (1st) to DAC 2026 (63rd).
The exact numbers of the current build are in [`data/stats.json`](data/stats.json).

## Where the data come from

- **Papers and authors**: from **dblp**, the computer science bibliography (https://dblp.org/db/conf/dac/):
  every paper of the proceedings with its authors, read from the dblp XML dump (https://dblp.org/xml/).
  `tools/import_dblp.py` turns it into one text file per year in [`data/programs/`](data/programs/).
  Panels and keynotes are marked as such and counted apart from the papers; records with no authors are left out.
- **Papers that dblp misses**: every year that Crossref (the DOI registry of the ACM and IEEE proceedings)
  holds was compared with dblp, title by title. Five papers (1984, 1988, 2015, and Late Breaking Results of 2023
  and 2026), nine panels of 1997 and three keynotes (1981, 2000) are missing in dblp and are added from
  Crossref: they are listed in [`data/additions.tsv`](data/additions.tsv). Crossref has no records for
  DAC 1973-1975 and 1977.
- **Dates and places** of the conferences: the dblp records of the proceedings for 1964-2000, and the
  DAC conference archive (https://dac.com/conference-archive) for 2001-2026.
  They are in [`data/workshops.yaml`](data/workshops.yaml).

## How a person is found

dblp gives every author an id of their own and keeps people with the same name apart
("Gang Li 0001", "Gang Li 0015"). The atlas follows dblp exactly: one dblp person is one circle,
and the circle links to the person's dblp page. If dblp is wrong (one person split in two, or two
people joined), the fix is a line in [`data/people.yaml`](data/people.yaml). Even better, tell dblp,
so that every user of dblp gets the fix.

## Not in yet

- Session chairs, and most keynotes (dblp lists the papers only).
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
| `data/additions.tsv` | papers, panels and keynotes that dblp misses, added from Crossref |
| `data/people.yaml` | fixes to dblp, and the dblp id of every person |
| `data/authors.csv` | one line per person: name, papers, co-authors, group |
| `data/papers.csv` | one line per paper |
| `data/layout.json` | positions of the circles (kept between builds) |
| `docs/index.html`, `docs/atlas.js` | the web page (served by GitHub Pages) |
| `docs/exchange.json` | all data in the shared format of the conference atlases |
| `tools/` | the scripts below |

## Building it again

```
pip install -r requirements.txt
python3 tools/import_dblp.py dblp-dac.tsv 1964 1965 ... 2026   # the papers, from a dblp export
python3 tools/check_atlas.py           # are the data files correct?
python3 tools/build_atlas.py           # build docs/atlas.js, docs/exchange.json, data/*.csv, data/stats.json
python3 tools/build_atlas.py --layout  # the same, with new positions for everyone
```

The page uses [vis-network](https://visjs.github.io/vis-network/) for the drawing.

## Visit counter

The page counts visits with [GoatCounter](https://www.goatcounter.com/). It sets no cookies and
stores no personal data: only the page, the site a visitor came from, the country, the browser
and the screen size.
