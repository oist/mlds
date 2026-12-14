#!/usr/bin/env python3
"""Convert _bibliography/papers.bib into _data/publications.json for Jekyll.

No third-party packages are needed. Run from the repository root:

    python3 scripts/bib2json.py

Optional field `projects = {jepa, distributed-optimization}` links an entry to
the project pages in _projects/ (use the page's file name without .md).

The GitHub Actions workflow runs this before every build, so editing the
.bib file is enough; committing the regenerated JSON keeps local previews
in sync.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIB = ROOT / "_bibliography" / "papers.bib"
OUT = ROOT / "_data" / "publications.json"

ACCENTS = {
    '"': {"a": "ä", "o": "ö", "u": "ü", "e": "ë", "i": "ï", "A": "Ä", "O": "Ö", "U": "Ü"},
    "'": {"a": "á", "e": "é", "i": "í", "o": "ó", "u": "ú", "c": "ć", "n": "ń", "s": "ś", "z": "ź",
          "A": "Á", "E": "É", "I": "Í", "O": "Ó", "U": "Ú", "S": "Ś"},
    "`": {"a": "à", "e": "è", "i": "ì", "o": "ò", "u": "ù", "E": "È"},
    "^": {"a": "â", "e": "ê", "i": "î", "o": "ô", "u": "û"},
    "~": {"a": "ã", "n": "ñ", "o": "õ", "N": "Ñ"},
    "c": {"c": "ç", "C": "Ç", "s": "ş", "S": "Ş"},
    "v": {"c": "č", "s": "š", "z": "ž", "r": "ř", "e": "ě", "C": "Č", "S": "Š", "Z": "Ž"},
    "u": {"g": "ğ", "a": "ă"},
    "H": {"o": "ő", "u": "ű"},
}
COMMANDS = {r"\o": "ø", r"\O": "Ø", r"\ss": "ß", r"\ae": "æ", r"\l": "ł", r"\L": "Ł",
            r"\i": "ı", r"\&": "&", r"\%": "%", r"\_": "_", r"\$": "$", r"\#": "#"}


# Short labels for the venue badge. Anything not listed falls back to an acronym.
SHORT_VENUES = {
    "Transactions on Machine Learning Research": "TMLR",
    "Scandinavian Journal of Statistics": "Scand. J. Stat.",
    "IEEE Transactions on Neural Networks and Learning Systems": "IEEE TNNLS",
    "IEEE Transactions on Knowledge and Data Engineering": "IEEE TKDE",
    "IEEE Trans. Knowl. Data Eng.": "IEEE TKDE",
    "IEEE Transactions on Signal and Information Processing over Networks": "IEEE TSIPN",
    "Computer Methods and Programs in Biomedicine": "CMPB",
    "ACM Trans. Knowl. Discov. Data": "ACM TKDD",
    "ACM Trans. Web": "ACM TWEB",
    "Knowledge-Based Systems": "KBS",
    "Neural Comput.": "Neural Comput.",
    "ICML HiLD workshop": "ICML Workshop",
    "NeurIPS Workshop on Tackling Climate Change with Machine Learning": "NeurIPS Workshop",
}


def short_venue(venue: str) -> str:
    if "arxiv" in venue.lower():
        return "arXiv"
    if venue in SHORT_VENUES:
        return SHORT_VENUES[venue]
    if len(venue) <= 16:
        return venue
    words = [w for w in re.split(r"[\s-]+", venue) if w[:1].isupper()]
    return "".join(w[0] for w in words) or venue[:16]


def delatex(s: str) -> str:
    """Turn the LaTeX found in typical BibTeX into plain Unicode text."""
    def accent(m):
        table = ACCENTS.get(m.group(1), {})
        return table.get(m.group(2), m.group(2))

    # \"{u}, \"u, {\"u}, {\'{e}}, \c{c}, \v{s} ...
    s = re.sub(r"\\([\"'`^~])\s*\{?\\?([A-Za-z])\}?", accent, s)
    s = re.sub(r"\\([cvuH])\s*\{\\?([A-Za-z])\}", accent, s)
    s = re.sub(r"\\([cvuH]) ([A-Za-z])", accent, s)
    for k, v in COMMANDS.items():
        s = re.sub(re.escape(k) + r"(?![A-Za-z])\s?", v, s)
    s = s.replace("--", "–").replace("{-}", "-")
    s = s.replace("{", "").replace("}", "")
    s = s.replace("~", " ")
    return re.sub(r"\s+", " ", s).strip()


def read_value(text: str, i: int):
    """Read a braced, quoted or bare value starting at text[i]; return (value, next_index)."""
    while text[i].isspace():
        i += 1
    if text[i] == "{":
        depth, j = 0, i
        while True:
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
                if depth == 0:
                    return text[i + 1:j], j + 1
            j += 1
    if text[i] == '"':
        j = i + 1
        while text[j] != '"' or text[j - 1] == "\\":
            j += 1
        return text[i + 1:j], j + 1
    m = re.match(r"[^,}\s]+", text[i:])
    return m.group(0), i + m.end()


def parse(text: str):
    entries = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        kind, key = m.group(1).lower(), m.group(2)
        if kind in ("comment", "string", "preamble"):
            continue
        fields, i = {}, m.end()
        while True:
            fm = re.compile(r"\s*,?\s*([A-Za-z_-]+)\s*=\s*").match(text, i)
            if not fm:
                break
            value, i = read_value(text, fm.end())
            fields[fm.group(1).lower()] = value
        entries.append((kind, key, fields))
    return entries


def authors(raw: str):
    names = []
    for a in re.split(r"\s+and\s+", raw.replace("\n", " ")):
        a = delatex(a)
        if not a:
            continue
        if "," in a:  # "Last, First" -> "First Last"
            last, first = [p.strip() for p in a.split(",", 1)]
            a = f"{first} {last}".strip()
        names.append(a)
    return names


def main():
    entries = parse(BIB.read_text(encoding="utf-8"))
    pubs = []
    for order, (kind, key, f) in enumerate(entries):
        venue = f.get("booktitle") or f.get("journal") or f.get("howpublished") or f.get("publisher") or ""
        doi = delatex(f.get("doi", ""))
        url = delatex(f.get("url", "")) or (f"https://doi.org/{doi}" if doi else "")
        details = []
        if f.get("volume"):
            details.append(f"vol. {delatex(f['volume'])}")
        if f.get("number"):
            details.append(f"no. {delatex(f['number'])}")
        if f.get("pages"):
            details.append(f"pp. {delatex(f['pages'])}")
        pubs.append({
            "key": key,
            "type": ("preprint" if kind in ("misc", "unpublished") or "arxiv" in venue.lower()
                     else "journal" if kind == "article" else "conference"),
            "title": delatex(f.get("title", "")).rstrip("."),
            "authors": authors(f.get("author", "")),
            "venue": delatex(venue),
            "venue_short": short_venue(delatex(venue)),
            "details": ", ".join(details),
            "note": delatex(f.get("note", "")),
            "year": int(re.sub(r"\D", "", f.get("year", "0")) or 0),
            "url": url,
            "projects": [t.strip() for t in re.split(r"[,;]", f.get("projects", "")) if t.strip()],
            "order": order,
        })
    # newest first; within a year keep the order of the .bib file
    pubs.sort(key=lambda p: (-p["year"], p["order"]))
    for p in pubs:
        del p["order"]
    OUT.write_text(json.dumps(pubs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {len(pubs)} publications to {OUT.relative_to(ROOT)}", file=sys.stderr)


if __name__ == "__main__":
    main()
