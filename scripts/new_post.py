#!/usr/bin/env python3
"""Scaffold a new build-log post.

    python3 scripts/new_post.py "Wiring the second panel" [--date 2027-01-05] [--tags Build,Electronics] [--slug custom-slug]

Creates _posts/<date>-<slug>.md and the image folder assets/images/posts/<slug>/.
"""
import argparse
import datetime as dt
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("title")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--tags", default="Build,RetroMan")
    ap.add_argument("--slug")
    ap.add_argument("--description", default="")
    a = ap.parse_args()
    slug = a.slug or slugify(a.title)
    path = os.path.join(ROOT, "_posts", f"{a.date}-{slug}.md")
    if os.path.exists(path):
        raise SystemExit(f"{path} already exists")
    tags = ", ".join(t.strip() for t in a.tags.split(",") if t.strip())
    img_dir = os.path.join(ROOT, "assets", "images", "posts", slug)
    os.makedirs(img_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'''---
title: "{a.title}"
date: {a.date} 12:00:00 -0800
description: "{a.description}"
tags: [{tags}]
# Cover image shown on cards and at the top of the post (optional):
# image: /assets/images/posts/{slug}/cover.jpg
# image_alt: "What the photo shows"
# Photo grid at the bottom of the post (optional):
# gallery:
#   - src: /assets/images/posts/{slug}/photo-1.jpg
#     caption: "Short caption"
---

Write the post here in Markdown.
''')
    print(path)
    print(img_dir + "/")


if __name__ == "__main__":
    main()
