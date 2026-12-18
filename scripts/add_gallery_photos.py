#!/usr/bin/env python3
"""Add photos to a gallery album: resize, strip metadata (incl. GPS), make thumbnails,
and append entries to _data/gallery.yml.

    pip install Pillow   # once
    python3 scripts/add_gallery_photos.py burning-man-2027 ~/Pictures/IMG_*.jpeg \
        [--title "Burning Man 2027"] [--description "..."]

New albums are added at the top of the gallery. Afterwards, edit the generated
`alt` and `caption` lines in _data/gallery.yml to describe each photo.
"""
import argparse
import os
import re

from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "_data", "gallery.yml")
FULL, THUMB = 1600, 640


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("album")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--title")
    ap.add_argument("--description", default="")
    a = ap.parse_args()
    album = re.sub(r"[^a-z0-9]+", "-", a.album.lower()).strip("-")
    out = os.path.join(ROOT, "assets", "images", "gallery", album)
    os.makedirs(os.path.join(out, "thumbs"), exist_ok=True)
    existing = len([f for f in os.listdir(out) if f.endswith(".jpg")])
    entries = []
    for i, src in enumerate(a.files, start=existing + 1):
        base = re.sub(r"[^a-z0-9]+", "-", os.path.splitext(os.path.basename(src))[0].lower()).strip("-")
        name = f"{i:02d}-{base}.jpg"
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")  # convert drops EXIF/GPS
        big = im.copy(); big.thumbnail((FULL, FULL), Image.LANCZOS)
        big.save(os.path.join(out, name), "JPEG", quality=82, optimize=True, progressive=True)
        th = im.copy(); th.thumbnail((THUMB, THUMB), Image.LANCZOS)
        th.save(os.path.join(out, "thumbs", name), "JPEG", quality=78, optimize=True, progressive=True)
        entries.append(f'    - file: {name}\n      alt: "TODO describe the photo"\n      caption: "TODO"\n')
        print("added", name)

    text = open(DATA, encoding="utf-8").read()
    marker = f"- id: {album}\n"
    if marker in text:
        # append to the end of this album's photos list
        start = text.index(marker)
        nxt = text.find("\n- id: ", start + 1)
        end = len(text) if nxt == -1 else nxt + 1
        block = text[start:end].rstrip("\n") + "\n" + "".join(entries)
        text = text[:start] + block + text[end:]
    else:
        title = a.title or a.album.replace("-", " ").title()
        cover = entries[0].split("file: ")[1].split("\n")[0] if entries else ""
        block = (f"- id: {album}\n  title: {title}\n  description: {a.description}\n"
                 f"  cover: {cover}\n  photos:\n" + "".join(entries))
        head, sep, rest = text.partition("\n- id: ")
        text = head + "\n" + block + (("- id: " + rest) if sep else "")
    open(DATA, "w", encoding="utf-8").write(text)
    print("updated", DATA)


if __name__ == "__main__":
    main()
