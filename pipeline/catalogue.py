# -*- coding: utf-8 -*-
"""Toy City — the catalogue, read once and corrected once.

Everything the site shows comes through here, so a rule about the data lives in
one place. Three things happen:

1.  The 173 product records are read out of toycity_data/products.json exactly
    as they were imported. No product is dropped and none is invented.

2.  Two corrections the shop's own owner has to settle are applied, and both
    are recorded in DATA-REVIEW.md rather than quietly fixed.

3.  Age is re-derived from the manufacturer's words, because the imported
    `bands` field read a stated minimum as suitability for every age above it.
    An 18-month push-along was therefore sitting in the 11+ filter.

The age rule, in full:

    A stated age is either a RANGE the manufacturer actually gave ("1-5 years")
    or a MINIMUM only ("18+ months", "3+ years", "From birth"). A range covers
    every band it overlaps. A minimum covers the one band its minimum falls in,
    and nothing above it: a missing maximum is not a statement that the toy
    suits an eleven-year-old, so the site does not make that statement either.
    A toy with no stated age gets no band and is never given one.
"""
import json, io, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "toycity_data")
PUB = os.path.join(ROOT, "toycity_pub")

# ── the district code ────────────────────────────────────────────────────────
# Four colours measured off Toy City's own logo, four tuned into the same
# lightness and chroma band so no district shouts over another. A colour means
# one district across the whole site and never anything else.
DISTRICT = {
    "Building Toys":     "#185490",
    "Arts & Crafts":     "#C79A0B",
    "Activity Toys":     "#30783C",
    "Dolls & Playsets":  "#C03030",
    "Board Games":       "#1C7A77",
    "Dolls & Figurines": "#8A3A6B",
    "Books":             "#C4621B",
    "Baby Accessories":  "#44566B",
}
AR_DISTRICT = {
    "Building Toys":     "ألعاب البناء",
    "Arts & Crafts":     "الفنون والأشغال",
    "Activity Toys":     "ألعاب الحركة",
    "Dolls & Playsets":  "الدمى والمجموعات",
    "Board Games":       "ألعاب الطاولة",
    "Dolls & Figurines": "الدمى والمجسّمات",
    "Books":             "الكتب",
    "Baby Accessories":  "مستلزمات الرضّع",
}

# ── the age bands, in months ─────────────────────────────────────────────────
# The Arabic labels say the range in words rather than with a dash. A dash
# between two Arabic-Indic numbers is a bidi neutral: it takes the line's
# right-to-left direction and lays the two numbers out backwards, so "٠–١٢
# شهرًا" renders as "١٢–٠ شهرًا". An LTR isolate does not fix it in Chrome.
# "من ٣ إلى ٤ سنوات" is how the range would be said anyway.
BANDS = [
    ("0-12-months", "0–12 months", "حتى ١٢ شهرًا",         0,   11),
    ("1-2-years",   "1–2 years",   "سنة إلى سنتين",        12,  35),
    ("3-4-years",   "3–4 years",   "من ٣ إلى ٤ سنوات",     36,  59),
    ("5-7-years",   "5–7 years",   "من ٥ إلى ٧ سنوات",     60,  95),
    ("8-10-years",  "8–10 years",  "من ٨ إلى ١٠ سنوات",    96,  131),
    ("11-years-up", "11+ years",   "١١ سنة فأكثر",         132, 10 ** 6),
]
BAND_SLUGS = [b[0] for b in BANDS]

# ── the two corrections ──────────────────────────────────────────────────────
# Both are the owner's to settle. Until he does, the site must not print a
# figure it cannot stand behind.
CORRECTIONS = {
    "90-lacing-beads": {
        "name": "Lacing Beads",
        "name_ar": "خرز للتخريط",
        # The imported description carried "96 colorful beads" while the title
        # said 90. Neither number can be published until the shop confirms the
        # count, so the quantity comes out of the sentence and the sentence
        # says nothing it cannot support.
        "description": (
            "Classic World Bead Stringing Set is suitable for ages 3 and up and "
            "includes colorful beads for making necklaces and bracelets. "
            "Children can practice hand eye coordination and fine motor skills "
            "while enjoying creative play. Perfect for imaginative jewellery "
            "making, this set encourages patience, concentration, and artistic "
            "expression."
        ),
        "why": "Title said 90 beads, description said 96. Quantity withheld.",
    },
}

PRICE_BANDS = [
    ("under-20", "Under $20",  "أقل من ٢٠ دولارًا",          0,      19.999),
    ("20-50",    "$20 – $50",  "من ٢٠ إلى ٥٠ دولارًا",      20,     50),
    ("50-100",   "$50 – $100", "من ٥٠ إلى ١٠٠ دولار",       50.01,  100),
    ("over-100", "Over $100",  "أكثر من ١٠٠ دولار",          100.01, 10 ** 6),
]


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", (s or "").lower())).strip("-")


def parse_age(raw):
    """Return (kind, min_months, max_months). kind is 'none', 'min' or 'range'."""
    s = (raw or "").strip()
    if not s:
        return "none", None, None
    low = s.lower()
    if low.startswith("from birth") or low == "newborn":
        return "min", 0, None
    m = re.match(r"^(\d+)\s*-\s*(\d+)\s*(month|year)", low)
    if m:
        a, b, unit = int(m.group(1)), int(m.group(2)), m.group(3)
        mul = 1 if unit == "month" else 12
        return "range", a * mul, b * mul
    m = re.match(r"^(\d+)\s*\+?\s*(month|year)", low)
    if m:
        a, unit = int(m.group(1)), m.group(2)
        return "min", a * (1 if unit == "month" else 12), None
    return "none", None, None


def bands_for(kind, lo, hi):
    if kind == "none":
        return []
    if kind == "min":
        for sl, _en, _ar, blo, bhi in BANDS:
            if blo <= lo <= bhi:
                return [sl]
        return []
    out = []
    for sl, _en, _ar, blo, bhi in BANDS:
        if lo <= bhi and hi >= blo:
            out.append(sl)
    return out


def age_label(kind, lo, hi, loc):
    """What the site is allowed to print about age."""
    if kind == "none":
        return ""
    if kind == "range":
        a, b = _amount(lo, loc), _amount(hi, loc)
        if loc == "en":
            # "1–5 years", not "1 year – 5 years": where both ends carry the
            # same unit, English says it once, at the end.
            ua, ub = a.split(" ", 1), b.split(" ", 1)
            if len(ua) == 2 and len(ub) == 2 and ua[1].rstrip("s") == ub[1].rstrip("s"):
                return "%s–%s %s" % (ua[0], ub[0], ub[1])
            return "%s – %s" % (a, b)
        return "من %s إلى %s" % (a, b)
    if lo == 0:
        return "From birth" if loc == "en" else "من الولادة"
    return ("From %s" % _amount(lo, loc)) if loc == "en" else ("من %s" % _amount(lo, loc))


def _amount(months, loc):
    if months < 24 and months % 12 != 0:
        n, unit = months, ("months" if loc == "en" else "شهرًا")
    else:
        n = months // 12
        if loc == "en":
            unit = "year" if n == 1 else "years"
        else:
            # Arabic counts one and two in the noun itself: "سنة", "سنتين",
            # never "١ سنة". The digit is dropped with them.
            if n == 1:
                return "سنة"
            if n == 2:
                return "سنتين"
            unit = "سنوات" if 3 <= n <= 10 else "سنة"
    s = str(n)
    if loc == "ar":
        s = arabic_digits(s)
    return "%s %s" % (s, unit)


def arabic_digits(s):
    return (s or "").translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩"))


def money(v, loc="en"):
    if v in (None, ""):
        return ""
    v = float(v)
    s = "$%d" % v if abs(v - round(v)) < 0.005 else "$%.2f" % v
    return arabic_digits(s) if loc == "ar" else s


def price_band(v):
    v = float(v)
    for sl, _en, _ar, lo, hi in PRICE_BANDS:
        if lo <= v <= hi:
            return sl
    return PRICE_BANDS[-1][0]


#: Arabic words that may not be left dangling at the end of a title once the
#: attributive phrase after them is taken out.
_DANGLING = ("من", "مع", "في", "و", "ذو", "ذات", "بـ")


def _without_arabic_brand(name, b):
    """Arabic puts the brand inside the sentence, not in front of it.

    "جرّافة CAT ببزّالة من Bruder، مقياس ١:١٦" reads "a CAT bulldozer with a
    ripper, by Bruder". The phrase is attributive and the sentence stands
    without it, so where the card already prints Bruder on the line above,
    the phrase comes out. Anything that would leave the line ending on a
    preposition, or leave almost nothing, is left exactly as written.
    """
    pat = re.compile(r"\s*من\s+" + re.escape(b) + r"(?=[\s،,]|$)")
    if not pat.search(name):
        return name
    out = pat.sub("", name, count=1)
    out = re.sub(r"\s{2,}", " ", out).strip(" ،,—–-")
    if len(out) < 6:
        return name
    if out.split()[-1].strip("،,.") in _DANGLING:
        return name
    return out


def without_brand(name, brand):
    """The title as it reads when the brand is already printed beside it.

    104 of the 116 branded titles in this catalogue begin with their own
    brand, and every card and product page prints the brand on its own line
    just above the title, so the brand arrives twice: "Bruder / Bruder CAT
    Bulldozer". This drops the leading copy for display only. The record's
    own name, the page title, the breadcrumb and the search text all keep
    the full name, so nothing about the product's identity is lost and a
    search for "bruder" still finds it.
    """
    b = (brand or "").strip()
    if not b or not name:
        return name
    if name[:len(b)].lower() != b.lower():
        return _without_arabic_brand(name, b)
    rest = name[len(b):].lstrip(" —–-,:،")
    # Never leave a title that is only the brand, a model number, or nothing.
    if len(rest) < 3:
        return name
    return rest


def load(verify_path=None):
    with io.open(os.path.join(DATA, "products.json"), encoding="utf-8") as f:
        raw = json.load(f)
    shop, products = raw["shop"], raw["products"]

    with io.open(os.path.join(DATA, "products_ar.json"), encoding="utf-8") as f:
        ar = {k: v for k, v in json.load(f).items() if isinstance(v, dict)}

    verified = None
    if verify_path and os.path.exists(verify_path):
        with io.open(verify_path, encoding="utf-8") as f:
            v = json.load(f)
        verified = {r["id"]: r for r in v["rows"]}

    shots = None
    p = os.path.join(DATA, "shot_quality.json")
    if os.path.exists(p):
        with io.open(p, encoding="utf-8") as f:
            shots = set(json.load(f)["cutouts"])

    out = []
    for p in products:
        q = dict(p)
        fix = CORRECTIONS.get(q["id"])
        if fix:
            q["name"] = fix["name"]
            q["description"] = fix["description"]
            q["corrected"] = fix["why"]
        kind, lo, hi = parse_age(q.get("age"))
        q["age_kind"] = kind
        q["age_min"] = lo
        q["age_max"] = hi
        q["bands"] = bands_for(kind, lo, hi)
        q["age_en"] = age_label(kind, lo, hi, "en")
        q["age_ar"] = age_label(kind, lo, hi, "ar")
        q["colour"] = DISTRICT.get(q["category"], "#44566B")
        q["dslug"] = slug(q["category"])
        q["pband"] = price_band(q.get("sale_price") or q["price"])
        q["cutout"] = (shots is None) or (q["id"] in shots)
        a = ar.get(q["id"], {}) or {}
        q["name_ar"] = (fix or {}).get("name_ar") or a.get("name") or q["name"]
        q["desc_ar"] = a.get("desc") or ""
        q["short"] = without_brand(q["name"], q.get("brand"))
        q["short_ar"] = without_brand(q["name_ar"], q.get("brand"))
        # The photograph, as a local filename under img/.
        base = (q.get("image") or "").rsplit("/", 1)[-1]
        q["img"] = base if base and os.path.exists(os.path.join(PUB, base)) else ""
        # The Wakilni destination, only where it was checked and matched.
        if verified is None:
            q["buy"] = q["source"]
            q["buy_ok"] = None
        else:
            r = verified.get(q["id"]) or {}
            q["buy_ok"] = bool(r.get("ok"))
            q["buy"] = q["source"] if r.get("ok") else ""
        out.append(q)
    return shop, out


def counts_by_category(products):
    c = {}
    for p in products:
        c[p["category"]] = c.get(p["category"], 0) + 1
    return sorted(c.items(), key=lambda kv: -kv[1])


def counts_by_band(products):
    c = {b: 0 for b in BAND_SLUGS}
    for p in products:
        for b in p["bands"]:
            c[b] += 1
    return c


if __name__ == "__main__":
    shop, ps = load()
    print("%d products, %d districts" % (len(ps), len(counts_by_category(ps))))
    cb = counts_by_band(ps)
    for sl, en, _ar, lo, hi in BANDS:
        print("  %-14s %3d" % (en, cb[sl]))
    print("  stated age: %d / %d"
          % (sum(1 for p in ps if p["age_kind"] != "none"), len(ps)))
    print("  minimum-only: %d, true ranges: %d"
          % (sum(1 for p in ps if p["age_kind"] == "min"),
             sum(1 for p in ps if p["age_kind"] == "range")))
    rw = [p for p in ps if p["id"] == "2-in-1-rider-walker"][0]
    print("  rider walker:", rw["age"], rw["age_en"], rw["bands"])
    lb = [p for p in ps if p["id"] == "90-lacing-beads"][0]
    print("  lacing beads:", lb["name"], "|", lb["name_ar"], "| 96 in desc:",
          "96" in lb["description"])
