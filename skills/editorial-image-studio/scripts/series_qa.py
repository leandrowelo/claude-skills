"""Series QA for an editorial shoot or illustration set.

Prints per-frame metrics, flags frames that drift from the series median,
and optionally writes a labelled contact sheet.

Usage:
    py series_qa.py <image|folder> [<image|folder> ...] [--sheet contact.jpg]
                    [--cols 4] [--thumb 480] [--json report.json]
                    [--tol-lum 22] [--tol-contrast 14] [--tol-sat 0.10] [--tol-warm 0.06]

Metrics (computed on a 512 px copy):
    lum       mean luminance 0-255 (Rec. 709)
    contrast  std of luminance
    black     1st percentile luminance  (lifted blacks > ~20, crushed < ~5)
    white     99th percentile luminance (clipped highlights ~255)
    sat       mean HSV saturation 0-1
    warm      (mean R - mean B) / 255, positive = warm, negative = cool
    palette   5 dominant colours (k-means), hex

A frame is flagged when a metric is further from the series median than its
tolerance. Tolerances are a starting point for a look-consistent series; a
deliberately mixed series (day + night) will flag by design.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff"}


def collect(paths):
    files = []
    for p in map(Path, paths):
        if p.is_dir():
            files += sorted(f for f in p.iterdir() if f.suffix.lower() in EXTS)
        elif p.suffix.lower() in EXTS:
            files.append(p)
    return files


def palette(arr, k=5, iters=12):
    px = arr.reshape(-1, 3).astype(np.float32)
    rng = np.random.default_rng(0)
    px = px[rng.choice(len(px), size=min(6000, len(px)), replace=False)]
    centers = px[rng.choice(len(px), size=k, replace=False)]
    for _ in range(iters):
        d = ((px[:, None, :] - centers[None, :, :]) ** 2).sum(-1)
        lab = d.argmin(1)
        for i in range(k):
            m = px[lab == i]
            if len(m):
                centers[i] = m.mean(0)
    counts = np.bincount(lab, minlength=k)
    order = counts.argsort()[::-1]
    return [("#%02x%02x%02x" % tuple(int(v) for v in centers[i]), round(counts[i] / len(px), 2)) for i in order]


def metrics(path):
    im = Image.open(path)
    w, h = im.size
    im = im.convert("RGB")
    small = im.copy()
    small.thumbnail((512, 512))
    a = np.asarray(small).astype(np.float32)
    lum = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    hsv = np.asarray(small.convert("HSV")).astype(np.float32)
    return {
        "file": str(path),
        "size": f"{w}x{h}",
        "megapixels": round(w * h / 1e6, 1),
        "lum": round(float(lum.mean()), 1),
        "contrast": round(float(lum.std()), 1),
        "black": round(float(np.percentile(lum, 1)), 1),
        "white": round(float(np.percentile(lum, 99)), 1),
        "sat": round(float(hsv[..., 1].mean() / 255), 3),
        "warm": round(float((a[..., 0].mean() - a[..., 2].mean()) / 255), 3),
        "palette": palette(np.asarray(small)),
    }


def flag(rows, tol):
    if len(rows) < 3:
        return
    med = {k: float(np.median([r[k] for r in rows])) for k in tol}
    for r in rows:
        r["flags"] = [
            f"{k} {'+' if r[k] > med[k] else '-'}{abs(r[k] - med[k]):.2f}"
            for k in tol
            if abs(r[k] - med[k]) > tol[k]
        ]
    return med


def sheet(rows, out, cols, thumb):
    thumbs = []
    for r in rows:
        im = Image.open(r["file"]).convert("RGB")
        im.thumbnail((thumb, thumb))
        thumbs.append(im)
    cell_w = thumb
    cell_h = max(t.height for t in thumbs) + 64
    n = len(thumbs)
    cols = min(cols, n)
    rows_n = (n + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cell_w + (cols + 1) * 12, rows_n * cell_h + (rows_n + 1) * 12), (24, 24, 24))
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype("arial.ttf", 14)
    except OSError:
        font = ImageFont.load_default()
    for i, (t, r) in enumerate(zip(thumbs, rows)):
        x = 12 + (i % cols) * (cell_w + 12)
        y = 12 + (i // cols) * (cell_h + 12)
        canvas.paste(t, (x + (cell_w - t.width) // 2, y))
        ty = y + cell_h - 58
        bad = bool(r.get("flags"))
        draw.text((x, ty), Path(r["file"]).name[:48], fill=(255, 120, 100) if bad else (230, 230, 230), font=font)
        draw.text((x, ty + 18), f"L{r['lum']:.0f} C{r['contrast']:.0f} S{r['sat']:.2f} W{r['warm']:+.2f}", fill=(170, 170, 170), font=font)
        for j, (hx, _) in enumerate(r["palette"]):
            draw.rectangle([x + j * 22, ty + 38, x + j * 22 + 18, ty + 52], fill=hx)
        if bad:
            draw.text((x + 120, ty + 38), "; ".join(r["flags"])[:40], fill=(255, 120, 100), font=font)
    canvas.save(out, quality=88)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--sheet")
    ap.add_argument("--json")
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--thumb", type=int, default=480)
    ap.add_argument("--tol-lum", type=float, default=22)
    ap.add_argument("--tol-contrast", type=float, default=14)
    ap.add_argument("--tol-sat", type=float, default=0.10)
    ap.add_argument("--tol-warm", type=float, default=0.06)
    args = ap.parse_args()

    files = collect(args.inputs)
    if not files:
        sys.exit("no images found")
    rows = [metrics(f) for f in files]
    med = flag(rows, {"lum": args.tol_lum, "contrast": args.tol_contrast, "sat": args.tol_sat, "warm": args.tol_warm})

    for r in rows:
        pal = " ".join(h for h, _ in r["palette"])
        status = "FLAG " + "; ".join(r["flags"]) if r.get("flags") else "ok"
        print(f"{Path(r['file']).name}  {r['size']}  lum {r['lum']}  contrast {r['contrast']}  "
              f"black {r['black']}  white {r['white']}  sat {r['sat']}  warm {r['warm']:+}  [{pal}]  {status}")
    if med:
        print("median  " + "  ".join(f"{k} {v:.2f}" for k, v in med.items()))
    small = [r for r in rows if r["megapixels"] < 3.5]
    if small:
        print(f"note: {len(small)} frame(s) under 3.5 MP; upscale 2x before print or large web use")
    if args.sheet:
        sheet(rows, args.sheet, args.cols, args.thumb)
        print(f"contact sheet: {args.sheet}")
    if args.json:
        Path(args.json).write_text(json.dumps({"frames": rows, "median": med}, indent=2))


if __name__ == "__main__":
    main()
