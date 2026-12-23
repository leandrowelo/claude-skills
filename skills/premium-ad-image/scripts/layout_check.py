"""Layout check for ad and hero images.

Draws the layout's overlays on a scaled copy of the image and prints, per zone,
mean luminance, luminance spread (std) and detail (mean edge strength), so a
subject hidden behind the copy or the form is caught before the image goes
into the design.

Usage:
    py layout_check.py image.jpg --zones zones.json --out preview.png [--scrim 0.5]

zones.json:
    {
      "zones": [
        {"name": "copy",  "box": [0.04, 0.48, 0.57, 0.93], "role": "text"},
        {"name": "card",  "box": [0.64, 0.48, 0.96, 0.93], "role": "card"},
        {"name": "stage", "box": [0.00, 0.08, 1.00, 0.46], "role": "stage"}
      ]
    }

box = x0, y0, x1, y1 as fractions of the image. role:
    text   white copy will sit here: must be calm and mid-dark
    card   an opaque UI card covers it: drawn, not judged
    stage  stays visible: the subject should live here

--scrim simulates a navy gradient behind the copy (0 = none) so the text zone
is judged as the page will show it.

Exit code 1 when a check fails, 0 otherwise.
"""
import argparse
import json
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageStat

NAVY = (14, 22, 43)


def zone_stats(gray, edges, box):
    w, h = gray.size
    x0, y0, x1, y1 = box
    rect = (int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))
    g = ImageStat.Stat(gray.crop(rect))
    e = ImageStat.Stat(edges.crop(rect))
    return {"lum": round(g.mean[0], 1), "spread": round(g.stddev[0], 1), "detail": round(e.mean[0], 1)}


def apply_scrim(img, box, strength):
    if strength <= 0:
        return img
    w, h = img.size
    x0, y0, x1, y1 = box
    mask = Image.new("L", (w, h), 0)
    px = mask.load()
    cx0, cx1 = int(x0 * w), int(min(1.0, x1 + 0.1) * w)
    for x in range(w):
        fx = 1.0 if x <= cx0 else max(0.0, 1 - (x - cx0) / max(1, cx1 - cx0))
        a = int(255 * strength * fx)
        for y in range(int(y0 * h * 0.8), h):
            px[x, y] = a
    layer = Image.new("RGB", (w, h), NAVY)
    return Image.composite(layer, img, mask)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--zones", required=True)
    ap.add_argument("--out")
    ap.add_argument("--scrim", type=float, default=0.0)
    a = ap.parse_args()

    zones = json.load(open(a.zones, encoding="utf-8"))["zones"]
    img = Image.open(a.image).convert("RGB")
    img = img.resize((960, round(img.height * 960 / img.width)), Image.LANCZOS)
    text_zones = [z for z in zones if z["role"] == "text"]
    judged = img
    for z in text_zones:
        judged = apply_scrim(judged, z["box"], a.scrim)

    gray = judged.convert("L")
    edges = gray.filter(ImageFilter.FIND_EDGES)
    whole = ImageStat.Stat(img.convert("L")).mean[0]

    results, fails = {}, []
    for z in zones:
        s = zone_stats(gray, edges, z["box"])
        results[z["name"]] = {"role": z["role"], **s}
        if z["role"] == "text":
            if not 40 <= s["lum"] <= 140:
                fails.append(f"{z['name']}: luminance {s['lum']} outside 40-140 under white text")
            if s["detail"] > 18:
                fails.append(f"{z['name']}: detail {s['detail']} > 18 (busy behind the copy)")
            if s["spread"] > 45:
                fails.append(f"{z['name']}: spread {s['spread']} > 45 (hard light/dark edges behind the copy)")
    stage = [results[z["name"]] for z in zones if z["role"] == "stage"]
    covered = [results[z["name"]] for z in zones if z["role"] in ("text", "card")]
    if stage and covered:
        cov_detail = max(c["detail"] for c in covered)
        ratio = stage[0]["detail"] / max(0.1, cov_detail)
        results["_stage_vs_covered_detail"] = round(ratio, 2)
        if ratio < 1.5:
            fails.append(f"stage detail is only {ratio:.2f}x the busiest covered zone: the subject is behind the copy or the card")
    results["_image_mean_luminance"] = round(whole, 1)

    if a.out:
        prev = judged.copy()
        d = ImageDraw.Draw(prev, "RGBA")
        w, h = prev.size
        for z in zones:
            x0, y0, x1, y1 = z["box"]
            r = (x0 * w, y0 * h, x1 * w, y1 * h)
            if z["role"] == "card":
                d.rectangle(r, fill=(239, 233, 229, 255))
            elif z["role"] == "text":
                lh = (r[3] - r[1]) / 7
                for i in range(4):
                    y = r[1] + i * lh * 1.1
                    d.rectangle((r[0], y, r[0] + (r[2] - r[0]) * (0.95 - 0.12 * (i % 2)), y + lh * 0.7), fill=(255, 255, 255, 200))
            else:
                d.rectangle(r, outline=(255, 210, 0, 255), width=2)
        prev.save(a.out)

    print(json.dumps(results, indent=1))
    for f in fails:
        print("FAIL", f)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
