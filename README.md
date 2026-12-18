# retroman.build

Source for the RetroMan website: a Burning Man art car with giant round LED panels.
Jekyll, plain CSS, deployed to GitHub Pages with GitHub Actions.

- **Write a post:** `python3 scripts/new_post.py "Title"` then edit the file in `_posts/`
- **Add a page:** `python3 scripts/new_page.py "Title" --nav`
- **Add gallery photos:** `python3 scripts/add_gallery_photos.py <album> photos...`
- **Preview:** `bundle install && bundle exec jekyll serve` → http://localhost:4000
- **Deploy:** push to `main`

Full instructions for people and coding agents: [AGENTS.md](AGENTS.md).
