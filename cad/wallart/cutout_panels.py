"""Line-art picture (black lines on white, one frame per panel) -> one-colour cut-out wall panels (STL per panel).

    python cad/wallart/cutout_panels.py picture.png --boxes "82,52,528,917;544,52,994,917;1009,52,1455,917" \
        --height 315 --thick 3 --out OUTDIR

The picture and its traces stay out of git (third-party / AI images). Steps per panel: dark mask (4x upsample + blur),
contours -> shapely, thicken lines to --min-line, drop specks, bridge every island to the frame-connected part with a
short bar, extrude --thick mm. Also writes a flat PNG preview (black on wall colour).
"""
import argparse
import json

import contourpy
import numpy as np
import trimesh
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from shapely.geometry import LineString, Polygon
from shapely.ops import nearest_points, unary_union


def trace_panel(g, box, mm_px, up=4, thr=128, blur=1.2):
    x0, y0, x1, y1 = box
    m = ndi.gaussian_filter(ndi.zoom(g[y0:y1, x0:x1], up, order=1), blur * up) < thr
    gen = contourpy.contour_generator(z=m.astype(float), fill_type=contourpy.FillType.OuterOffset)
    pts, offs = gen.filled(0.5, 1.5)
    polys = []
    H = (y1 - y0) * mm_px
    for p, o in zip(pts, offs):
        rings = [np.c_[p[o[j]:o[j + 1], 0] * mm_px / up, H - p[o[j]:o[j + 1], 1] * mm_px / up] for j in range(len(o) - 1)]
        if len(rings[0]) < 4:
            continue
        P = Polygon(rings[0], [r for r in rings[1:] if len(r) >= 4]).buffer(0)
        if P.area > 0.05:
            polys.append(P)
    return unary_union(polys)


def clean(U, min_line=0.8, min_island=1.0, bridge=1.2):
    # thicken only what is thinner than min_line (keeps the look of the thick lines)
    r = min_line / 2
    thin = U.difference(U.buffer(-r).buffer(r))
    U = unary_union([U, thin.buffer(r * 0.6)]).simplify(0.05).buffer(0)
    parts = sorted(getattr(U, "geoms", [U]), key=lambda p: -p.area)
    main, rest = parts[0], [p for p in parts[1:] if p.area >= min_island]
    bars = []
    while rest:
        rest.sort(key=lambda p: p.distance(main))
        p = rest.pop(0)
        a, b = nearest_points(p, main)
        bar = LineString([a, b]).buffer(bridge / 2, cap_style=1)
        bars.append(bar)
        main = unary_union([main, p, bar])
    # open/close by 0.02 mm: splits rings that touch in one point (they make non-manifold edges)
    main = main.buffer(0.02).buffer(-0.04).buffer(0.02)
    return main, len(parts) - 1, len(bars)


def extrude(P, thick):
    meshes = [trimesh.creation.extrude_polygon(q, thick) for q in getattr(P, "geoms", [P])]
    m = trimesh.util.concatenate(meshes)
    m.merge_vertices()
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--boxes", required=True, help="x0,y0,x1,y1;... frame outer boxes in picture pixels")
    ap.add_argument("--height", type=float, default=315.0, help="panel height in mm")
    ap.add_argument("--thick", type=float, default=3.0)
    ap.add_argument("--min-line", type=float, default=0.8)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    g = np.array(Image.open(a.image).convert("L")).astype(float)
    boxes = [tuple(int(v) for v in b.split(",")) for b in a.boxes.split(";")]
    mm_px = a.height / max(b[3] - b[1] for b in boxes)
    k, gap = 4, 12
    W = sum((b[2] - b[0]) * mm_px for b in boxes) + gap * (len(boxes) + 1)
    img = Image.new("RGB", (int(W * k), int((a.height + 2 * gap) * k)), (225, 214, 196))
    d = ImageDraw.Draw(img)
    ox = gap
    report = []
    for i, b in enumerate(boxes):
        U = trace_panel(g, b, mm_px)
        P, n_isl, n_bar = clean(U, a.min_line)
        m = extrude(P, a.thick)
        m.export(f"{a.out}/panel_{i + 1}.stl")
        w, h = (b[2] - b[0]) * mm_px, a.height
        report.append(dict(panel=i + 1, w=round(w, 1), h=round(h, 1), islands=n_isl, bridges=n_bar,
                           area_mm2=round(P.area), volume_cm3=round(m.volume / 1000, 1), watertight=m.is_watertight))
        for q in getattr(P, "geoms", [P]):
            d.polygon([((ox + x) * k, (gap + h - y) * k) for x, y in q.exterior.coords], fill=(20, 20, 20))
            for r in q.interiors:
                d.polygon([((ox + x) * k, (gap + h - y) * k) for x, y in r.coords], fill=(225, 214, 196))
        ox += w + gap
    img.save(f"{a.out}/preview_flat.png")
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
