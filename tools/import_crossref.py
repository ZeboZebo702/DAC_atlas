"""Write the DAC programme files from Crossref (only this atlas has this tool).

DAC has hundreds of papers a year, so the papers are not copied by hand: they come from Crossref
(https://www.crossref.org), the registry of DOIs, where the publishers (IEEE or ACM,
depending on the year) list every paper of the proceedings with its authors, and often the author's ORCID
(an id that a researcher registers for themselves at https://orcid.org).

Input: a text file with one line per Crossref record, fields separated by a TAB:
    year, doi, type, title, authors, pages
where authors are "Name#ORCID" joined by ";" (ORCID may be empty). It is made with the Crossref API:
    https://api.crossref.org/works?filter=container-title:<title of the proceedings>&rows=1000

Run:  python3 tools/import_crossref.py crossref-dac.tsv 2020 2021 2022 2023 2024 2025 2026
It writes data/programs/dac<year>.txt for the years named, and the ORCIDs at the end of
data/people.yaml (after the line "# ORCIDs, written by tools/import_crossref.py").

How a person is written:
- as printed by the publisher; a nickname in brackets is left out ("Hai (Helen) Li" -> "Hai Li");
- when one name belongs to two or more different ORCIDs ("Wei Zhang"), every paper that carries an
  ORCID writes the person with it: "Wei Zhang {Wei Zhang Orcid<letters>}" (digits 0-9 -> a-j,
  "X" -> x, "-" -> y), so these namesakes stay different circles. Papers without an ORCID keep the
  plain name, and the build joins spellings as in every conference atlas.
Not papers, and left out: records with no authors (committees, chairs' message, awards, table of contents).
"""
import collections
import html
import pathlib
import re
import sys

from atlas_lib import DATA, PROGRAMS, fold, name_key, title_key

MARK = "# ORCIDs, written by tools/import_crossref.py (do not edit by hand below this line)"
SOURCE = {2020: "2020 57th ACM/IEEE Design Automation Conference (DAC)",
          2021: "2021 58th ACM/IEEE Design Automation Conference (DAC)",
          2022: "Proceedings of the 59th ACM/IEEE Design Automation Conference",
          2023: "2023 60th ACM/IEEE Design Automation Conference (DAC)",
          2024: "Proceedings of the 61st ACM/IEEE Design Automation Conference",
          2025: "2025 62nd ACM/IEEE Design Automation Conference (DAC)",
          2026: "Proceedings of the 63rd ACM/IEEE Design Automation Conference"}


def code(orcid):
    out = []
    for c in orcid.lower():
        out.append("abcdefghij"[int(c)] if c.isdigit() else ("x" if c == "x" else "y"))
    return "Orcid" + "".join(out)


def clean_name(name):
    name = html.unescape(name)
    name = re.sub(r"\s*\([^)]*\)\s*", " ", name)          # "Hai (Helen) Li" -> "Hai Li"
    return re.sub(r"\s+", " ", name).strip(" ,")


def clean_title(t):
    t = html.unescape(t).strip().replace("|", "/")
    t = re.sub(r"<[^>]+>", "", t)                          # Crossref titles may carry <i>, <sub> ...
    t = re.sub(r"\s+", " ", t)
    if t.endswith(".") and not t.endswith(".."):
        t = t[:-1]
    if t[:1] in "@#":
        t = "​" + t     # a title may not start like a command or a comment
    return t


def first_page(pages):
    m = re.match(r"\d+", pages or "")
    return int(m.group()) if m else 0


def main():
    src = pathlib.Path(sys.argv[1])
    years = {int(y) for y in sys.argv[2:]}
    records = []
    for line in src.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        f = line.split("\t")
        if len(f) != 6:
            raise SystemExit(f"bad line: {line[:80]}")
        year, doi, typ, title, authors, pages = f
        people = []
        for a in authors.split(";"):
            if a:
                name, _, orcid = a.rpartition("#")
                name = clean_name(name)
                if fold(name):
                    people.append((name, orcid.strip().upper()))
        records.append((int(year), doi, clean_title(title), people, pages))
    # ORCIDs of every folded name (all years): a name with two or more ORCIDs is several people
    orcids = collections.defaultdict(set)
    for year, doi, title, people, pages in records:
        for name, orcid in people:
            if orcid:
                orcids[name_key(name)].add(orcid)

    rows = collections.defaultdict(list)
    skipped = collections.Counter()
    orcid_of = {}                                  # person id in the atlas -> ORCID
    for year, doi, title, people, pages in records:
        if year not in years:
            continue
        if not people or not title:
            skipped[year] += 1
            continue
        shown = []
        for name, orcid in people:
            key = name_key(name)
            if orcid and len(orcids[key]) > 1:
                full = f"{name} {code(orcid)}"
                shown.append(f"{name} {{{full}}}")
                orcid_of[name_key(full)] = orcid
            else:
                shown.append(name)
                if orcid:
                    orcid_of[key] = orcid
        art = int(re.sub(r"\D", "", doi.rsplit(".", 1)[-1]) or 0)
        rows[year].append((art, first_page(pages), title, shown))
    for year in sorted(rows):
        lines = [f"# DAC {year}",
                 f"# source: https://api.crossref.org/works?filter=container-title:{SOURCE[year].replace(' ', '+')}"
                 f" (Crossref, fetched 2026-12-03)",
                 "# All papers of the proceedings as the publisher lists them in Crossref, in the order of their DOIs.",
                 "# GAP: no sessions, session chairs, keynotes or panels yet (Crossref lists the papers only).",
                 f"# Left out: {skipped[year]} records with no authors (committees, chairs' message, awards, table of contents)."]
        seen, body = set(), []
        for art, page, title, people in sorted(rows[year]):
            tk = title_key(title)
            if tk in seen:
                lines.append(f"# Crossref lists this paper twice, kept once: {title}")
                continue
            seen.add(tk)
            body.append(f"{title} | {'; '.join(people)}")
        lines += body
        (PROGRAMS / f"dac{year}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"dac{year}.txt: {len(body)} papers ({skipped[year]} records left out)")
    # ORCIDs of the people in the programme files
    path = DATA / "people.yaml"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    head = text.split(MARK)[0].rstrip() + "\n\n"
    old = {}
    for m in re.finditer(r"- \{id: (name:[a-z0-9-]+), orcid: \"([^\"]+)\"\}", text.split(MARK)[1] if MARK in text else ""):
        old[m.group(1)] = m.group(2)
    old.update(orcid_of)
    used = set()
    for p in PROGRAMS.glob("dac*.txt"):
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or "|" not in line:
                continue
            for person in line.split("|", 1)[1].split(";"):
                m = re.search(r"\{([^}]+)\}", person)
                used.add(name_key(m.group(1) if m else person.strip()))
    body = [f"  - {{id: {k}, orcid: \"{old[k]}\"}}" for k in sorted(used) if k in old]
    if "info:" not in head:
        head += "info:\n"
    path.write_text(head + MARK + "\n" + "\n".join(body) + "\n", encoding="utf-8")
    print(f"people.yaml: {len(body)} ORCIDs")


if __name__ == "__main__":
    main()
