---
name: add-images
description: Add photos to the RetroMan gallery or to a post, resized, stripped of EXIF/GPS, and with alt text and captions. Use when the user shares photos for the site, asks for a new album, or asks to swap the home hero image.
---

# Add images

## Gallery album
1. `pip install Pillow` if needed.
2. `python3 scripts/add_gallery_photos.py <album-id> <files...> [--title "..."] [--description "..."]`
   (new albums go to the top of `_data/gallery.yml`; existing albums get photos appended).
3. Look at each photo and replace every `TODO` in `_data/gallery.yml` with a real `alt`
   (what's visible, for screen readers) and a short `caption` (2 to 6 words, playful is fine).
4. Order photos best-first; the home page shows the first 6 of the first album.

## Post images
Optimize into `assets/images/posts/<slug>/` (long edge 1600, quality ~82, strip metadata)
and reference them from the post's `image`, `gallery`, or a `figure.html` include.

## Home hero
Set `hero_image` in `index.md`. Pick a landscape shot of RetroMan lit up, with no people
as the main subject.

## Always
- Never commit originals straight from a phone (size and location data).
- `bundle exec jekyll build` must pass.
