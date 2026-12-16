# Book pages with adverts (branch `book-pages`, 16 Dec 2026). LOCAL ONLY, not pushed

Repo: D:/gentle-bookshop-live (origin github.com/ainjection/gentle-bookshop, the GitHub Pages repo). Before the branch, master HEAD 18d26e1 matched the live site byte for byte (home page and a book page compared).

## Pages

| Book | ASIN | Page | What changed |
|---|---|---|---|
| Readable Handwriting for Adults (3A) | B0HTHNQYHN | books/readable-handwriting-adults.html | extended: advert, new copy, 6 new inside pages, 116 pages (Amazon print length), dysgraphia shelf link swapped for Middle School Grammar |
| 500 Gross and Amazing Bug Facts (4A) | B0HJP8829L | books/bug-facts.html | extended |
| 101 Things Only Women Born in 1977 Remember (2A) | B0HVY7D4P2 | books/women-1977.html | NEW (from the women-1967 page), card added first on the home page gift shelf |
| The Big Book of Why for Little Ones (5A) | B0HKBW1Q8G | books/big-book-of-why-little-ones.html | extended |
| Whodunit Puzzles for Adults: Cozy Village Murders (8A) | B0HNGPTYRK | books/whodunit-cozy-village.html | extended; 5 inside pages, the Case 1 solution (p76) is never shown |

Local: `cd D:/gentle-bookshop-live && python -m http.server 8777` then http://127.0.0.1:8777/books/<slug>.html

Each page: advert at the top (muted, autoplay, loop, playsinline, controls, poster; paused for prefers-reduced-motion), exact title with the subtitle on its own line, author line, 1-2 sentence summary, facts (no prices), tracked Amazon button (`amazon.com/dp/<ASIN>?tag=gentlebooksho-20`, `rel="noopener sponsored"`, same as the rest of the site), Look inside row with alt text per page (click to enlarge, the lightbox now carries the alt text), About, Who it is for, More on this shelf, Amazon disclosure in the footer, track.js. seo.py adds canonical + Book JSON-LD.

Built by `add_book_pages_dec16.py` (idempotent), then `python seo.py`. seo.py now reads `<meta name="author">` for the JSON-LD author (default stays The Gentle Bookshop).

## Amazon check (Firecrawl + page fetch, 16 Dec)

All five ASINs resolve. Authors on Amazon, shown on the pages and in JSON-LD:
- Handwriting: **Bright Side Learning** (cover has no author)
- 1977: **Janice Kingsley** (cover has no author)
- Bug Facts: the gentle bookshop. Why: The Gentle Bookshop. Whodunit: The Gentle Book Shop (as on its cover)

## Sitemap

The sitemap lives in the root repo D:/ainjection-root (ainjection.github.io), branch `book-pages`: women-1977 and readable-handwriting-adults added (handwriting was missing), lastmod 2026-12-16 on the other three. Local master there was fast-forwarded to origin first (it was behind; matched live after).

## Weight added (about 18 MB)

| Book | advert.mp4 | poster | 6 pages (full + thumb) |
|---|---|---|---|
| handwriting | 2.4 MB | 66 KB | 0.9 MB |
| bug facts | 3.2 MB | 100 KB | 1.3 MB |
| 1977 | 2.3 MB | 100 KB | 1.0 MB (+141 KB cover) |
| why | 2.5 MB | 105 KB | 1.3 MB |
| whodunit | 1.6 MB | 81 KB | 0.8 MB (5 pages) |

Videos: assets/video/<slug>-advert.mp4, 1280x720 H.264 High CRF 26 preset slow, +faststart, AAC 96k, from D:/book-adverts/FINAL (whodunit from ad-8A/whodunit-8A-v3.mp4). Poster = frame 1 s from the end (the end card; whodunit's shows the cover, no answer).
Pages: assets/samples/<slug>/pNNN.jpg 1200 px (66-251 KB; the colourful Why pages are the heavy ones) and pNNN-thumb.jpg 400 px, from D:/book-adverts/<book>/refs. A visitor downloads about 2-4 MB per page (video plus lazy thumbs).

## Checks

- Screenshots 1440 and 390 wide: D:/gentle-bookshop-shots/ (plus a lightbox shot per page). No horizontal overflow, no broken images, no console errors.
- All 123 local links on the five pages return 200. Videos load (readyState 4, 1280 wide) and are playing muted.
- Copy checked by script for free / prices / best / #1 / reviews / stars; handwriting page has no dysgraphia or therapy wording.

## Left alone / notes

- Old sample images (assets/samples/<slug>/1..8.jpg) for the four existing pages are no longer used by those pages; left in place.
- Removed from the Cozy Village page: the "Watch how to solve a case" film. It is the Naughty List (Christmas) how-to film, not this book. It still plays on the home page Mystery Room and the Naughty List page.
- Other women-19xx pages still say author The Gentle Bookshop in JSON-LD; check their Amazon author (1977 is Janice Kingsley) before relying on it.
- middle-school-grammar.html is not in the sitemap either (not part of this job).
- The adverts carry the Dreamina "AI" badge top-left, as in the masters.

## Publish (waits for Rob)

```
cd D:/gentle-bookshop-live && git checkout master && git merge book-pages && git push origin master
cd D:/ainjection-root && git checkout master && git merge book-pages && git push origin master
```
