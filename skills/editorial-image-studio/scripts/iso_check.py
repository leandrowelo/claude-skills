"""Isometric / flat-vector geometry check.

Measures how much of an illustration's edge structure follows a single
isometric projection (lines at 30°, 90° and 150°, plus 0° for ground
lines) and reports the dominant line angles. Mixed projections, wobbly
construction and freehand objects dragged into an isometric scene show up
as a low "iso share" and extra peaks at odd angles.

Usage:
    py iso_check.py <image|folder> [...] [--tol 5] [--json out.json]

Output per image:
    iso_share   fraction of strong straight-edge pixels within ±tol of
                0°, 30°, 90°, 150° (the isometric family)
    peaks       the dominant line angles (deg) and their share
    verdict     ok / check / fail against calibrated thresholds

Calibration (2026-10-08, flat isometric brand illustrations):
    designer references: 0.67 (boxy scene), 0.51 (mixed), 0.29 (envelope
    with many diagonal flap edges)
    generated frames rejected for mixed projection: 0.24–0.45
The number depends on how boxy the subject is, so read it relatively:
compare candidates of the same brief with each other and with the
client's references. Verdict labels (ok >= 0.55, check 0.40–0.55,
fail < 0.40) are a hint, not a gate.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

EXTS = {".jpg", ".jpeg", ".png", ".webp"}
ISO_FAMILY = (0.0, 30.0, 90.0, 150.0)


def collect(paths):
    out = []
    for p in map(Path, paths):
        if p.is_dir():
            out += sorted(f for f in p.iterdir() if f.suffix.lower() in EXTS)
        elif p.suffix.lower() in EXTS:
            out.append(p)
    return out


def line_angles(path, size=1024):
    im = Image.open(path).convert("L")
    im.thumbnail((size, size))
    a = np.asarray(im).astype(np.float32)
    # Sobel gradients
    kx = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], np.float32)
    ky = kx.T
    gx = _conv(a, kx)
    gy = _conv(a, ky)
    mag = np.hypot(gx, gy)
    thr = max(40.0, np.percentile(mag, 97))
    m = mag >= thr
    # line direction is perpendicular to the gradient; fold to [0,180)
    ang = (np.degrees(np.arctan2(gy, gx)) + 90.0) % 180.0
    return ang[m], mag[m]


def _conv(a, k):
    from numpy.lib.stride_tricks import sliding_window_view
    pad = np.pad(a, 1, mode="edge")
    win = sliding_window_view(pad, (3, 3))
    return np.einsum("ijkl,kl->ij", win, k)


def analyse(path, tol):
    ang, w = line_angles(path)
    if len(ang) == 0:
        return {"file": str(path), "iso_share": 0.0, "peaks": [], "verdict": "fail"}
    d = np.min([np.abs(((ang - f + 90) % 180) - 90) for f in ISO_FAMILY], axis=0)
    iso_share = float(w[d <= tol].sum() / w.sum())
    hist, edges = np.histogram(ang, bins=36, range=(0, 180), weights=w)
    hist = hist / hist.sum()
    order = hist.argsort()[::-1][:5]
    peaks = [(float(edges[i] + 2.5), round(float(hist[i]), 3)) for i in sorted(order, key=lambda i: -hist[i])]
    verdict = "ok" if iso_share >= 0.55 else "check" if iso_share >= 0.40 else "fail"
    return {"file": str(path), "iso_share": round(iso_share, 3), "peaks": peaks, "verdict": verdict}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--tol", type=float, default=5.0)
    ap.add_argument("--json")
    args = ap.parse_args()
    files = collect(args.inputs)
    if not files:
        sys.exit("no images found")
    rows = [analyse(f, args.tol) for f in files]
    for r in rows:
        pk = ", ".join(f"{a:.0f}°:{s:.2f}" for a, s in r["peaks"])
        print(f"{Path(r['file']).name:40s} iso_share {r['iso_share']:.2f}  {r['verdict']:5s}  peaks {pk}")
    if args.json:
        Path(args.json).write_text(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
