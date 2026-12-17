# -*- coding: utf-8 -*-
"""Toy City — static checks over every generated page.

Not a substitute for the browser work; this catches the things a browser pass
would never notice, like one dead link among four thousand.
"""
import io, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "site")

fails = []
notes = []


def fail(m):
    fails.append(m)


def listing():
    for n in sorted(os.listdir(SITE)):
        if n.endswith(".html"):
            yield n


def read(n):
    with io.open("\\\\?\\" + os.path.abspath(os.path.join(SITE, n)),
                 encoding="utf-8") as f:
        return f.read()


pages = list(listing())
have = set(pages) | {n for n in os.listdir(SITE) if not n.endswith(".html")}
imgs = set(os.listdir(os.path.join(SITE, "img")))

hrefs = collections.Counter()
dead = collections.Counter()
hashonly = collections.Counter()
missing_img = collections.Counter()
nolang = []
noalt = []

for n in pages:
    s = read(n)
    if '<html lang=' not in s:
        nolang.append(n)
    for m in re.finditer(r'(?:href|src)="([^"]+)"', s):
        v = m.group(1)
        if v.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
            continue
        if v == "#":
            hashonly[n] += 1
            continue
        if v.startswith("#"):
            continue
        path, _, _q = v.partition("?")
        path = path.split("#")[0]
        if not path:
            continue
        hrefs[path] += 1
        if path.startswith("img/"):
            if path[4:] not in imgs:
                missing_img[path] += 1
        elif path not in have:
            dead[path] += 1
    for m in re.finditer(r"<img\b[^>]*>", s):
        if 'alt=' not in m.group(0):
            noalt.append((n, m.group(0)[:60]))

if dead:
    fail("dead links: %s" % dict(dead))
if hashonly:
    fail("href=\"#\" placeholders on %d pages (%d links)"
         % (len(hashonly), sum(hashonly.values())))
if missing_img:
    fail("missing images: %s" % dict(missing_img))
if nolang:
    fail("no lang attribute: %s" % nolang[:5])
if noalt:
    fail("%d <img> without alt, e.g. %s" % (len(noalt), noalt[0]))

# Every product page must be reachable, in both languages.
sys.path.insert(0, HERE)
import catalogue as C
import build_site as B

shop, products = C.load(B.VERIFY)
for p in products:
    for loc in ("en", "ar"):
        f = B.u(B.page(p["id"]), loc)
        if f not in have:
            fail("missing product page %s" % f)
        elif hrefs.get(f, 0) == 0:
            fail("orphan product page %s" % f)

# Nothing anywhere may print a figure the shop has not confirmed.
for n in pages:
    s = read(n)
    if "90 Lacing" in s or "96 colorful" in s or "٩٠ " in s and "خرز" in s:
        fail("withheld bead count still printed in %s" % n)

# The age rule, checked against the pages rather than the data.
rw = [p for p in products if p["id"] == "2-in-1-rider-walker"][0]
if rw["bands"] != ["1-2-years"]:
    fail("rider walker bands are %s" % rw["bands"])
for sl in ("8-10-years", "11-years-up", "5-7-years", "3-4-years"):
    s = read("age-%s.html" % sl)
    if 'data-id="2-in-1-rider-walker"' in s:
        fail("rider walker appears on age-%s" % sl)

mins = [p for p in products if p["age_kind"] == "min"]
for p in mins:
    if len(p["bands"]) != 1:
        fail("minimum-only product %s spans %d bands" % (p["id"], len(p["bands"])))

# The age arithmetic the ruler prints, checked end to end.
stated = sum(1 for p in products if p["age_kind"] != "none")
nostated = sum(1 for p in products if p["age_kind"] == "none")
bandtotal = sum(C.counts_by_band(products).values())
spans = [p for p in products if len(p["bands"]) > 1]
if stated + nostated != len(products):
    fail("ages: %d stated + %d none != %d products"
         % (stated, nostated, len(products)))
if bandtotal != stated + sum(len(p["bands"]) - 1 for p in spans):
    fail("band total %d does not follow from %d stated and %d multi-band"
         % (bandtotal, stated, len(spans)))
for n in ("ages.html", "ar-ages.html", "index.html", "ar-index.html"):
    if bandtotal != stated and 'class="note tally"' not in read(n):
        fail("%s shows band totals that differ from the headline with no "
             "line explaining it" % n)

# No title may repeat the brand printed beside it.
for p in products:
    b = (p.get("brand") or "").strip()
    if not b:
        continue
    for key in ("short", "short_ar"):
        if p[key].lower().startswith(b.lower()) and p[key] != p["name"] \
                and p[key] != p["name_ar"]:
            fail("%s still leads with its brand: %s" % (p["id"], p[key]))

# The gift finder must never ship a count of nought.
for n in ("gift.html", "ar-gift.html"):
    s = read(n)
    if re.search(r'<span data-n>(0|٠)</span>', s):
        fail("%s ships a result count of 0 before any question is answered" % n)
    if "data-said" in s and re.search(r'data-name-bands="[^"]*"></span>', s):
        fail("%s ships an empty said line" % n)

# Every page with a filter rail carries the phone's Filters button.
for n in pages:
    s = read(n)
    if 'class="rail"' in s and "data-rail-toggle" not in s:
        fail("%s has a filter rail with no Filters toggle" % n)

notes.append("%d pages, %d products, %d photographs" % (len(pages), len(products), len(imgs)))
notes.append("ages: %d stated + %d not stated = %d; bars total %d "
             "(%d toy with a multi-band range)"
             % (stated, nostated, len(products), bandtotal, len(spans)))
notes.append("titles with the brand printed twice: 0 of %d"
             % sum(1 for p in products if p.get("brand")))
notes.append("%d distinct internal targets, all resolve" % len(hrefs))
notes.append("minimum-only ages: %d, each in exactly one band" % len(mins))
notes.append("Wakilni links shown as product links: %d of %d"
             % (sum(1 for p in products if p["buy"]), len(products)))

for n in notes:
    print("  " + n)
if fails:
    print("\n%d FAILURES" % len(fails))
    for f in fails:
        print("  x " + f)
    sys.exit(1)
print("\nall checks pass")
