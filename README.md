# jk2001-king.github.io

Personal research portfolio and technical notes site built with Jekyll and GitHub Pages.

## Structure

- `index.html` — homepage
- `about.md` — profile / education / experience
- `research.md` — research themes
- `publications.md` — papers and publications
- `projects.md` — selected projects
- `notes.md` — technical-note archive
- `cv.md` — web CV
- `_posts/` — Markdown blog posts
- `_config.yml` — name, social links, navigation, site settings
- `assets/css/style.css` — visual design
- `assets/js/main.js` — dark mode, mobile navigation, note filters

## Local preview

Install Ruby/Bundler, then:

```bash
bundle install
bundle exec jekyll serve
```

Open `http://127.0.0.1:4000`.

## Publish

1. Create a public GitHub repository named `jk2001-king.github.io`.
2. Push these files to the `main` branch.
3. In **Settings → Pages → Build and deployment → Source**, select **GitHub Actions**.
4. The included workflow will build and deploy the site.

## First edits

1. Update personal links and intro text in `_config.yml`.
2. Replace placeholders in `about.md` and `cv.md`.
3. Replace the sample items in `research.md`, `publications.md`, and `projects.md`.
4. Delete `_posts/2026-08-14-welcome.md` when you add your first real note.
