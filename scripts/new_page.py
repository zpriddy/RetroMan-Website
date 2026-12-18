#!/usr/bin/env python3
"""Scaffold a new standalone page and (optionally) add it to the main menu.

    python3 scripts/new_page.py "Sponsors" [--permalink /sponsors/] [--nav] [--kicker "THANK YOU"]
"""
import argparse
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("title")
    ap.add_argument("--permalink")
    ap.add_argument("--nav", action="store_true", help="add to _data/navigation.yml")
    ap.add_argument("--kicker", default="")
    ap.add_argument("--description", default="")
    a = ap.parse_args()
    slug = re.sub(r"[^a-z0-9]+", "-", a.title.lower()).strip("-")
    permalink = a.permalink or f"/{slug}/"
    path = os.path.join(ROOT, f"{slug}.md")
    if os.path.exists(path):
        raise SystemExit(f"{path} already exists")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'''---
title: "{a.title}"
kicker: "{a.kicker}"
description: "{a.description}"
permalink: {permalink}
---

Write the page here in Markdown.
''')
    if a.nav:
        with open(os.path.join(ROOT, "_data", "navigation.yml"), "a", encoding="utf-8") as f:
            f.write(f"- title: {a.title}\n  url: {permalink}\n")
    print(path)


if __name__ == "__main__":
    main()
