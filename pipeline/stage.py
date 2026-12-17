# -*- coding: utf-8 -*-
"""Stage the built site into a deploy folder of public files only.

Wrangler publishes everything in the folder it is pointed at, so it is never
pointed at the project. Copying is done in Python because PowerShell's
Copy-Item gives up part way through this set's long filenames and says nothing.
"""
import os, io, json, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(HERE, "site")
DST = os.path.join(ROOT, "deploy", "toycity-site")
NAME = "toycity-dec2026"

LONG = "\\\\?\\"


def cp(a, b):
    shutil.copyfile(LONG + os.path.abspath(a), LONG + os.path.abspath(b))


def main():
    if os.path.isdir(DST):
        shutil.rmtree(DST)
    os.makedirs(os.path.join(DST, "img"))

    n = {"html": 0, "asset": 0, "img": 0}
    for name in sorted(os.listdir(SRC)):
        p = os.path.join(SRC, name)
        if os.path.isdir(p):
            continue
        if name.endswith(".html"):
            cp(p, os.path.join(DST, name))
            n["html"] += 1
        elif name.endswith((".css", ".js", ".txt")):
            cp(p, os.path.join(DST, name))
            n["asset"] += 1
        else:
            print("  skipped, not a public file:", name)

    for name in sorted(os.listdir(os.path.join(SRC, "img"))):
        cp(os.path.join(SRC, "img", name), os.path.join(DST, "img", name))
        n["img"] += 1

    # /.wrangler matters: wrangler writes its own temp folder inside the
    # directory it is pointed at, and without this line it publishes it.
    with io.open(os.path.join(DST, ".assetsignore"), "w", newline="\n") as f:
        f.write("/wrangler.jsonc\n/.assetsignore\n/.wrangler\n/.wrangler/*\n")
    with io.open(os.path.join(DST, "wrangler.jsonc"), "w", newline="\n") as f:
        f.write(json.dumps({"name": NAME, "compatibility_date": "2026-12-01",
                            "assets": {"directory": "."}}, indent=2) + "\n")

    want_html = len([x for x in os.listdir(SRC) if x.endswith(".html")])
    want_img = len(os.listdir(os.path.join(SRC, "img")))
    print("staged %d html (wanted %d), %d images (wanted %d), %d css/js/txt"
          % (n["html"], want_html, n["img"], want_img, n["asset"]))
    if n["html"] != want_html or n["img"] != want_img:
        raise SystemExit("count mismatch — not safe to deploy")


if __name__ == "__main__":
    main()
