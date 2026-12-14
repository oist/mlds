# OIST Machine Learning and Data Science Unit — website

Source of the MLDS Unit website, migrated from the WordPress site at <https://oist.mlds.jp/>.
It is a [Jekyll](https://jekyllrb.com/) site built and deployed by GitHub Pages
(see `.github/workflows/pages.yml`). Every push to `main` rebuilds the site.

## Updating the site

| What | Where | How |
|---|---|---|
| News | `_posts/` | Add `YYYY-MM-DD-short-title.md` (copy an existing post). |
| Members | `_data/members.yml` | Add or edit an entry; put the photo (square, ~480px) in `assets/img/members/`. |
| Interns, visitors, alumni | `_data/alumni.yml` | Add a line `- { name: ..., note: "...", url: "..." }`. |
| Publications | `_bibliography/papers.bib` | Add a BibTeX entry. The list is regenerated on every build. |
| About / Join us / Contact | `index.html`, `join-us.md`, `contact.md` | Edit the text directly. |
| Menu | `_config.yml` → `navigation` | |
| Bold names in publications | `_config.yml` → `highlight_authors` | Must match the author name as written in the .bib. |

A news post looks like this:

```markdown
---
title: "Two papers accepted by NeurIPS 2026!"
date: 2026-09-25 10:00:00 +0900
categories: [Accepted papers]   # or Intern, Member, Workshop
---
Text in Markdown. **Bold**, *italic*, [links](https://example.com), lists, ...
```

### Publications

`scripts/bib2json.py` converts `_bibliography/papers.bib` into `_data/publications.json`
(no extra Python packages needed). The deploy workflow runs it automatically; run it
yourself before a local preview and commit the JSON as well:

```sh
python3 scripts/bib2json.py
```

Entries are shown newest year first, and within a year in the order of the .bib file.
`url` (or `doi`) becomes the title link. Long venue names get a short badge label;
add one to `SHORT_VENUES` in the script if the automatic acronym looks odd.

## Local preview

```sh
bundle install                 # first time only (Ruby 3.x recommended)
python3 scripts/bib2json.py
bundle exec jekyll serve --baseurl ""
# open http://localhost:4000/
```

## Publishing and the domain

1. In the repository on GitHub: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
2. The site is then served at `https://oist.github.io/mlds/`.
3. To serve it at a custom domain (e.g. `oist.mlds.jp`) instead:
   set the domain in **Settings → Pages → Custom domain**, point the DNS record
   (CNAME to `oist.github.io`) at GitHub, and in `_config.yml` set
   `url: "https://oist.mlds.jp"` and `baseurl: ""`.

Old WordPress URLs are preserved: posts keep `/:year/:month/:day/:slug/`, and the
pages keep `/members/`, `/publication/`, `/join-us/` and `/contact/`.
