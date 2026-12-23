# Thud

A one-page concept site for a fictional cookie bakery, made as a sample to show clients. The order form checks its fields and sends nothing.

## Run it

Needs Node 20.19 or newer.

```sh
npm ci
npm run dev       # local development
npm run build     # static site in dist/
npm run preview   # serve the built site
```

Deploy `dist/` as a static site (on Vercel the Vite preset does this).

## Editing

- `index.html` is generated: edit `scripts/markup.py`, then run `python3 scripts/markup.py`.
- Styles are in `src/style.css`, motion and form logic in `src/main.js`.
- Images in `public/img` are already built. To rebuild them, download the four originals from the pages in `CREDITS.md` into a folder and run `python3 -I scripts/images.py <folder>` (needs Pillow and numpy).
- The cookie photo has 2325 px of real cookie, and CSS and JS stop it being shown any larger.

Photo, font and library credits are in [CREDITS.md](CREDITS.md).
