# OIST Machine Learning and Data Science Unit — website

Source of the MLDS Unit website, migrated from the WordPress site at <https://oist.mlds.jp/>.
It is a [Jekyll](https://jekyllrb.com/) site built and deployed by GitHub Pages
(see `.github/workflows/pages.yml`). Every push to `main` rebuilds the site.

## Updating the site

| What | Where | How |
|---|---|---|
| News | `_posts/` (English) and `ja/_posts/` (Japanese) | Add `YYYY-MM-DD-short-title.md` to both folders, with the **same file name** (copy an existing post). |
| Members | `_data/members.yml` | Add or edit an entry; put the photo (square, ~480px) in `assets/img/members/`. |
| Interns, visitors, alumni | `_data/alumni.yml` | Add a line `- { name: ..., note: "...", url: "..." }`. |
| Publications | `_bibliography/papers.bib` | Add a BibTeX entry. The list is regenerated on every build. |
| Projects | `_projects/` | One Markdown file per project (copy an existing one). `order` sets the position, `status: Current focus` adds a badge. |
| Collaborators on a project | `_projects/<name>.md` → `collaborators` | Add `- { name: "...", affiliation: "Unit name, OIST", url: "..." }`. |
| Who works on a project | `_data/members.yml` → `projects: [...]` | Use the project file names (e.g. `jepa`). |
| Papers on a project | `_bibliography/papers.bib` → `projects = {jepa, ml-theory}` | The project page lists these papers automatically. |
| About / Join us / Contact | `index.html`, `join-us.md`, `contact.md` | Edit the text directly. |
| Menu and interface text (both languages) | `_data/i18n.yml` | |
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

### English and Japanese

English is the default; the Japanese site lives under `ja/` (served at `/ja/...`), and the
header has a 日本語 / English switch that goes to the same page in the other language.

- **Shared automatically:** members, alumni, publications, project people and collaborators,
  and news. Edit them once and both languages update.
- **Written twice:** the text of the home page (`index.html` / `ja/index.html`),
  Join us, Contact, each project (`_projects/<name>.md` / `ja/projects/<name>.md`) and
  each news post (`_posts/<file>` / `ja/_posts/<file>`). When you change one, update the other too.
- **News:** a Japanese post with the same file name as an English one becomes its
  translation (`/ja/2025/01/23/...`), and the 日本語 / English switch links the two. Each
  language has its own news list and feed (`/feed.xml`, `/ja/feed.xml`). Keep the
  `categories` in English (Accepted papers, Workshop, Member, Intern); they are shown in
  Japanese automatically.
- Japanese names of member groups and roles (e.g. Ph.D. student → 博士課程学生) are in
  `_data/i18n.yml` under `ja_terms`; add a line there when you introduce a new role.

To add a new project in both languages, create `_projects/<name>.md` and
`ja/projects/<name>.md` with `layout: project`, `project: <name>` and
`permalink: /ja/projects/<name>/` (copy an existing file).

### Projects

Each file in `_projects/` becomes a page at `/projects/<file name>/`. A project page shows,
automatically and in this order: the text of the file, the unit members whose
`projects` list contains the project, the `collaborators` listed in the file, and the papers
whose BibTeX `projects` field contains the project.

People outside the unit (for example collaborators in other OIST units) are added in the
project file itself:

```yaml
collaborators:
  - { name: "Jane Doe", affiliation: "Example Unit, OIST", url: "https://groups.oist.jp/..." }
```

Collaborators can also edit their entry themselves: on GitHub, open the project file, click
the pencil icon and propose the change as a pull request. A unit member then merges it.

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

The site is served at <https://oist.mlds.jp/> by GitHub Pages
(**Settings → Pages → Source: GitHub Actions**, custom domain `oist.mlds.jp`).
DNS for `mlds.jp` is managed at Muumuu Domain: `oist` is a CNAME to `oist.github.io`.
`_config.yml` has `url: "https://oist.mlds.jp"` and `baseurl: ""` to match.

Old WordPress URLs are preserved: posts keep `/:year/:month/:day/:slug/`, and the
pages keep `/members/`, `/publication/`, `/join-us/` and `/contact/`.
