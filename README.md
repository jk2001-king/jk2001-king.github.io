# jk2001-king.github.io — Personal Research Space · V3 Blueprint

A Jekyll/GitHub Pages site for Junggeun Park.

## Design direction

This version intentionally avoids a conventional portfolio structure. The homepage is organized as a research narrative:

1. personal research statement
2. current research question
3. working method
4. work index
5. notebook

Navigation is opened through a full-screen `INDEX` overlay rather than a permanent menu bar.

## Main files

- `index.html` — homepage narrative
- `_includes/header.html` — minimal identity bar + INDEX overlay
- `assets/css/style.css` — complete visual system
- `assets/js/main.js` — theme, bilingual switching, INDEX overlay, notebook filtering
- `about.md` — Me
- `projects.md` — Work
- `publications.md` — Papers
- `notes.md` — Notebook
- `cv.md` — CV

## Deploy

Copy these files over the existing local clone, then:

```bash
git add .
git commit -m "Rebuild personal research site"
git push
```

GitHub Actions will rebuild the Pages site automatically.

## Latest update · 2026-12-22

V3 Blueprint refresh with bilingual profile, project index, publication statuses, and web CV. Asset URLs are versioned in `_layouts/default.html` to avoid stale browser caches. The public website contains only high-level project descriptions; unpublished manuscripts and underlying experiment data are not included.

