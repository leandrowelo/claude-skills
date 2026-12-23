#!/usr/bin/env python3
"""Collect award-winning website references from Awwwards for a reference board.

Usage:
  python awwwards_refs.py list [sotd|sotm|soty|<category-path>] [--limit 40]
      Prints site slugs (plus live URL and description with --details).
      Category examples: nonprofit, education, architecture, business-corporate,
      design-agencies, culture-education, health, technology.

  python awwwards_refs.py fetch <out_dir> <slug> [<slug> ...] [--per-site 4]
      Downloads each site's Awwwards gallery images (hero + key sections),
      writes manifest.json (slug, title, live url, description, image files)
      and contact-sheet.jpg (one row per site) if Pillow is installed.

The gallery images are the screenshots curated by Awwwards for each winning site.
They are much better than headless screenshots of live sites, which usually catch
preloaders and cookie banners. Use them only as internal references.
"""
import json
import os
import re
import sys
import urllib.request
from html import unescape

UA = {"User-Agent": "Mozilla/5.0 (reference-board research)"}
BASE = "https://www.awwwards.com"
LISTS = {
    "sotd": "/websites/sites_of_the_day/",
    "sotm": "/websites/sites_of_the_month/",
    "soty": "/websites/sites_of_the_year/",
}
IMG_RE = re.compile(
    r"https://assets\.awwwards\.com/awards/(?:submissions|element|sites_of_the_day)/"
    r"[^\"'\s)]+?\.(?:jpg|jpeg|png|webp)"
)


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def list_sites(kind, limit=40, details=False):
    path = LISTS.get(kind, f"/websites/{kind.strip('/')}/")
    html = get(BASE + path).decode("utf-8", "ignore")
    slugs = []
    for s in re.findall(r'href="/sites/([^"/?#]+)"', html):
        if s not in slugs:
            slugs.append(s)
    slugs = slugs[:limit]
    out = []
    for s in slugs:
        row = {"slug": s}
        if details:
            row.update(site_info(s, images=False))
        out.append(row)
    print(json.dumps(out, indent=1, ensure_ascii=False))


def site_info(slug, images=True):
    html = get(f"{BASE}/sites/{slug}").decode("utf-8", "ignore")
    title = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)"', html)
    live = None
    for m in re.finditer(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(.*?)</a>', html, re.S):
        if "visit" in re.sub("<[^>]+>", "", m.group(2)).lower() and "awwwards" not in m.group(1):
            live = m.group(1)
            break
    info = {
        "title": unescape(re.sub("<[^>]+>", "", title.group(1)).strip()) if title else slug,
        "url": live,
        "description": unescape(desc.group(1)) if desc else "",
    }
    if images:
        seen = []
        for u in IMG_RE.findall(html):
            if u not in seen:
                seen.append(u)
        info["images"] = seen
    return info


def fetch(out_dir, slugs, per_site=4):
    os.makedirs(out_dir, exist_ok=True)
    infos = {s: site_info(s) for s in slugs}
    # Images shared by several site pages are Awwwards' own promo banners: drop them.
    counts = {}
    for i in infos.values():
        for u in i["images"]:
            counts[u] = counts.get(u, 0) + 1
    manifest = []
    for s, i in infos.items():
        imgs = [u for u in i["images"] if counts[u] == 1 or len(slugs) == 1][:per_site]
        files = []
        for n, u in enumerate(imgs, 1):
            ext = u.rsplit(".", 1)[-1]
            fn = os.path.join(out_dir, f"{s}-{n}.{ext}")
            try:
                with open(fn, "wb") as fh:
                    fh.write(get(u))
                files.append(fn)
            except Exception as e:  # keep going on a single failed image
                print(f"warn: {u}: {e}", file=sys.stderr)
        manifest.append({"slug": s, "title": i["title"], "url": i["url"],
                         "description": i["description"], "files": files})
    with open(os.path.join(out_dir, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=1, ensure_ascii=False)
    try:
        from PIL import Image, ImageDraw
        W, H = 420, 315
        sheet = Image.new("RGB", (W * per_site, H * len(manifest)), "white")
        d = ImageDraw.Draw(sheet)
        for r, m in enumerate(manifest):
            for c, f in enumerate(m["files"]):
                im = Image.open(f).convert("RGB")
                im.thumbnail((W, H))
                sheet.paste(im, (c * W, r * H))
            d.rectangle([0, r * H, 200, r * H + 20], fill="black")
            d.text((4, r * H + 4), m["slug"][:30], fill="white")
        sheet.save(os.path.join(out_dir, "contact-sheet.jpg"), quality=85)
    except ImportError:
        pass
    print(json.dumps(manifest, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("list", "fetch"):
        print(__doc__)
        sys.exit(1)
    if a[0] == "list":
        kind = a[1] if len(a) > 1 and not a[1].startswith("--") else "sotd"
        limit = int(a[a.index("--limit") + 1]) if "--limit" in a else 40
        list_sites(kind, limit, details="--details" in a)
    else:
        per = int(a[a.index("--per-site") + 1]) if "--per-site" in a else 4
        rest = [x for x in a[2:] if not x.startswith("--") and not x.isdigit()]
        fetch(a[1], rest, per)
