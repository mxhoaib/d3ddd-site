#!/usr/bin/env python3
"""Set each sitemap.xml <lastmod> to the real modification date of the file behind the URL.

- File changed in the working tree (or untracked): today's date (Asia/Dubai), since it is about to be published.
  HTML pages count as changed only when the title, description or <main> content changed.
- Otherwise: the date of the last git commit that touched the file.
Run from the repo root after a build: python3 scripts/sitemap_lastmod.py
"""
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://d3ddd.com/"
TODAY = datetime.now(timezone(timedelta(hours=4))).strftime("%Y-%m-%d")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def file_for(loc):
    path = loc[len(SITE):] if loc.startswith(SITE) else loc
    if path == "" or path.endswith("/"):
        path += "index.html"
    return path


def significant(html):
    """What a visitor or crawler reads: title, description and <main>. Script tags and cache-busting hashes are ignored."""
    html = re.sub(r"<script\b.*?</script>", "", html, flags=re.S)
    html = re.sub(r"\?v=[0-9a-f]+", "", html)
    parts = re.findall(r"<title>.*?</title>|<meta name=\"description\"[^>]*>|<main\b.*?</main>", html, flags=re.S)
    return "".join(parts) if parts else html


def lastmod(rel):
    if not (ROOT / rel).exists():
        return None
    tracked = git("ls-files", "--", rel)
    if not tracked:
        return TODAY
    last = git("log", "-1", "--format=%cd", "--date=format:%Y-%m-%d", "--", rel) or TODAY
    if not git("status", "--porcelain", "--", rel):
        return last
    if rel.endswith(".html"):
        old = subprocess.run(["git", "show", "HEAD:" + rel], cwd=ROOT, capture_output=True, text=True).stdout
        if significant(old) == significant((ROOT / rel).read_text(encoding="utf-8")):
            return last
    return TODAY


def main():
    sm = ROOT / "sitemap.xml"
    text = sm.read_text(encoding="utf-8")
    missing = []

    def fix(m):
        block = m.group(0)
        loc = re.search(r"<loc>([^<]+)</loc>", block).group(1)
        rel = file_for(loc)
        date = lastmod(rel)
        if date is None:
            missing.append(loc)
            return block
        if "<lastmod>" in block:
            return re.sub(r"<lastmod>[^<]*</lastmod>", "<lastmod>%s</lastmod>" % date, block)
        return block.replace("</loc>", "</loc><lastmod>%s</lastmod>" % date, 1)

    text = re.sub(r"<url>.*?</url>", fix, text, flags=re.S)
    sm.write_text(text, encoding="utf-8")
    if missing:
        raise SystemExit("sitemap URLs with no file: %s" % ", ".join(missing))
    print("sitemap lastmod updated (%d urls)" % text.count("<url>"))


if __name__ == "__main__":
    main()
