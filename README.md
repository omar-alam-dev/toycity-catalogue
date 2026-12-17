# toycity-catalogue

A Python pipeline that turns a shop's scraped listings into a 386-page
bilingual static catalogue, and then checks its own output before anything
is published.

**Live result:** https://toycity-dec2026.alamomar345.workers.dev

## What it is, and what it is not

Toy City is a real toy shop in Lebanon that sells through a delivery
marketplace and has no website. **They did not ask for this and have not
approved it.** It is an independent concept built from their own publicly
listed products, and the published site carries a notice saying so. If
you are evaluating this as work experience, evaluate it as a self-directed
project, because that is what it is.

What is worth your time here is not the design. It is that the catalogue
is *generated and verified*, and that the verification caught real bugs
that reading the source code would not have.

## The pipeline

```
catalogue.py   import 272 scraped listings, deduplicate to 173 products,
               normalise prices, ages and departments
assets.py      fetch and process product images, write them once, reference
               them from both language trees
build_site.py  generate 386 HTML pages, 193 per language: 173 products and
               20 structural pages (home, all toys, ages, gift finder,
               ordering, saved list, 8 departments, 6 age bands)
qa_site.py     load the generated pages and assert against the rendered DOM
stage.py       copy only public files into a staging folder for deploy
shoot.py       capture screenshots for review
```

Arabic pages carry the same filenames with an `ar-` prefix
(`build_site.py:38`), so a product has exactly one slug in both languages
and the hreflang pair is mechanical rather than hand-maintained.

Output: **386 HTML files, 193 per language: 173 product pages and 20
structural pages each (so 346 product pages and 40 structural pages in
all), plus 170 images.** Those numbers come from
crawling the live site, not from a build log.

## Three bugs the checks caught

All three were invisible in the source and obvious in the rendered page.
This is the argument for checking the DOM rather than the template.

**1. Prices came from the wrong block.** The scraped listing page shows
the product's price and then an upsell strip of related items. The
selector matched the first price in document order, which on some pages
belonged to the upsell, not to the product. The template was correct; the
data feeding it was wrong. Found by comparing the generated price against
the price rendered on the source listing, per product, rather than
trusting the scrape.

**2. A filter resolved to a real anchor and still showed the wrong
products.** A department link pointed at an element that existed, so every
link check passed. The page it landed on rendered all 173 products instead
of that department's subset, because the filter read its value from an
attribute the generator had stopped writing. A link checker cannot catch
this: the destination is valid. It needs an assertion about *what the
destination displays*.

**3. Arabic pages were 10,374px wide.** A horizontal overflow that is
invisible at a desktop width and ruinous on a phone. One element kept a
physical `left` offset instead of a logical one, so under `dir="rtl"` it
pushed the page out sideways. Caught by measuring
`document.documentElement.scrollWidth` against `window.innerWidth` on every
page in both languages, which is now a standing check.

## Running it

```bash
python pipeline/catalogue.py     # import and deduplicate
python pipeline/assets.py        # fetch and process images
python pipeline/build_site.py    # generate the pages
python pipeline/qa_site.py       # check the generated output
python pipeline/stage.py         # stage public files only
```

`stage.py` exists because of a near-miss: deploying from the working
directory once published a config file that had no business being public.
Nothing is deployed from the working folder any more. Only the staged
folder goes out.

## Honest limits

- The product data is scraped from a marketplace listing, not supplied by
  the shop. It is as accurate as that listing was on the day it was read.
- The Arabic product copy was machine-assisted and then reviewed, not
  written from scratch for every product.
- `qa_site.py` checks structure, links and overflow. The contrast and
  multi-width work lives in a separate harness, not here.
- This is one shop's catalogue, not a general-purpose tool. The shapes in
  `catalogue.py` are Toy City's shapes.

## Requirements

Python 3.11+, `requests`, `pillow`. The checks drive Chrome through
Playwright.
