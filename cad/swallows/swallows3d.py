"""Origami swallows key holder: 3D from the approved flat drawing (swallows_flat.build).

    python cad/swallows/swallows3d.py PICTURE OUTDIR [--width 250]

ONE piece, back on the bed (z = 0 is the wall side), no supports, 2 colours: gold birds, bronze branch + 4 hooks.
- Birds: each bird is split into parts (far wing, tail, body, head, near wing) by fold lines measured on the picture.
  Every part is a faceted "roof": planes rising from its edges (outer edge low, fold edges higher for the parts in
  front) = folded-paper look with a step at every fold.
- Where a bird touches or crosses the branch it is lifted above the branch (apron), so it reads as in front.
- Branch: rounded (radius BR_R) from its free edges; it keeps its full height where it goes under a bird.
- Hooks: twig stems (part of the branch) + an outward J arm at the end (50 deg inner face = no supports).
- Two hidden keyhole slots in the back of the left and right birds.
Writes stl/swallows__gold.stl, stl/swallows__bronze.stl, render_front.png, render_3q.png, info.json.
The picture and everything traced from it stay out of git (OUTDIR outside the repo).
"""
import argparse
import json
import math
import os
import sys
from pathlib import Path

import manifold3d as mf
import numpy as np
import shapely
import trimesh
from PIL import Image
from scipy.spatial import Delaunay, cKDTree
from shapely import affinity
from shapely.geometry import LineString, MultiLineString, Point, Polygon, box
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).resolve().parent))
import swallows_flat as F  # noqa: E402

# ------------------------------------------------------------------ parameters (mm)
K = 0.50            # facet slope: height gained per mm away from an edge
Z_CAP = 13.0        # highest point of a bird
B_SIL = 2.0         # bird outer edge height (level 0)
SIL_STEP = 0.5      # + per level at the outer edge
CUT_STEP = 2.0      # + per level at a fold edge (front parts stand higher -> step at the fold)
BR_BASE, BR_R = 1.2, 4.0                 # branch: edge height, round radius (top = 5.2)
LIFT, APRON_D0, APRON_D = 1.5, 5.0, 8.0  # bird stands LIFT above the branch, full within D0, fades over D
SIMPLIFY = 0.35                          # bird outlines -> straight edges (origami); tolerance mm
GRID, EDGE = 0.4, 0.3                    # mesh: interior grid, edge sampling
ARM = dict(base_len=10.0, base_h=BR_BASE + BR_R, v_at=7.0, tip_z=20.0, angle=50.0, width=F.HOOK_W)
KEY = dict(head=9.0, slot=4.5, length=10.0, lip=2.0, cavity=3.2, roof=1.2, margin=2.0, search=22.0)

# fold lines: (part, level, lasso in picture px); painted in this order (later covers earlier); body = the rest
BODY_LEVEL = 1.0
PARTS = {
    "bird_left": [
        ("far_wing", 0.0, [(400, 300), (540, 352), (617, 380), (738, 500), (722, 446), (760, 380), (760, 150), (400, 150)]),
        ("tail", 0.0, [(500, 600), (585, 612), (640, 640), (705, 688), (760, 700), (760, 1030), (280, 1030), (280, 700)]),
        ("head", 1.5, [(760, 380), (722, 446), (740, 490), (860, 466), (910, 466), (910, 380)]),
        ("near_wing", 2.0, [(290, 270), (550, 350), (617, 378), (603, 588), (560, 600), (300, 320)]),
    ],
    "bird_mid": [
        ("tail", 0.0, [(1100, 1030), (1130, 728), (1335, 778), (1480, 790), (1480, 1030)]),
        ("wing", 2.0, [(1050, 527), (1145, 595), (1240, 690), (1330, 775), (1420, 770), (1420, 450), (1120, 450), (1110, 505)]),
        ("head", 1.5, [(970, 530), (1058, 525), (1110, 505), (1120, 420), (930, 420), (930, 530)]),
    ],
    "bird_right": [
        ("far_wing", 0.0, [(1320, 230), (1338, 278), (1362, 302), (1455, 222), (1520, 190), (1520, 60), (1320, 60)]),
        ("tail", 0.0, [(1470, 405), (1492, 512), (1500, 560), (1600, 800), (1760, 800), (1760, 600), (1560, 380)]),
        ("head", 1.5, [(1190, 300), (1250, 240), (1320, 240), (1338, 278), (1362, 302), (1280, 343), (1250, 350), (1190, 320)]),
        ("near_wing", 2.0, [(1456, 214), (1750, 95), (1765, 125), (1479, 421), (1349, 343)]),
    ],
}
GOLD, BRONZE = (0.85, 0.68, 0.30), (0.42, 0.27, 0.14)


# ------------------------------------------------------------------ helpers
def polys(g):
    if g is None or g.is_empty:
        return []
    if g.geom_type == "Polygon":
        return [g]
    if hasattr(g, "geoms"):
        return [p for gg in g.geoms for p in polys(gg)]
    return []


def rings(g):
    return [r for p in polys(g) for r in (p.exterior, *p.interiors)]


def segs(g):
    out = []
    for r in rings(g):
        c = np.asarray(r.coords)
        out += list(zip(map(tuple, c[:-1]), map(tuple, c[1:])))
    return out


def dist(P, geom):
    if geom is None or geom.is_empty:
        return np.full(len(P), np.inf)
    return shapely.distance(shapely.points(P), geom)


def resample(ring, step):
    """Points along a ring (or line) every <= step mm, keeping every corner."""
    c = np.asarray(ring.coords)
    out = []
    for a, b in zip(c[:-1], c[1:]):
        n = max(int(math.ceil(np.hypot(*(b - a)) / step)), 1)
        t = np.arange(n)[:, None] / n
        out.append(a + (b - a) * t)
    return np.vstack(out) if out else np.zeros((0, 2))


def to_manifold(m, name="?"):
    M = mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
    if M.status() != mf.Error.NoError or M.is_empty():
        print("WARNING: not a manifold:", name, M.status(), "watertight", m.is_watertight)
    return M


def to_trimesh(M):
    mm = M.to_mesh()
    return trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=True)


def height_solid(poly, zfun):
    """Closed solid: flat bottom at z=0, vertical walls on the outline, top = zfun over a fine triangulation."""
    poly = poly.buffer(-0.12).buffer(0.12)               # features under 0.25 mm cannot print anyway
    B = np.vstack([resample(r, EDGE) for r in rings(poly)])
    x0, y0, x1, y1 = poly.bounds
    ys = np.arange(y0, y1 + GRID, GRID)
    gx, gy = np.meshgrid(np.arange(x0, x1 + GRID, GRID), ys)
    gx = gx + (np.arange(len(ys))[:, None] % 2) * GRID / 2
    gx, gy = gx.ravel(), gy.ravel()
    m = shapely.contains_xy(poly.buffer(-0.3), gx, gy)
    P = np.vstack([B, np.c_[gx[m], gy[m]]])
    tri = Delaunay(P).simplices
    c = P[tri].mean(1)
    tri = tri[shapely.contains_xy(poly, c[:, 0], c[:, 1])]
    a, b, cc = P[tri[:, 0]], P[tri[:, 1]], P[tri[:, 2]]
    cr = (b[:, 0] - a[:, 0]) * (cc[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (cc[:, 0] - a[:, 0])
    tri = tri[np.abs(cr) > 1e-10]
    cr = cr[np.abs(cr) > 1e-10]
    tri[cr < 0] = tri[cr < 0][:, [0, 2, 1]]
    z = zfun(P)
    n = len(P)
    e = np.vstack([tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [2, 0]]])
    _, inv, cnt = np.unique(np.sort(e, 1), axis=0, return_inverse=True, return_counts=True)
    be = e[cnt[inv.ravel()] == 1]
    bad = int((np.bincount(be[:, 0], minlength=n) > 1).sum())
    a_, b_ = be[:, 0], be[:, 1]
    faces = np.vstack([tri, tri[:, [0, 2, 1]] + n, np.c_[a_ + n, b_ + n, b_], np.c_[a_ + n, b_, a_]])
    V = np.vstack([np.c_[P, z], np.c_[P, np.zeros(n)]])
    mesh = trimesh.Trimesh(V, faces, process=True)
    mesh.remove_unreferenced_vertices()
    return mesh, bad


# ------------------------------------------------------------------ build
def build(pic, width):
    R = F.build(pic, width)
    S, (ox, oy) = R["S"], R["origin"]
    T = [S, 0, 0, -S, -ox * S, oy * S]                      # picture px -> mm, y up
    mm = lambda g: affinity.affine_transform(g, T)
    birds = {k: mm(v) for k, v in R["birds"].items()}
    branch = mm(R["branch_only"])
    stems = [mm(h) for h in R["hooks"]]
    fg = mm(R["fg"])

    # slivers the lassos cut off a bird (shading at its edge, legs) go back to the bird they touch
    rest = fg.difference(unary_union(list(birds.values()) + [branch] + stems))
    for piece in polys(rest):
        if piece.area < 0.05:
            continue
        d = {k: piece.distance(b) for k, b in birds.items()}
        k = min(d, key=d.get)
        if d[k] < 0.05:
            birds[k] = unary_union([birds[k], piece.buffer(0.01)]).buffer(0)
    birds = {k: b.simplify(SIMPLIFY, preserve_topology=True).buffer(0) for k, b in birds.items()}
    gold2d = unary_union(list(birds.values()))
    br2d = unary_union([branch] + stems).difference(gold2d).buffer(0)

    # branch: free edges (not under a bird) give the round profile; shared edges keep it full height
    free, shared = [], []
    for a, b in segs(br2d):
        mid = Point((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        (shared if mid.distance(gold2d) < 0.6 else free).append((a, b))
    free_g = MultiLineString(free)

    def z_branch(P):
        t = np.minimum(dist(P, free_g), BR_R)
        return BR_BASE + np.sqrt(np.maximum(BR_R ** 2 - (BR_R - t) ** 2, 0))

    Q = np.vstack([resample(LineString([a, b]), 0.3) for a, b in shared]) if shared else np.zeros((1, 2)) + 1e6
    Qz = z_branch(Q)
    qtree = cKDTree(Q)

    def apron(P):
        d, i = qtree.query(P)
        return (Qz[i] + LIFT) * np.clip(1 - (d - APRON_D0) / APRON_D, 0, 1)

    # bird parts
    parts = []                                               # (bird, part, level, polygon, zfun)
    for bname, bird in birds.items():
        spec = [(n, lvl, bird.intersection(mm(Polygon(L)))) for n, lvl, L in PARTS[bname]]
        kept = []
        for i, (n, lvl, g) in enumerate(spec):
            later = unary_union([s[2] for s in spec[i + 1:]]) if i + 1 < len(spec) else None
            if later is not None and not later.is_empty:
                g = g.difference(later)
            ps = sorted(polys(g), key=lambda p: -p.area)
            if ps:
                kept.append((n, lvl, ps[0]))
        body = bird.difference(unary_union([k[2] for k in kept]))
        kept.insert(0, ("body", BODY_LEVEL, body))
        outline = bird.boundary
        for n, lvl, g in kept:
            if g.is_empty or g.area < 1.0:
                continue
            sil, cut = [], []
            for a, b in segs(g):
                mid = Point((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
                (sil if mid.distance(outline) < 0.03 else cut).append((a, b))
            sil_g, cut_g = MultiLineString(sil) if sil else None, MultiLineString(cut) if cut else None
            bs, bc = B_SIL + SIL_STEP * lvl, B_SIL + CUT_STEP * lvl

            def zf(P, sil_g=sil_g, cut_g=cut_g, bs=bs, bc=bc):
                z = np.minimum(bs + K * dist(P, sil_g), bc + K * dist(P, cut_g))
                return np.maximum(np.minimum(z, Z_CAP), apron(P))
            parts.append((bname, n, lvl, g, zf))

    # hooks: stem bottom and J arm
    hooks = []
    for (cx_px, yb_px), st in zip(F.HOOKS, stems):
        x0, y0, x1, y1 = st.bounds
        hooks.append(dict(cx=(x0 + x1) / 2, y_e=y0, stem=st))
    return dict(R=R, birds=birds, gold2d=gold2d, br2d=br2d, z_branch=z_branch, parts=parts, hooks=hooks, S=S)


def arm_profile(y_e):
    a = ARM
    dz = a["tip_z"] - a["base_h"]
    dy = dz / math.tan(math.radians(a["angle"]))
    return [(y_e, 0.0), (y_e + a["base_len"], 0.0), (y_e + a["base_len"], a["base_h"]), (y_e + a["v_at"], a["base_h"]),
            (y_e + a["v_at"] + dy, a["tip_z"]), (y_e + dy, a["tip_z"]), (y_e, a["base_h"])]


def arm_solid(h):
    prof = Polygon(arm_profile(h["y_e"]))
    w = ARM["width"]
    ex = trimesh.creation.extrude_polygon(prof, w)          # (u, v, w) = (y, z, along x)
    V = ex.vertices
    ex = trimesh.Trimesh(np.c_[V[:, 2] + h["cx"] - w / 2, V[:, 0], V[:, 1]], ex.faces, process=True)
    clip = trimesh.creation.extrude_polygon(h["stem"].buffer(0.01), 40.0)
    clip.apply_translation([0, 0, -5])
    return to_manifold(ex) ^ to_manifold(clip)


def arm_top(h, X, Y):
    """Top envelope of the J arm (for the renders)."""
    a = ARM
    dz = a["tip_z"] - a["base_h"]
    dy = dz / math.tan(math.radians(a["angle"]))
    u = Y - h["y_e"]
    z = np.where(u < 0, 0.0, np.where(u <= dy, a["base_h"] + u * dz / dy, np.where(u <= dy + a["v_at"], a["tip_z"], 0.0)))
    inside = shapely.contains_xy(h["stem"], X, Y) & (np.abs(X - h["cx"]) <= a["width"] / 2)
    return np.where(inside, z, 0.0)


def keyhole_2d(x0, y0, grow=0.0):
    k = KEY
    head = LineString([(x0, y0), (x0, y0 + k["length"])]).buffer(k["head"] / 2 + grow)
    return head


def keyhole_solid(x0, y0):
    k = KEY
    opening = unary_union([Point(x0, y0).buffer(k["head"] / 2, 48),
                           LineString([(x0, y0), (x0, y0 + k["length"])]).buffer(k["slot"] / 2, 24)])
    a = trimesh.creation.extrude_polygon(opening, k["lip"] + 1.0)
    a.apply_translation([0, 0, -1.0])
    b = trimesh.creation.extrude_polygon(keyhole_2d(x0, y0), k["cavity"] + 0.01)
    b.apply_translation([0, 0, k["lip"] - 0.005])
    return to_manifold(a) + to_manifold(b)


# ------------------------------------------------------------------ raster (renders + keyhole search)
def raster(B, res):
    x0, y0, x1, y1 = B["gold2d"].union(B["br2d"]).bounds
    pad = 6.0
    xs = np.arange(x0 - pad, x1 + pad, res)
    ys = np.arange(y0 - pad, y1 + pad, res)
    X, Y = np.meshgrid(xs, ys)
    Z = np.zeros_like(X)
    L = np.zeros(X.shape, np.uint8)
    for bname, n, lvl, g, zf in B["parts"]:
        m = shapely.contains_xy(g, X, Y)
        if m.any():
            P = np.c_[X[m], Y[m]]
            Z[m] = np.maximum(Z[m], zf(P))
            L[m] = 1
    m = shapely.contains_xy(B["br2d"], X, Y)
    Z[m] = B["z_branch"](np.c_[X[m], Y[m]])
    L[m] = 2
    for h in B["hooks"]:
        za = arm_top(h, X, Y)
        mm_ = za > Z
        Z[mm_], L[mm_] = za[mm_], 2
    return X, Y, Z, L


def place_keyholes(B, X, Y, Z, L, res):
    """One hidden keyhole per side bird, at the thickest spot near the marks of the flat drawing (F.WALL).
    The two end up at different heights (the birds are thick at different heights): drill_template.pdf gives the
    holes 1:1. Thickness needed under the whole cavity: lip + cavity + roof."""
    S, (ox, oy) = B["S"], B["R"]["origin"]
    need = KEY["lip"] + KEY["cavity"] + KEY["roof"]
    gold = np.where(L == 1, Z, 0.0)
    out = []
    for px, py in F.WALL:
        tx, ty = (px - ox) * S, (oy - py) * S
        best = None
        for dx in np.arange(-KEY["search"], KEY["search"] + 0.01, 1.0):
            for dy in np.arange(-KEY["search"], KEY["search"] + 0.01, 1.0):
                if dx * dx + dy * dy > KEY["search"] ** 2:
                    continue
                x0, y0 = tx + dx, ty + dy
                if not B["gold2d"].contains(keyhole_2d(x0, y0, KEY["margin"])):
                    continue
                inner = keyhole_2d(x0, y0)
                bx0, by0, bx1, by1 = inner.bounds
                sel = (X >= bx0) & (X <= bx1) & (Y >= by0) & (Y <= by1)
                m = sel.copy()
                m[sel] = shapely.contains_xy(inner, X[sel], Y[sel])
                zmin = float(gold[m].min()) if m.any() else 0.0
                score = (zmin >= need, zmin - 0.05 * math.hypot(dx, dy))
                if best is None or score > best[0]:
                    best = (score, x0, y0, zmin)
        out.append(dict(x=best[1], y=best[2], zmin=best[3], ok=best[3] >= need, need=need,
                        screw=(best[1], best[2] + KEY["length"])))
    return out


def drill_template(B, keys, path):
    """A4 landscape PDF, 1:1: outline of the piece and the two screw marks (screw sits at the top of each slot)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    Wmm, Hmm = 297.0, 210.0
    fig = plt.figure(figsize=(Wmm / 25.4, Hmm / 25.4))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, Wmm); ax.set_ylim(0, Hmm); ax.axis("off")
    x0, y0, x1, y1 = B["gold2d"].union(B["br2d"]).bounds
    dx, dy = (Wmm - (x1 - x0)) / 2 - x0, (Hmm - (y1 - y0)) / 2 - y0 - 8
    for g in (B["gold2d"], B["br2d"]):
        for p in polys(g):
            xs, ys = p.exterior.xy
            ax.plot(np.array(xs) + dx, np.array(ys) + dy, color="0.7", lw=0.4)
    sc = [(k["screw"][0] + dx, k["screw"][1] + dy) for k in keys]
    for x, y in sc:
        ax.plot([x - 8, x + 8], [y, y], "k", lw=0.5); ax.plot([x, x], [y - 8, y + 8], "k", lw=0.5)
        ax.add_patch(plt.Circle((x, y), 2.0, fill=False, lw=0.5))
    (ax_, ay), (bx, by) = sc
    ax.plot([ax_, bx], [ay, ay], ls="--", color="0.4", lw=0.4)
    ax.text((ax_ + bx) / 2, ay - 4, f"{bx - ax_:.1f} mm  (level line)", ha="center", fontsize=7)
    ax.text(bx + 3, (ay + by) / 2, f"{by - ay:.1f} mm", fontsize=7)
    ax.plot([15, 115], [12, 12], "k", lw=1.0)
    ax.text(65, 14, "100 mm - check the print scale (must measure 100 mm)", ha="center", fontsize=7)
    ax.text(15, Hmm - 12, "Drill template 1:1 - swallows key holder. Screws 3.5-4 mm, head max 8.5 mm, leave 3 mm out of the wall. UP ^",
            fontsize=7)
    fig.savefig(path)
    plt.close(fig)


def shade(X, Y, Z, L, light=(-0.45, 0.55, 0.70), res=0.15):
    l = np.array(light) / np.linalg.norm(light)
    gy, gx = np.gradient(Z, res)
    n = np.dstack([-gx, -gy, np.ones_like(Z)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    diff = np.clip(n @ l, 0, 1)
    h = l + np.array([0, 0, 1.0]); h /= np.linalg.norm(h)
    spec = np.clip(n @ h, 0, 1) ** 40
    # cast shadows (onto the wall and onto lower parts of the relief)
    sh = np.zeros_like(Z, bool)
    lxy = np.hypot(l[0], l[1])
    for t in np.arange(res * 2, 30, res * 2):
        sx, sy = int(round(l[0] / lxy * t / res)), int(round(l[1] / lxy * t / res))
        Zs = np.roll(np.roll(Z, -sy, 0), -sx, 1)
        sh |= Zs > Z + t * l[2] / lxy + 0.05
    base = np.zeros(Z.shape + (3,))
    base[L == 0] = (0.93, 0.91, 0.87)
    base[L == 1] = GOLD
    base[L == 2] = BRONZE
    amb = np.where(sh, 0.45, 1.0)[..., None]
    lit = base * (0.35 + 0.65 * diff[..., None] * amb) + (spec * (L > 0) * 0.55 * (~sh))[..., None]
    wall = L == 0
    lit[wall] = base[wall] * np.where(sh[wall], 0.72, 1.0)[..., None]
    return np.clip(lit, 0, 1)


def render_front(X, Y, Z, L, out, res):
    img = shade(X, Y, Z, L, res=res)[::-1]
    Image.fromarray((img * 255).astype(np.uint8)).save(out)


def _unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def render_meshes(items, out, cam=(-0.35, 0.30, 0.89), light=(-0.45, 0.55, 0.70), width_px=1400, seed=1):
    """Render meshes hanging on a wall (z = 0 plane): dense surface points, z-buffer, diffuse + gloss, shadow map.
    items = [(trimesh, rgb)]. Orthographic camera looking from direction cam."""
    rng = np.random.default_rng(seed)
    c, l = _unit(cam), _unit(light)
    f = -c
    upw = np.array([0, 1.0, 0])
    right = _unit(np.cross(f, upw)); up = np.cross(right, f)
    allV = np.vstack([m.vertices for m, _ in items])
    pad = 12.0
    lo, hi = allV.min(0) - [pad, pad, 0], allV.max(0) + [pad, pad, 0]
    corners = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (0, hi[2])])
    u0, u1 = (corners @ right).min(), (corners @ right).max()
    v0, v1 = (corners @ up).min(), (corners @ up).max()
    sc = width_px / (u1 - u0)
    W, H = width_px, int((v1 - v0) * sc) + 1
    a0 = (1 / sc) ** 2 / 3
    P, N, C = [], [], []
    for m, rgb in items:
        keep = m.face_normals @ c > 0.0
        tri, area, nrm = m.triangles[keep], m.area_faces[keep], m.face_normals[keep]
        k = np.maximum(1, np.ceil(area / a0)).astype(int)
        idx = np.repeat(np.arange(len(tri)), k)
        r1, r2 = rng.random(len(idx)), rng.random(len(idx))
        s_ = np.sqrt(r1)
        w = np.c_[1 - s_, s_ * (1 - r2), s_ * r2]
        P.append(np.einsum("ij,ijk->ik", w, tri[idx])); N.append(nrm[idx]); C.append(np.tile(rgb, (len(idx), 1)))
    P, N, C = np.vstack(P), np.vstack(N), np.vstack(C)
    # shadow map (light space depth)
    lf = -l
    lr = _unit(np.cross(lf, upw)); lu = np.cross(lr, lf)
    sres = 0.2
    su, sv, sd = P @ lr, P @ lu, P @ lf
    su0, sv0 = su.min() - 50, sv.min() - 50
    SW, SH = int((su.max() - su0) / sres) + 60, int((sv.max() - sv0) / sres) + 60
    cell = ((sv - sv0) / sres).astype(int) * SW + ((su - su0) / sres).astype(int)
    zb = np.full(SW * SH, np.inf)
    np.minimum.at(zb, cell, sd)
    shadow = sd > zb[cell] + 0.45
    diff = np.clip(N @ l, 0, 1)
    spec = np.clip(N @ _unit(l + c), 0, 1) ** 40
    col = C * (0.32 + 0.68 * diff[:, None] * np.where(shadow, 0.25, 1.0)[:, None]) + (0.45 * spec * ~shadow)[:, None]
    # camera z-buffer
    u, v, d = P @ right, P @ up, P @ f
    ix = np.clip(((u - u0) * sc).astype(int), 0, W - 1)
    iy = np.clip(((v1 - v) * sc).astype(int), 0, H - 1)
    pix = iy * W + ix
    order = np.lexsort((d, pix))
    first = np.unique(pix[order], return_index=True)[1]
    sel = order[first]
    # wall (z = 0 plane) behind every pixel, with the cast shadow
    gy, gx = np.mgrid[0:H, 0:W]
    uu, vv = u0 + (gx + 0.5) / sc, v1 - (gy + 0.5) / sc
    base = uu[..., None] * right + vv[..., None] * up
    t = -base[..., 2] / f[2]
    Wp = base + t[..., None] * f
    wcell = (((Wp @ lu) - sv0) / sres).astype(int).clip(0, SH - 1) * SW + (((Wp @ lr) - su0) / sres).astype(int).clip(0, SW - 1)
    wsh = (Wp @ lf) > zb[wcell] + 0.25
    img = np.where(wsh[..., None], 0.66, 1.0) * np.array([0.93, 0.91, 0.87])
    img = img.reshape(-1, 3)
    img[pix[sel]] = col[sel]
    Image.fromarray((np.clip(img.reshape(H, W, 3), 0, 1) * 255).astype(np.uint8)).save(out)


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("picture"); ap.add_argument("outdir"); ap.add_argument("--width", type=float, default=250.0)
    ap.add_argument("--res", type=float, default=0.15, help="render raster (mm)")
    a = ap.parse_args()
    out = Path(a.outdir); (out / "stl").mkdir(parents=True, exist_ok=True)
    B = build(a.picture, a.width)

    X, Y, Z, L = raster(B, a.res)
    keys = place_keyholes(B, X, Y, Z, L, a.res)

    gold, bads = [], 0
    for bname, n, lvl, g, zf in B["parts"]:
        m, bad = height_solid(g.buffer(0.02), zf)
        bads += bad
        gold.append(to_manifold(m, f"{bname}/{n}"))
    G = mf.Manifold.batch_boolean(gold, mf.OpType.Add)
    for k in keys:
        G = G - keyhole_solid(k["x"], k["y"])
    br, bad = height_solid(B["br2d"], B["z_branch"])
    bads += bad
    Bz = mf.Manifold.batch_boolean([to_manifold(br, "branch")] + [arm_solid(h) for h in B["hooks"]], mf.OpType.Add) - G

    res = {}
    for name, M in (("gold", G), ("bronze", Bz)):
        t = to_trimesh(M)
        t.export(out / "stl" / f"swallows__{name}.stl")
        res[name] = dict(volume_cm3=round(t.volume / 1000, 1), watertight=bool(t.is_watertight),
                         bounds=np.round(t.bounds, 1).tolist(), bodies=len(t.split(only_watertight=False)))
    info = dict(size_mm=np.round(Z.shape[::-1], 0).tolist(), parts=res, keyholes=keys, boundary_warnings=bads,
                levels={f"{b}/{n}": l for b, n, l, g, zf in B["parts"]})
    json.dump(info, open(out / "info.json", "w"), indent=1, default=float)
    drill_template(B, keys, out / "drill_template.pdf")
    print(json.dumps(info, indent=1, default=float))
    meshes = [(trimesh.load(out / "stl" / "swallows__gold.stl"), GOLD), (trimesh.load(out / "stl" / "swallows__bronze.stl"), BRONZE)]
    render_meshes(meshes, out / "render_front.png", cam=(-0.08, 0.10, 1.0))
    render_meshes(meshes, out / "render_3q.png", cam=(-0.45, 0.32, 0.83))


if __name__ == "__main__":
    main()
