# Finviora Consultants website

Static site served by Cloudflare Pages at https://finviora.pages.dev.

| Path | What it is |
| --- | --- |
| `index.html` | Home page |
| `resources.html` | Calculators, Excel templates, guides and the accounting blog listing (`/resources#blog`) |
| `blog/*.html` | One page per blog article, served at `/blog/<name>` |
| `tools.js` | Rental and mortgage calculators used on the resources page |
| `sitemap.xml` | Page list for search engines |
| `ads.txt`, `*.xlsx`, `Finviora-Mark.png` | Ad verification, downloadable templates, logo |

There is no build step: Cloudflare Pages serves these files as they are.

## Adding a blog article

1. Copy an existing file in `blog/`, rename it (e.g. `blog/new-topic.html`) and edit its title, description, canonical URL and article text.
2. Add a matching card to the `.posts` list in `resources.html`. The card's `href`, `data-sector` and `data-search` attributes drive the search, filters and pagination.
3. Add the new URL to `sitemap.xml`.

## Rebuilding the blog

Article text lives in `blog-src/posts_extra.py` (newest articles) and `blog-src/posts_original.py`.
After editing them, run:

```
python3 blog-src/build.py
```

It rewrites the blog section of `resources.html` (between the `blog:start` and `blog:end` markers),
every page in `blog/`, and `sitemap.xml`. Commit and push the results.

## Design theme

`theme.css` and `theme.js` hold the shared look (colours, fonts, header, buttons, cards, scroll animations)
and are loaded by every page. Fonts in `fonts/` are Inter and Fraunces, both under the SIL Open Font License,
hosted on the site so no visitor data goes to a font service.
