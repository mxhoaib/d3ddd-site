#!/usr/bin/env python3
"""Submit changed d3ddd.com URLs to IndexNow (Bing, Yandex, Seznam, Naver share submissions).

Run only AFTER the pages are live.
  python3 scripts/indexnow_submit.py --since 2026-12-07            # submit sitemap URLs with lastmod >= date
  python3 scripts/indexnow_submit.py --since 2026-12-07 --dry-run  # print the payload, send nothing
Key file: https://d3ddd.com/5c8864352dd4479d9c49c28362e6bd08.txt (live since 26 Oct 2026).
"""
import argparse, json, re, sys, urllib.request
from pathlib import Path

KEY = "5c8864352dd4479d9c49c28362e6bd08"
HOST = "d3ddd.com"
KEY_URL = "https://%s/%s.txt" % (HOST, KEY)
ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", required=True, help="YYYY-MM-DD; submit sitemap URLs whose lastmod is on or after this date")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    urls = [loc for loc, mod in re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", sm) if mod >= a.since]
    if not urls:
        sys.exit("no sitemap URLs with lastmod >= %s" % a.since)
    urls.append("https://%s/sitemap.xml" % HOST)
    payload = {"host": HOST, "key": KEY, "keyLocation": KEY_URL, "urlList": urls}
    if a.dry_run:
        print(json.dumps(payload, indent=1))
        print("%d URLs (dry run, nothing sent)" % len(urls))
        return
    with urllib.request.urlopen(KEY_URL, timeout=20) as r:
        if r.status != 200 or r.read().decode().strip() != KEY:
            sys.exit("key file is not live at %s" % KEY_URL)
    req = urllib.request.Request("https://api.indexnow.org/IndexNow", data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow HTTP %s for %d URLs" % (r.status, len(urls)))
    except urllib.error.HTTPError as e:
        sys.exit("IndexNow HTTP %s: %s" % (e.code, e.read().decode()[:300]))


if __name__ == "__main__":
    main()
