# Contributing to Awesome GeoContext

Thanks for helping grow the list! This is a curated index of things that read,
write, or are built on the [GeoContext](https://geocontext.info) format.

## What belongs here

An entry should be clearly connected to the `geocontext.json` / `gcx.json` format:

- **The engine and format spec** — the viewer, the specification, official docs.
- **Authoring and editing tools** — anything that *produces* a `geocontext.json`
  (editors, exporters, QGIS plugins, generators, libraries).
- **Maps and datasets in the wild** — a **public** repository that contains a
  working `geocontext.json` or `gcx.json` and renders in the
  [live viewer](https://www.openhistorymap.org/geocontext-front/).

If it doesn't read or write the format, it probably belongs somewhere else.

## How to add an entry

1. Fork this repository and edit `README.md`.
2. Add your entry to the most fitting section, keeping the existing ordering.
3. Use this exact shape — name link, an em dash, one sentence, a closing period:

   ```markdown
   - [Name](https://example.com) — Short description of what it is and how it relates to GeoContext.
   ```

4. For a map, link the **repository** (not just the rendered map). You may add a
   trailing link to the live map like the `Archeolucia/theatres` entry does.
5. Open a pull request. In the description, include a link to the map or a
   screenshot so reviewers can confirm it loads.

## Quality bar

- The link works and points at the canonical source (prefer the repo over a mirror).
- The project is public and usable — no paywalls, no dead repos.
- The description says *what it is*, not *how great it is*. No marketing copy.
- One entry per project. Spelling and grammar checked.

## A note on the published site

The list lives in `README.md` — that is the single source of truth. The
[GitHub Pages site](https://geocontext.info/awesome/) is generated from
it automatically by a GitHub Action (`.github/workflows/pages.yml`), so you only
ever edit `README.md`. There is nothing to build by hand.

## Awesome list conventions

This list aims to follow the [Awesome](https://github.com/sindresorhus/awesome)
manifesto. If you run [`awesome-lint`](https://github.com/sindresorhus/awesome-lint),
note that it prefers a hyphen separator; we use an em dash (`—`) for readability,
which is the only intentional deviation.

By contributing, you agree to release your contribution under the terms of the
[CC0-1.0](LICENSE) dedication.
