---
name: new-post
description: Create a new RetroMan build-log blog post (Jekyll _posts entry) with front matter, images and a passing build. Use when asked to write, add, draft or publish a post, update, or build log entry.
---

# New build-log post

1. Read `AGENTS.md` (sections "Add a blog post" and "Images") if you haven't this session.
2. Ask for nothing you can infer. Default date is today (Pacific), tags `Build, RetroMan`.
3. Scaffold: `python3 scripts/new_post.py "<Title>" [--date YYYY-MM-DD] [--tags "A,B"]`.
4. Images the user supplied: optimize into `assets/images/posts/<slug>/`
   (`magick in -auto-orient -strip -resize '1600x1600>' -quality 82 out.jpg`, or Pillow).
   Set `image` (cover) and `image_alt`; put the rest in `gallery:` or inline with
   `{% include figure.html src="..." alt="..." caption="..." %}`.
5. Write the body in the crew's voice: "we", concrete parts/numbers, short paragraphs, `##` headings.
   Write a one-sentence `description`.
6. If it's not ready to publish, move it to `_drafts/<slug>.md` (no date prefix).
7. Verify: `bundle exec jekyll build` succeeds and `_site/blog/<slug>/index.html` exists.
8. Commit with a message like `Add post: <Title>`. Only push if asked.
