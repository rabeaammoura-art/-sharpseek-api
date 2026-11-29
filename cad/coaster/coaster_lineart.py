"""Line-art coasters from a picture of several round coasters (owner 2026-11-27: 9 whirling dervishes, 3 x 3 photo).

    python cad/coaster/coaster_lineart.py PICTURE OUT_DIR --settings PREPARED.3mf [--preview PNG]

Each coaster: ring found by a circle fit, lines = pixels darker than the local surface (inside the ring), red fez = red
pixels, the ring itself redrawn as a clean circle. Our coaster spec: Ø95 x 3, TPU 0.4 (face, on the plate) | inlay 0.6 |
TPU 2.0, rounded edges, mirrored. Slots: 1 clear TPU (nozzle 2), 2 line colour, 3 red (nozzle 1).
--settings: a 3-filament 3MF already run through bambu_slice.py + clear_tpu_settings.py; its project settings are reused.
The picture stays out of git.
"""
import argparse, json, sys, zipfile
from pathlib import Path
import numpy as np
import trimesh
from PIL import Image
from scipy.ndimage import median_filter
from shapely.geometry import Point
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import coaster, coaster_text as ct     # noqa: E402
from threemf import write_bambu_3mf    # noqa: E402

RING_R, RING_W = 41.5, 1.4             # mm: redrawn ring (TPU edge outside it ~5 mm)
ROWS = [("green", "#5E7A2E"), ("gold", "#C79A5B"), ("grey", "#7A7A7A")]   # line colour per picture row
RED = "#C8102E"
GUESS = [(x, y) for y in (207, 600, 1000) for x in (240, 625, 1010)]


def chaikin(geom, n=3):
    """corner cutting on every ring: smooth curves instead of pixel steps"""
    from shapely.geometry import Polygon, MultiPolygon

    def cut(c):
        c = np.asarray(c)[:-1]
        for _ in range(n):
            q = 0.75 * c + 0.25 * np.roll(c, -1, 0); r = 0.25 * c + 0.75 * np.roll(c, -1, 0)
            c = np.empty((2 * len(q), 2)); c[0::2] = q; c[1::2] = r
        return c
    out = []
    for p in getattr(geom, "geoms", [geom]):
        if p.geom_type != "Polygon" or p.area < 0.05:
            continue
        out.append(Polygon(cut(p.exterior.coords), [cut(h.coords) for h in p.interiors if Polygon(h).area > 0.05]).buffer(0))
    return unary_union(out)


def fit_ring(dark, cx, cy, r0=172.0):
    w, tol = 40 * r0 / 172, 18 * r0 / 172                 # window / band scale with the picture
    for _ in range(6):
        y0, x0 = max(0, int(cy - r0 - w)), max(0, int(cx - r0 - w))
        ys, xs = np.nonzero(dark[y0:int(cy + r0 + w), x0:int(cx + r0 + w)])
        xs, ys = xs + x0, ys + y0
        k = np.abs(np.hypot(xs - cx, ys - cy) - r0) < tol
        x, y = xs[k].astype(float), ys[k].astype(float)
        s = np.linalg.lstsq(np.c_[2 * x, 2 * y, np.ones_like(x)], x * x + y * y, rcond=None)[0]
        cx, cy = s[0], s[1]; r0 = np.sqrt(s[2] + cx * cx + cy * cy)
    return cx, cy, r0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("picture", nargs="+"); ap.add_argument("out"); ap.add_argument("--settings", required=True)
    ap.add_argument("--preview"); ap.add_argument("--stl", action="store_true")
    ap.add_argument("--thick", type=float, default=3.0, help="coaster thickness (owner 2026-11-27: a 5 mm black one)")
    ap.add_argument("--body", default="#E8F1F5", help="body colour (default clear TPU)")
    ap.add_argument("--line-colour", help="one colour for all lines instead of the picture rows (e.g. #FFFFFF)")
    ap.add_argument("--plate", help="owner 2026-11-27: ONE coaster per picture, all on one plate written to this 3MF (2 x 2 grid)")
    ap.add_argument("--only", type=int, help="build only this coaster (1-9)")
    ap.add_argument("--tag", default="", help="extra file-name tag")
    ap.add_argument("--groove", type=float, default=0.8, help="engraved: open groove depth above the colour (owner 2026-11-27: 0.8)")
    ap.add_argument("--face-engraved", action="store_true", help="owner 2026-11-28: printed FACE DOWN with the lines engraved IN THE FACE "
                    "(open groove 0-G, colour G-G+0.4 widened 0.3 mm/side so it bridges onto TPU) and the fez as a red pocket: red "
                    "45-degree walls from the face + red cap (self-supporting)")
    ap.add_argument("--colour-walls", type=float, default=0.0, help="face-engraved: colour band this wide (mm) OUTSIDE the V groove, so "
                    "the V walls are the colour itself (owner 2026-11-28, black TPU body + white lines)")
    ap.add_argument("--fez-groove", type=float, default=0.8, help="colour-walls: fez pocket depth")
    ap.add_argument("--dress-fill", type=float, default=0.0, help="owner 2026-11-29: fill the areas the lines enclose (dress, face) "
                    "with white PETG flush with the face, this deep (mm)")
    ap.add_argument("--fill-colour", default="#FFFFFF")
    ap.add_argument("--fill-close", type=float, default=3.0, help="dress fill: close gaps between strokes up to 2x this (mm)")
    ap.add_argument("--fill-open", type=float, default=1.2, help="dress fill: drop silhouette spikes thinner than 2x this")
    ap.add_argument("--fill-min", type=float, default=2.0, help="dress fill: skip closed areas smaller than this (mm2: hands, eyes)")
    ap.add_argument("--fill-fez-gap", type=float, default=-1.0, help="dress fill: skip areas closer than this to the fez (the face)")
    ap.add_argument("--regions", action="store_true", help="owner 2026-11-29: every closed area (dress pieces + background) a "
                    "separate part, flush with the face --dress-fill deep, all in the body filament: the owner colours them in Studio")
    ap.add_argument("--preview-only", action="store_true", help="2D preview only, no meshes (fast)")
    ap.add_argument("--lines-in-body", action="store_true", help="colour-walls: the V groove walls stay body TPU (black lines on a "
                    "black TPU body need no black PETG -> fewer tool changes)")
    ap.add_argument("--tpu-face", type=float, default=0.4, help="colour-walls: TPU face layers with a straight groove before the colour")
    ap.add_argument("--colour-slope", type=float, default=0.0, help="face-engraved: share of the V slope (from the bottom) in the "
                    "line colour; 0 = all clear TPU")
    ap.add_argument("--engraved", action="store_true", help="owner 2026-11-27: lines ENGRAVED in the top face, colour at the "
                    "bottom of the groove (TPU 0-2.2 | colour 2.2-2.6 | open groove 2.6-3.0), printed FACE UP, not mirrored")
    a = ap.parse_args()
    ct.T = a.thick
    cfg0 = json.loads(zipfile.ZipFile(a.settings).read("Metadata/project_settings.config"))
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    disc_ring = Point(0, 0).buffer(RING_R + RING_W / 2, 256).difference(Point(0, 0).buffer(RING_R - RING_W / 2, 256))
    jobs = []      # (picture arrays, guess x, guess y, guess r)
    for pic in a.picture:
        im = np.array(Image.open(pic).convert("RGB")).astype(float)
        if a.plate:                                   # single coaster picture: scale so the ring is ~350 px
            k = 836 / im.shape[1]
            im = np.array(Image.fromarray(im.astype(np.uint8)).resize((836, int(im.shape[0] * k)), Image.LANCZOS)).astype(float)
        L = im.mean(2)
        red = (im[..., 0] - im[..., 1] > 70) & (im[..., 0] - im[..., 2] > 60)      # also dark-red fez outlines
        sc = 2 if a.plate else 1
        dark = (L < median_filter(L, size=31 * sc) - 28) & ~red
        yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]
        guesses = [(im.shape[1] / 2, im.shape[0] / 2, 0.42 * im.shape[1])] if a.plate else [(x, y, 172.0) for x, y in GUESS]
        for gx, gy, gr in guesses:
            jobs.append((dark, red, xx, yy, sc, gx, gy, gr))
    plate_objs = []
    previews = []
    for i, (dark, red, xx, yy, sc, gx, gy, gr) in enumerate(jobs):
        if a.only and i + 1 != a.only:
            continue
        cx, cy, r0 = fit_ring(dark, gx, gy, gr)
        rpx = r0 * ct.D / 2 / RING_R                      # r0 px -> RING_R mm
        inside = (xx - cx) ** 2 + (yy - cy) ** 2 < (r0 - 9 * sc) ** 2
        lines = coaster.mask_to_mm(dark & inside, cx, cy, rpx, up=3, smooth=(1.6 if a.plate else 2.6) * sc, clean=False)   # strong blur: the render's lines have rough edges
        fez = coaster.mask_to_mm(red & inside, cx, cy, rpx, up=3, smooth=0.8 * sc, clean=False)
        lines = unary_union([q for q in getattr(lines, "geoms", [lines]) if q.area > 0.4])
        thin = lines.difference(lines.buffer(-0.35, 8).buffer(0.35, 8))
        lines = lines.union(thin.buffer(0.2, 8))                                          # thin strokes -> ~0.7 mm
        # owner 2026-11-27: saw-tooth edges (pixel burrs show in the engraved walls): close + open 0.3 mm kills burrs < 0.6 mm,
        # then corner cutting makes the edges true curves
        lines = lines.buffer(0.3, 16).buffer(-0.3, 16).buffer(-0.3, 16).buffer(0.3, 16)
        lines = chaikin(lines.simplify(0.15), 4).simplify(0.01)                         # drop wiggles < 0.15 mm, then true curves
        # fez: shaded in the picture -> holes; keep the outline only, smoothed
        from shapely.geometry import Polygon as _P
        fez = unary_union([_P(q.exterior) for q in getattr(fez, "geoms", [fez]) if q.geom_type == "Polygon" and q.area > 1])
        fez = max(getattr(fez, "geoms", [fez]), key=lambda q: q.area).convex_hull      # a fez is a truncated cone: clean hull
        fez = chaikin(fez.buffer(-0.3, 16).buffer(0.3, 16).simplify(0.05), 2)
        lines = lines.difference(fez.buffer(0.35)).buffer(-0.2, 8).buffer(0.2, 8)      # no line-colour rim round the fez
        near = fez.buffer(2.5)                                                            # owner mark: stray bits by the fez
        lines = unary_union([q for q in getattr(lines, "geoms", [lines])
                             if q.area > 3.0 or (q.area > 1.0 and not q.intersects(near))])
        fez = fez.buffer(0.1, 8).buffer(-0.1, 8)
        lines = unary_union([lines, disc_ring]).difference(fez.buffer(0.01))
        dress = None
        if a.dress_fill > 0:     # areas closed by the figure's lines (not the ring) -> white, flush with the face
            fig_l = lines.intersection(Point(0, 0).buffer(RING_R - RING_W / 2 - 0.05, 256))
            # line art: the skirt strokes do not close -> close the gaps (a.fill_close mm), then fill the silhouette
            sil = fig_l.buffer(a.fill_close, 16).buffer(-a.fill_close, 16)
            sil = unary_union([_P(q.exterior) for q in getattr(sil, "geoms", [sil]) if q.geom_type == "Polygon"])
            sil = chaikin(sil.buffer(-a.fill_open, 16).buffer(a.fill_open, 16).simplify(0.1), 3)   # no flared stroke tips
            holes = unary_union([_P(q.exterior) for q in getattr(sil, "geoms", [sil]) if q.geom_type == "Polygon" and q.area > 50])
            dress = holes.difference(lines.buffer(0.02)).difference(fez.buffer(0.3)).buffer(-0.05).buffer(0.05)
            keep = []
            for q in getattr(dress, "geoms", [dress]):     # owner 2026-11-29: only the DRESS white (no face, hands, beard)
                d = q.distance(fez)
                if a.preview_only:
                    print(f"  hole area {q.area:6.1f} fez-dist {d:5.1f} at {q.centroid.x:5.1f},{q.centroid.y:5.1f}")
                if q.area > a.fill_min and d > a.fill_fez_gap:
                    keep.append(q)
            dress = unary_union(keep)
            if a.regions:     # + the background inside the ring, split by the lines
                bg = Point(0, 0).buffer(RING_R - RING_W / 2 - 0.05, 256).difference(holes).difference(lines.buffer(0.02))
                dress = unary_union([dress] + [q for q in getattr(bg, "geoms", [bg]) if q.area > a.fill_min])
        if a.preview_only:
            previews.append((lines, fez, a.body if a.lines_in_body else (a.line_colour or "#000000"), dress)); continue
        name, colour = ROWS[min(i // 3, 2)]
        if a.line_colour:
            name, colour = "white" if a.line_colour.upper() == "#FFFFFF" else "lines", a.line_colour
        if a.face_engraved:
            G = a.groove
            # owner 2026-11-28 print 1: the colour bridged over a straight groove did not hold (PETG on TPU) ->
            # V groove: clear TPU walls step in 45 deg, so ~1 mm lines close by ~0.5 mm and the colour lies on TPU
            red_parts, pocket = [], []
            n = max(2, int(round(G / 0.1)))
            groove_parts = []
            for j in range(0 if a.colour_walls > 0 else n):
                za, zb = j * G / n, (j + 1) * G / n
                v = lines.buffer(-za, 16)
                v = unary_union([q for q in getattr(v, "geoms", [v]) if q.area > 0.01])
                if not v.is_empty:
                    groove_parts.append(coaster.extrude(v.buffer(0), za - (1.0 if j == 0 else 0.005), zb + 0.005))
            if groove_parts:
                groove_l = trimesh.boolean.union(groove_parts, engine="manifold") if len(groove_parts) > 1 else groove_parts[0]
            if a.colour_walls > 0:   # owner 2026-11-28: face layers TPU with a straight groove, then the colour starts WIDER than
                # the groove (the extra band rests on TPU, hidden behind the face) and its inner wall steps in 45 deg (V) -> no bridges
                h0, Gv, t = a.tpu_face, a.groove, a.colour_walls
                gparts = [coaster.extrude(lines.buffer(0), -1.0, h0 + 0.005)]
                n = max(2, int(round(Gv / 0.1)))
                for j in range(n):
                    za, zb = h0 + j * Gv / n, h0 + (j + 1) * Gv / n
                    v = lines.buffer(-(za - h0), 16)
                    v = unary_union([q for q in getattr(v, "geoms", [v]) if q.area > 0.01])
                    if not v.is_empty:
                        gparts.append(coaster.extrude(v.buffer(0), za - 0.005, zb + 0.005))
                groove_l = trimesh.boolean.union(gparts, engine="manifold")
                solid = coaster.extrude(lines.buffer(t, 16).buffer(0), h0, h0 + Gv + 0.4)
                ink_l = trimesh.boolean.difference([solid, groove_l], engine="manifold")
                G = a.fez_groove                                       # fez pocket depth (red 45-degree walls)
                red_parts, pocket = [], []
                n = max(2, int(round(G / 0.1)))
                for j in range(n):
                    za, zb = j * G / n, (j + 1) * G / n
                    outer = fez.buffer(-za, 16); inner = fez.buffer(-za - 0.8, 16)
                    red_parts.append(coaster.extrude(outer.difference(inner).buffer(0), za - (0.005 if j else 0), zb + 0.005))
                    pocket.append(coaster.extrude(inner.buffer(0), za - (1.0 if j == 0 else 0.005), zb + 0.005))
                red_parts.append(coaster.extrude(fez.buffer(0), G, G + 0.4))
                ink_r = trimesh.boolean.union(red_parts, engine="manifold")
                ink_l = trimesh.boolean.difference([ink_l, ink_r], engine="manifold")
                spec = [(name, ink_l, 2), ("red_fez", ink_r, 3)]
                if a.lines_in_body:
                    spec = [("red_fez", ink_r, 2)]
                if a.regions and dress is not None:
                    pcs = sorted(getattr(dress, "geoms", [dress]), key=lambda q: -q.area)
                    for k, q in enumerate(pcs):
                        m = coaster.extrude(q.buffer(0), 0.0, a.dress_fill)
                        m = trimesh.boolean.difference([m, ink_r], engine="manifold")
                        if m.is_volume and len(m.faces):
                            spec.append((f"area_{k + 1:02d}", m, 1))
                    dress = None
                if dress is not None and not dress.is_empty:
                    ink_w = coaster.extrude(dress.buffer(0), 0.0, a.dress_fill)
                    ink_w = trimesh.boolean.difference([ink_w, ink_r], engine="manifold")
                    if not a.lines_in_body:
                        ink_l = trimesh.boolean.difference([ink_l, ink_w], engine="manifold"); spec[0] = (name, ink_l, 2)
                    spec.append(("white_fill", ink_w, len(spec) + 2))
                allink = trimesh.boolean.union([m for _, m, _ in spec], engine="manifold")
                tpu = trimesh.boolean.difference([ct.rounded_disc(), allink, groove_l] + pocket, engine="manifold")
                parts = [(n_, coaster.mirror_x(m), s_) for n_, m, s_ in [("clear_tpu", tpu, 1)] + spec]
        if a.face_engraved and a.colour_walls > 0:
            pass
        elif a.face_engraved:
            # owner 2026-11-28: half of the slope TPU, the upper half in the line colour (45 deg, self-supporting)
            h = G * a.colour_slope
            ink_parts = [coaster.extrude(lines.buffer(0), G, G + 0.4)]                 # colour cap on closed V
            if a.colour_slope > 0:
                ink_parts.append(coaster.extrude(lines.buffer(-(G - h), 16).buffer(0), G - h, G + 0.005))
            ink_l = trimesh.boolean.union(ink_parts, engine="manifold") if len(ink_parts) > 1 else ink_parts[0]
            ink_l = trimesh.boolean.difference([ink_l, groove_l], engine="manifold")    # the V pocket stays open
            for j in range(n):                                                         # 45 deg red walls, 0.8 mm thick
                za, zb = j * G / n, (j + 1) * G / n
                outer = fez.buffer(-za, 16); inner = fez.buffer(-za - 0.8, 16)
                red_parts.append(coaster.extrude(outer.difference(inner).buffer(0), za - (0.005 if j else 0), zb + 0.005))
                pocket.append(coaster.extrude(inner.buffer(0), za - (1.0 if j == 0 else 0.005), zb + 0.005))
            red_parts.append(coaster.extrude(fez.buffer(0), G, G + 0.4))               # red cap over the pocket
            ink_r = trimesh.boolean.union(red_parts, engine="manifold")
            ink_l = trimesh.boolean.difference([ink_l, ink_r], engine="manifold")
            allink = trimesh.boolean.union([ink_l, ink_r], engine="manifold")
            tpu = trimesh.boolean.difference([ct.rounded_disc(), allink, groove_l] + pocket, engine="manifold")
            parts = [(n_, coaster.mirror_x(m), s_) for n_, m, s_ in [("clear_tpu", tpu, 1), (name, ink_l, 2), ("red_fez", ink_r, 3)]]
        else:
            z1 = ct.T - a.groove; z0 = z1 - 0.4
            z0, z1 = (z0, z1) if a.engraved else (ct.Z0, ct.Z1)
            ink_l = coaster.extrude(lines.buffer(0), z0, z1); ink_r = coaster.extrude(fez.buffer(0), z0, z1)
            for m in (ink_l, ink_r):
                if not m.is_volume:
                    m.merge_vertices(); m.update_faces(m.nondegenerate_faces()); m.fix_normals()
            allink = trimesh.boolean.union([ink_l, ink_r], engine="manifold")
            cut = [allink]
            if a.engraved:   # open groove above the colour, through the rounded top edge
                cut.append(coaster.extrude(unary_union([lines, fez]).buffer(0), z1 - 0.01, ct.T + 1.0))
            tpu = trimesh.boolean.difference([ct.rounded_disc()] + cut, engine="manifold")
            flip = (lambda m: m) if a.engraved else coaster.mirror_x
            parts = [(n, flip(m), s) for n, m, s in [("clear_tpu", tpu, 1), (name, ink_l, 2), ("red_fez", ink_r, 3)]]
        fcols = [a.body] + [{"red_fez": RED, "white_fill": a.fill_colour}.get(n_, colour) for n_, _, _ in parts[1:]]
        if a.regions:
            fcols = [a.body, RED, a.fill_colour]          # slot 3 white ready for the owner to assign
        cfg = dict(cfg0); cfg["filament_colour"] = fcols
        if a.plate:
            plate_objs.append((f"coaster_{i + 1}", parts, (80.0 + 105 * (i % 2), 85.0 + 105 * (i // 2))))
        f = out / f"coaster_dervish_{i + 1}_{name}{'_engraved' if a.engraved else ''}{'_face' if a.face_engraved else ''}{a.tag}.3mf"
        write_bambu_3mf(f, parts, (175.0, 160.0), f.stem, json.dumps(cfg, indent=4))
        if a.stl:
            for n, m, _ in parts:
                m.export(out / f"{f.stem}_{n}.stl")
        t = lines.difference(lines.buffer(-0.35).buffer(0.35))
        print(f"{i + 1} {name}: ring r {r0:.0f} px, lines {lines.area:.0f} mm2 (under 0.7: {t.area:.1f}), fez {fez.area:.0f} mm2, "
              f"watertight {all(m.is_watertight for _, m, _ in parts)} -> {f.name}")
        previews.append((lines, fez, a.body if a.lines_in_body else colour, dress))
    if a.plate and not a.preview_only:
        from threemf import write_bambu_3mf_multi
        cfg = dict(cfg0); cfg["filament_colour"] = fcols
        cfg["wipe_tower_x"], cfg["wipe_tower_y"] = ["262"], ["150"]
        write_bambu_3mf_multi(Path(a.plate), plate_objs, json.dumps(cfg, indent=4))
        print("plate ->", a.plate)
    if a.preview:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        from matplotlib.patches import Circle, PathPatch
        from matplotlib.path import Path as MPath
        from shapely.geometry.polygon import orient

        def patch(p, c):     # polygon with holes as one path (holes must not paint over other shapes)
            p = orient(p); rings = [p.exterior] + list(p.interiors)
            v = np.concatenate([np.asarray(r.coords) for r in rings])
            codes = np.concatenate([[MPath.MOVETO] + [MPath.LINETO] * (len(r.coords) - 2) + [MPath.CLOSEPOLY] for r in rings])
            return PathPatch(MPath(v, codes), fc=c, ec="none")
        nc = 2 if len(previews) <= 4 else 3
        fig, axs = plt.subplots(nc, nc, figsize=(12, 12), dpi=110); fig.patch.set_facecolor("#EDE6DA")
        for ax in axs.ravel()[len(previews):]:
            ax.axis("off")
        bodyc = a.body if a.body.upper() != "#E8F1F5" else "#F7F4EE"
        for ax, (ln, fz, col, dr) in zip(axs.ravel(), previews):
            ax.add_patch(Circle((0, 0), 47.5, fc=bodyc, ec="#C9C2B6", lw=1.5))
            for g, c in ((dr, a.fill_colour), (ln, "#000000" if col.upper() == bodyc.upper() else col), (fz, RED)):
                if g is None:
                    continue
                for p in getattr(g, "geoms", [g]):
                    if p.geom_type == "Polygon":
                        ax.add_patch(patch(p, c))
            ax.set_xlim(-49, 49); ax.set_ylim(-49, 49); ax.set_aspect("equal"); ax.axis("off")
        fig.tight_layout(); fig.savefig(a.preview, facecolor=fig.get_facecolor())


if __name__ == "__main__":
    main()
