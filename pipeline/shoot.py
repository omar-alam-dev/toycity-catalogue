# -*- coding: utf-8 -*-
"""Screenshots of the built site, taken with headless Chrome.

The preview server has to be running on 8797 (the toycity-site launch entry).
Each shot is a real page in a real browser at the stated width.
"""
import os, subprocess, sys, shutil, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "shots")
BASE = "http://localhost:8797/"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

SHOTS = [
    ("en-home",            "index.html",                     1440, 1700),
    ("en-toys",            "toys.html",                      1440, 1500),
    ("en-district",        "d-arts-crafts.html",             1440, 1400),
    ("en-ages",            "ages.html",                      1440, 1000),
    ("en-age-empty",       "age-11-years-up.html",           1440, 900),
    ("en-gift",            "gift.html",                      1440, 1200),
    ("en-product",         "p-90-lacing-beads.html",         1440, 1250),
    ("en-product-nolink",  "p-ocean-soft-cloth-book-for-babies.html", 1440, 1250),
    ("en-saved-empty",     "saved.html",                     1440, 900),
    ("en-ordering",        "ordering.html",                  1440, 900),
    ("ar-home",            "ar-index.html",                  1440, 1700),
    ("ar-toys",            "ar-toys.html",                   1440, 1500),
    ("ar-gift",            "ar-gift.html",                   1440, 1200),
    ("ar-product",         "ar-p-2-in-1-rider-walker.html",  1440, 1250),
    ("ar-ages",            "ar-ages.html",                   1440, 1000),
    ("m-en-home",          "index.html",                     500, 1500),
    ("m-en-toys",          "toys.html",                      500, 1600),
    ("m-en-product",       "p-90-lacing-beads.html",         500, 1700),
    ("m-ar-home",          "ar-index.html",                  500, 1500),
    ("m-ar-gift",          "ar-gift.html",                   500, 1700),
    ("m-ar-toys",          "ar-toys.html",                   500, 1600),
    ("m-en-gift",          "gift.html",                      500, 1400),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    prof = tempfile.mkdtemp(prefix="tc-shoot-")
    try:
        for name, path, w, h in SHOTS:
            dst = os.path.join(OUT, "%s-%d.png" % (name, w))
            # Headless Chrome will not make a window narrower than about
            # 500px. Ask for 390 and it lays the page out at 500 and crops
            # the picture to 390, which looks exactly like a page running off
            # its screen when nothing of the sort is happening. Raising the
            # device pixel ratio does not help: the window stays in CSS
            # pixels. So the narrow shots are taken at 500, which is still
            # well under the 760px fold, and the true phone widths are
            # measured in a real 375px viewport instead of photographed.
            ww, wh = max(w, 500), h
            cmd = [CHROME, "--headless=new", "--disable-gpu",
                   "--hide-scrollbars", "--force-device-scale-factor=1",
                   "--user-data-dir=" + prof,
                   "--window-size=%d,%d" % (ww, wh),
                   "--virtual-time-budget=4000",
                   "--screenshot=" + dst, BASE + path]
            subprocess.run(cmd, timeout=120,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            ok = os.path.exists(dst) and os.path.getsize(dst) > 2000
            print("%-20s %s %s" % (name, "ok" if ok else "FAILED",
                                   os.path.getsize(dst) if ok else ""))
    finally:
        shutil.rmtree(prof, ignore_errors=True)


if __name__ == "__main__":
    main()
