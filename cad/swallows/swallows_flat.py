"""Origami swallows key holder (3 birds on a branch, 4 hooks): flat 2D drawing from the owner's GPT picture.

    python cad/swallows/swallows_flat.py PICTURE.webp OUTDIR [--width 250]

The picture stays out of git (AI image). Steps: foreground mask (not white) -> each bird = mask inside a lasso
polygon measured by eye on 4x crops (straight tail edges continued through the branch), branch = the rest of the
mask, picture hooks erased and replaced by our 8 mm J hooks. Writes flat.png (final colours), overlay.png
(drawing over the picture) and shapes.json (mm, y up) for the 3D step.
"""
import argparse
import json
import os

import contourpy
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from shapely.geometry import Point, Polygon, box, mapping
from shapely.ops import unary_union

# lasso polygons in picture pixels (2000 x 1125 picture), y down
LASSO = {
    "bird_left": [(280, 265), (520, 210), (745, 365), (915, 440), (855, 505), (810, 600), (740, 660), (700, 686),
                  (603, 688), (588, 695), (541, 795), (440, 1010), (300, 1010), (458, 800), (480, 776), (531, 687), (536, 670),
                  (470, 640)],
    "bird_mid": [(938, 455), (1000, 418), (1065, 425), (1150, 520), (1232, 635), (1300, 735), (1462, 960),
                 (1462, 1010), (1365, 1010), (1180, 746), (1140, 729), (1055, 703), (1000, 650), (935, 560)],
    "bird_right": [(1190, 300), (1250, 235), (1340, 200), (1495, 75), (1750, 100), (1595, 280), (1470, 415),
                   (1745, 755), (1745, 775), (1615, 775), (1503, 528), (1440, 503), (1385, 488), (1290, 430),
                   (1262, 360)],
}
# picture hooks to erase (x0, y0, x1, y1) and our hook centres (x px, y of the branch underside px)
HOOK_ERASE = [(675, 764, 720, 870), (880, 792, 922, 895), (1090, 850, 1132, 960), (1355, 727, 1385, 830)]
HOOKS = [(697, 755), (900, 785), (1112, 845), (1408, 738)]
HOOK_W, HOOK_DROP = 8.0, 20.0          # mm: stem width, drop below the branch (flat view of the J)
WALL = [(640, 560), (1400, 400)]       # hidden keyhole slots in the back (picture px): left and right bird bodies


def mask_to_polys(m):
    gen = contourpy.contour_generator(z=m.astype(float), fill_type=contourpy.FillType.OuterOffset)
    pts, offs = gen.filled(0.5, 1.5)
    out = []
    for p, o in zip(pts, offs):
        rings = [p[o[j]:o[j + 1]] for j in range(len(o) - 1)]
        if len(rings[0]) < 4:
            continue
        P = Polygon(rings[0], [r for r in rings[1:] if len(r) >= 4]).buffer(0)
        if P.area > 20:
            out.append(P)
    return unary_union(out)


def build(pic, width_mm):
    a = np.asarray(Image.open(pic).convert("RGB")).astype(float)
    fg = ndi.gaussian_filter((a.min(2) < 228).astype(float), 1.2) > 0.5
    fg = ndi.binary_fill_holes(fg)
    ys, xs = np.nonzero(fg)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    S = width_mm / (x1 - x0)                              # mm per px
    FG = mask_to_polys(fg).simplify(0.4)
    birds = {k: FG.intersection(Polygon(v)).buffer(0) for k, v in LASSO.items()}
    allb = unary_union(list(birds.values()))
    branch = FG.difference(allb).difference(unary_union([box(*b) for b in HOOK_ERASE]))
    branch = unary_union([g for g in getattr(branch, "geoms", [branch]) if g.area > 400]).buffer(-5).buffer(5)
    branch = unary_union([g for g in getattr(branch, "geoms", [branch]) if g.area > 400])
    hooks = []
    for cx, yb in HOOKS:
        w, d = HOOK_W / S, HOOK_DROP / S
        hooks.append(unary_union([box(cx - w / 2, yb - 8, cx + w / 2, yb + d - w / 2), Point(cx, yb + d - w / 2).buffer(w / 2, 24)]))
    branch_only = branch
    branch = unary_union([branch] + hooks)
    return dict(S=S, origin=(x0, y1), size=(x1 - x0, y1 - y0), birds=birds, branch=branch, hooks=hooks,
                branch_only=branch_only, fg=FG)


def draw(geoms_cols, size, out, bg=None, scale=1.0, outline=None):
    im = bg.copy() if bg is not None else Image.new("RGB", size, (236, 232, 224))
    d = ImageDraw.Draw(im, "RGBA")
    for g, col in geoms_cols:
        for p in getattr(g, "geoms", [g]):
            if p.is_empty:
                continue
            d.polygon([(x * scale, y * scale) for x, y in p.exterior.coords], fill=col, outline=outline)
            for r in p.interiors:
                d.polygon([(x * scale, y * scale) for x, y in r.coords], fill=(236, 232, 224) if bg is None else None)
    im.save(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("picture"); ap.add_argument("outdir"); ap.add_argument("--width", type=float, default=250.0)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    R = build(a.picture, a.width)
    ref = Image.open(a.picture).convert("RGB")
    BR, GO = (110, 74, 40, 255), (214, 178, 92, 255)
    draw([(R["branch"], BR)] + [(g, GO) for g in R["birds"].values()], ref.size, os.path.join(a.outdir, "flat.png"),
         outline=(60, 40, 20))
    im = Image.open(os.path.join(a.outdir, "flat.png")); d = ImageDraw.Draw(im)
    for x, y in WALL:
        r = 5 / R["S"]
        d.ellipse([x - r, y - r, x + r, y + r], outline=(40, 40, 40), width=3)
    im.save(os.path.join(a.outdir, "flat.png"))
    draw([(R["branch"], (0, 120, 255, 110))] + [(g, (255, 0, 60, 90)) for g in R["birds"].values()], ref.size,
         os.path.join(a.outdir, "overlay.png"), bg=ref)
    S, (ox, oy) = R["S"], R["origin"]
    tomm = lambda g: mapping(__import__("shapely.affinity", fromlist=["x"]).affine_transform(g, [S, 0, 0, -S, -ox * S, oy * S]))
    json.dump({"branch": tomm(R["branch"]), **{k: tomm(g) for k, g in R["birds"].items()}},
              open(os.path.join(a.outdir, "shapes.json"), "w"))
    W, H = R["size"][0] * S, R["size"][1] * S
    print(f"scale {S:.4f} mm/px, size {W:.1f} x {H:.1f} mm (hooks included below)")
    for k, g in R["birds"].items():
        print(k, "parts", len(getattr(g, 'geoms', [g])), f"area {g.area * S * S:.0f} mm2")
    print("branch parts", len(getattr(R["branch"], "geoms", [R["branch"]])))


if __name__ == "__main__":
    main()
