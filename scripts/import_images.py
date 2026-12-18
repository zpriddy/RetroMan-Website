#!/usr/bin/env python3
"""Download images listed in _data/image_imports.yml that aren't in the repo yet.

Used once to pull the photos off the old Squarespace site. Run from the repo root:
    python3 scripts/import_images.py
Standard library only. Prints a summary and exits non-zero if anything failed.
"""
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST = os.path.join(ROOT, "_data", "image_imports.yml")
ALLOWED_HOSTS = ("images.squarespace-cdn.com", "static1.squarespace.com")


def entries():
    # Tiny parser for the flat "- url: ... / path: ..." list; avoids a PyYAML dependency.
    url = None
    for line in open(LIST, encoding="utf-8"):
        m = re.match(r'\s*-?\s*(url|path):\s*"?(.*?)"?\s*$', line)
        if not m:
            continue
        key, val = m.groups()
        if key == "url":
            url = val
        elif url:
            yield url, val
            url = None


def main():
    got = skipped = failed = 0
    for url, rel in entries():
        host = url.split("/")[2]
        dest = os.path.normpath(os.path.join(ROOT, rel))
        if host not in ALLOWED_HOSTS or not dest.startswith(os.path.join(ROOT, "assets", "images")):
            print(f"refusing {url} -> {rel}")
            failed += 1
            continue
        if os.path.exists(dest):
            skipped += 1
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "retroman-site-import"})
            with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
                f.write(r.read())
            got += 1
            print(f"ok   {rel}")
        except Exception as e:  # keep going; report at the end
            failed += 1
            print(f"FAIL {rel}: {e}")
    print(f"downloaded={got} already_present={skipped} failed={failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
