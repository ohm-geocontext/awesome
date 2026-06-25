#!/usr/bin/env python3
"""Build the published GitHub Pages site from README.md.

README.md is the single source of truth for the list. This script renders it
to HTML, drops it into assets/template.html (the branded shell that mirrors
geocontext.info), and writes everything to _site/ for GitHub Pages.

Usage:  python scripts/build.py
Deps:   markdown  (see .github/workflows/pages.yml)
"""

from __future__ import annotations

import datetime as _dt
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"

# Heading slugs must match the in-page anchors used by the README's Contents
# list. Python-Markdown's "toc" extension slugifies the same way GitHub does
# for our headings (lowercase, spaces -> hyphens, punctuation dropped), so the
# manual anchor links in README.md resolve without any extra mapping.
EXTENSIONS = ["extra", "toc", "sane_lists", "admonition", "smarty"]
EXTENSION_CONFIGS = {
    "toc": {"permalink": False},
    "smarty": {"smart_dashes": False},  # keep our literal em dashes as written
}


def render(md_text: str) -> str:
    md = markdown.Markdown(extensions=EXTENSIONS, extension_configs=EXTENSION_CONFIGS)
    return md.convert(md_text)


def build() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    template = (ROOT / "assets" / "template.html").read_text(encoding="utf-8")

    body = render(readme)

    # The H1 + Awesome badge already live in the masthead; drop the leading H1
    # from the rendered body so it isn't shown twice.
    body = re.sub(r"^\s*<h1[^>]*>.*?</h1>\s*", "", body, count=1, flags=re.DOTALL)

    build_date = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d")
    html = template.replace("{{CONTENT}}", body).replace("{{BUILD_DATE}}", build_date)

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    (OUT / "index.html").write_text(html, encoding="utf-8")
    shutil.copy2(ROOT / "assets" / "styles.css", OUT / "styles.css")
    # Tell GitHub Pages not to run the output through Jekyll.
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    print(f"Built {OUT/'index.html'} ({len(html):,} bytes) — {build_date}")


if __name__ == "__main__":
    build()
