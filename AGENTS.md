# AGENTS.md — working on the RetroMan website

This repo is the source for **retroman.build**, a Jekyll site deployed to GitHub
Pages by GitHub Actions. It documents RetroMan, a Burning Man art car with large
round LED panels. These instructions are for any coding agent (Claude Code,
Codex, Copilot, Cursor) and for humans.

## Golden rules

1. **Content is Markdown + YAML.** Don't hand-edit HTML in `_site/` (it's generated and git-ignored).
2. **Every internal link and image path goes through `relative_url`** in templates/Liquid
   (`{{ '/about/' | relative_url }}`), because preview deploys live under a sub-path.
   In front matter, write site-relative paths starting with `/` (e.g. `/assets/images/...`);
   the layouts apply `relative_url` for you.
3. **Keep the 8-bit look consistent**: use existing CSS classes (`.btn`, `.btn--alt`, `.kicker`,
   `.card`, `.prose`). Colors/fonts are CSS variables at the top of `assets/css/main.css`.
   Pixel font (`Press Start 2P`) is for headings, labels and buttons only; body text stays in Inter.
4. **Original art only.** Don't add copied game sprites, logos, or trademarked character art.
   Photos of RetroMan itself are fine.
5. **Images are optimized before they're committed**: long edge ≤ 1600 px for photos,
   JPEG quality ~80, EXIF/GPS stripped. Never commit raw phone photos.
6. **Build before you push**: `bundle exec jekyll build` must succeed with no errors.
7. Don't change `CNAME`, DNS, repo visibility, or Pages settings unless the owner asks.

## Layout of the repo

```
_config.yml            site title, URL, socials, plugins, permalink (/blog/:title/)
_data/navigation.yml   main menu (order = display order)
_data/gallery.yml      photo albums for /gallery/
_data/image_imports.yml one-time list of old Squarespace images (see "Old images")
_layouts/              default, page, post, home, blog, gallery
_includes/             head, header (HUD + nav), footer, figure, video, gallery, post-card, led-marquee
_posts/                build-log posts: YYYY-MM-DD-slug.md
_drafts/               unpublished posts (no date in filename)
assets/css/main.css    the whole theme (plain CSS, no Sass build)
assets/js/site.js      LED marquee, lightbox, 404 countdown
assets/images/site/    logo and site-wide art
assets/images/posts/<slug>/       images for one post
assets/images/gallery/<album>/    gallery photos (+ thumbs/)
index.md about.md contact.md gallery.md blog/index.html 404.html
scripts/               new_post.py, new_page.py, add_gallery_photos.py, import_images.py
.github/workflows/     pages.yml (deploy), import-images.yml (one-time image import)
```

## Add a blog post (build log)

1. Scaffold it:
   ```bash
   python3 scripts/new_post.py "Wiring the second panel" --tags "Build,Electronics"
   ```
   This creates `_posts/<today>-wiring-the-second-panel.md` and
   `assets/images/posts/wiring-the-second-panel/`. Use `--date YYYY-MM-DD` to backdate.
2. Fill in the front matter:
   ```yaml
   ---
   title: "Wiring the second panel"
   date: 2027-01-05 12:00:00 -0800
   description: "One sentence shown on cards and in search/social previews."
   tags: [Build, Electronics]
   image: /assets/images/posts/wiring-the-second-panel/cover.jpg   # optional cover
   image_alt: "Second panel on the bench with power cables"
   gallery:                                                        # optional photo grid
     - src: /assets/images/posts/wiring-the-second-panel/bench.jpg
       caption: "Bench test"
       # thumb: /path/to/small.jpg   # optional smaller grid image; src opens full size
   ---
   ```
3. Write the body in Markdown. Use `##` for section headings (the post title is the only `#`).
   For an inline image with a caption:
   ```liquid
   {% include figure.html src="/assets/images/posts/<slug>/photo.jpg" alt="What it shows" caption="Optional caption" %}
   ```
   For a video (YouTube ID, or a short .mp4 in `assets/videos/<slug>/`):
   ```liquid
   {% include video.html youtube="VIDEO_ID" caption="Optional caption" %}
   {% include video.html src="/assets/videos/<slug>/clip.mp4" poster="/assets/images/posts/<slug>/frame.jpg" caption="Optional caption" %}
   ```
   Keep repo videos short and under ~25 MB (GitHub refuses files over 100 MB); put longer ones on YouTube.
4. Put images in `assets/images/posts/<slug>/` (optimize first, see Images).
5. The URL will be `/blog/<slug>/`. Level numbers ("LVL 07") are assigned automatically by date.
6. Unfinished? Put the file in `_drafts/` without the date prefix; preview with `--drafts`.

## Add a standalone page

1. Scaffold it (and optionally add it to the menu):
   ```bash
   python3 scripts/new_page.py "Sponsors" --kicker "THANK YOU" --nav
   ```
   This creates `sponsors.md` with `permalink: /sponsors/` (default layout `page`).
2. Front matter options for `layout: page` (the default):
   `title`, `kicker` (small pink pixel label above the title), `description` (lede),
   `image` + `image_alt` (wide hero image), `gallery` (list of `src`/`caption`), `gallery_title`.
3. Menu order is the order in `_data/navigation.yml`. Keep the menu to ~5 items.
4. Pages can use Liquid, e.g. buttons: `<a class="btn" href="{{ '/gallery/' | relative_url }}">See it lit</a>`.

## Add photos to the gallery

```bash
pip install Pillow
python3 scripts/add_gallery_photos.py burning-man-2027 ~/Downloads/IMG_*.jpeg --title "Burning Man 2027" --description "..."
```
The script resizes to 1600 px + 640 px thumbnails, strips EXIF/GPS, and appends entries
to `_data/gallery.yml`. Then **replace every `TODO` alt/caption** with a real description.
Albums display in file order (newest album first). The home page shows the first 6 photos
of the first album; the home hero image is set by `hero_image` in `index.md`.
Photos with people in them: fine in the gallery, but don't use them as the home hero.

## Images

- Formats: `.jpg` for photos, `.png` for renders/screenshots, `.svg` for icons.
- Names: lowercase-with-dashes, no spaces.
- Resize/strip quickly with Pillow (what the scripts do) or ImageMagick:
  `magick in.jpeg -auto-orient -strip -resize '1600x1600>' -quality 82 out.jpg`
- Always give meaningful `alt` text (what's in the photo); empty `alt=""` only for decorative images.
- A missing image shows an "IMAGE LOADING..." pixel placeholder instead of breaking the layout.

## Old images (Squarespace migration)

The previous site was on Squarespace. Its photos are listed in `_data/image_imports.yml`
with the repo path each should live at. The **Import old site images** workflow downloads
any missing ones on push to `main` (or run it from the Actions tab), commits them, and
redeploys. Locally: `python3 scripts/import_images.py`. Once all images are committed,
the list can be deleted.

## Preview locally

```bash
bundle install
bundle exec jekyll serve --livereload        # http://localhost:4000
bundle exec jekyll serve --drafts            # include _drafts/
```
Restart `serve` after editing `_config.yml`.

## Deploy

Push to `main`. `.github/workflows/pages.yml` builds with Jekyll and publishes to Pages.
Watch progress in the Actions tab. The custom domain is configured in
Settings → Pages (not with a CNAME file, since this uses the Actions deploy).

## Writing style

- First person plural ("we") from the build crew, casual and specific: parts, numbers, what broke.
- Short paragraphs, lists for options or specs, a `description` that reads well on its own.
- Dates in front matter use Pacific time (`-0800`, or `-0700` in summer).

## Checklist before committing

- [ ] `bundle exec jekyll build` passes
- [ ] New images optimized and in the right folder, with alt text
- [ ] Links use `relative_url` in Liquid / start with `/` in front matter
- [ ] Nothing added under `_site/`, `.jekyll-cache/`, or `vendor/`
