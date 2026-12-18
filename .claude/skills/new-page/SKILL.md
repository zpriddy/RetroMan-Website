---
name: new-page
description: Add a standalone page to the RetroMan site (e.g. Sponsors, FAQ, Events) and optionally link it in the main menu. Use when asked to create, add, or edit a page that isn't a dated blog post.
---

# New page

1. Read `AGENTS.md` ("Add a standalone page") if you haven't this session.
2. Scaffold: `python3 scripts/new_page.py "<Title>" [--permalink /path/] [--kicker "LABEL"] [--nav]`.
   Use `--nav` only if the user wants it in the menu; keep the menu around 5 items.
3. Fill the front matter: `title`, `kicker` (short uppercase arcade-style label), `description`,
   optional `image`/`image_alt`, optional `gallery`.
4. Write Markdown content. Reuse theme classes (`.btn`, `.btn--alt`, `.contact-links`)
   rather than adding CSS. If new CSS is truly needed, add it to `assets/css/main.css`
   using the existing variables.
5. All internal links in Liquid use `| relative_url`.
6. Verify with `bundle exec jekyll build` and check `_site/<permalink>/index.html`.
7. Commit: `Add page: <Title>`. Only push if asked.
