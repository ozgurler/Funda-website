# Funda Akpınar, MD

Personal academic website of Dr. Funda Akpınar, developmental-behavioral pediatrician at Ankara Bilkent City Hospital and PhD candidate in genetics at Hacettepe University.

The site is static and comes in three languages, each at its own address: English at `/`, Turkish at `/tr/` and German at `/de/`. The EN / TR / DE links in the menu move between them and keep the visitor on the same section.

## Files

- `index.html`, `tr/index.html` and `de/index.html` are the finished pages, one per language. They are generated, so don't edit them by hand.
- `portrait.jpg` is the portrait shown on the About page.
- `favicon.svg`, `favicon.ico` and `apple-touch-icon.png` are the site icon for browser tabs, search results and phone home screens.
- `src/build.py` holds all the content in three languages and writes the three pages.
- `src/style.css` holds the design.

## Editing

Change text, publications or CV entries in `src/build.py`, or the look in `src/style.css`, then rebuild:

```
python3 src/build.py
```

It needs Python 3 and nothing else. To preview, run `python3 -m http.server` in the repo root and open http://localhost:8000, since the pages load the portrait from the site root. Update the "Last updated" date in the footer text when you change content.

## Publishing

The site is live at https://www.fundaakpinar.com and is hosted on Vercel. Every push to `main` redeploys it. There is no build step on the server: Vercel serves the three pages, `portrait.jpg`, `robots.txt` and `sitemap.xml` as they are, and `.vercelignore` keeps `src/` out of the deployment.

After a content change, run `python3 src/build.py`, update the date in `sitemap.xml`, then commit and push.
