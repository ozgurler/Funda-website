# Funda Akpınar, MD

Personal academic website of Dr. Funda Akpınar, developmental-behavioral pediatrician at Ankara Bilkent City Hospital and PhD candidate in genetics at Hacettepe University.

The site is a single static page in English, Turkish and German. English is the default, and the EN / TR / DE switch in the menu remembers a visitor's choice.

## Files

- `index.html` is the finished site. Open it in a browser or host it as is.
- `portrait.jpg` is the portrait shown on the About page.
- `src/build.py` holds all the content in three languages and writes `index.html`.
- `src/style.css` holds the design.

## Editing

Change text, publications or CV entries in `src/build.py`, or the look in `src/style.css`, then rebuild:

```
python3 src/build.py
```

It needs Python 3 and nothing else. Update the "Last updated" date in the footer text when you change content.

## Publishing

The site has no build step on the server. To host it with GitHub Pages, go to Settings, then Pages, choose "Deploy from a branch", pick `main` and the root folder. A custom domain such as fundaakpinar.com can be added on the same screen.

Once the domain is live, add a canonical link and a sharing image address to the page head in `src/build.py`.
