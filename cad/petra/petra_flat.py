"""Petra Treasury (Al-Khazneh) key holder: FLAT 2D drawing (step 1, before any 3D).

Own clean parametric drawing of the facade (columns, pediments, tholos, urn), measured by eye on the owner's reference
picture (picture NOT in git). One colour; heights (mm, Z) are shown as shades.
Plate 200 x 220 mm, rock frame with sandstone strata, niche with the facade, rail with 5 printed hooks.
Usage: python petra_flat.py <out.png> [--ref picture]
"""
import argparse, math, json
import numpy as np
from shapely.geometry import Polygon, Point, box, LineString, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity

W, H = 200.0, 220.0
NICHE = None   # set in build()

# ----- heights (mm)
Z = dict(plate=3.0, niche=5.0, wall=6.0, porch=6.0, door=3.0, body=7.5, relief=7.8, attic=9.0, band=10.0,
         col_in=8.5, col=10.0, cap=10.6, frieze=10.6, orn=11.3, cornice=11.8, ped=11.0, ped_in=10.2,
         drum=11.0, roof=10.6, urn=11.5, block=8.0, rail=8.0)
ROCK_LEVELS = [8.0, 9.5, 11.0, 12.5]        # strata terraces of the rock frame

# ----- facade: measured in the cropped reference (px, y down), centre line x = 302.5
CX = 302.5
FX0, FX1, FY0, FY1 = 30.0, 575.0, 60.0, 835.0


def r(x0, y0, x1, y1):
    return box(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))


def mir(g):
    return affinity.scale(g, -1, 1, origin=(CX, 0))


def sym(g):
    return unary_union([g, mir(g)])


def column(cx, ytop, ybot, w):
    """shaft + base + capital (bell) of one column."""
    shaft = r(cx - w / 2, ytop + 26, cx + w / 2, ybot - 10)
    base = r(cx - w / 2 - 4, ybot - 12, cx + w / 2 + 4, ybot)
    cap = Polygon([(cx - w / 2, ytop + 28), (cx + w / 2, ytop + 28), (cx + w / 2 + 7, ytop), (cx - w / 2 - 7, ytop)])
    return shaft, base, cap


def facade():
    """list of (shapely geometry in picture px, z top), painter order."""
    E = []
    add = lambda g, z: E.append((g, z))
    # --- back walls
    add(r(FX0 + 5, 228, FX1 - 5, 420), Z["wall"])                       # upper storey wall
    add(r(FX0 + 5, 550, FX1 - 5, 800), Z["porch"])                      # porch back wall
    # rough unfinished blocks above the side pavilions
    add(sym(r(62, 22, 172, 128)), Z["block"])
    # --- lower storey
    add(r(FX0, 800, FX1, 835), Z["body"])                               # platform / steps
    add(r(FX0 + 6, 792, FX1 - 6, 802), Z["body"] + 0.5)
    add(r(CX - 44, 598, CX + 44, 792), Z["body"])                       # door frame
    add(Polygon([(CX - 50, 600), (CX + 50, 600), (CX, 576)]), Z["body"] + 0.6)
    add(r(CX - 30, 630, CX + 30, 792), Z["door"])                      # dark doorway (deep)
    for cx in (110,):                                                   # horse-rider reliefs in the side bays
        add(sym(Point(cx, 712).buffer(1.0).union(affinity.scale(Point(cx, 712).buffer(24), 0.8, 1.3))), Z["relief"])
        add(sym(r(cx - 26, 750, cx + 26, 760)), Z["relief"])
    for cx in (70, 168, 252):
        s, b, c = column(cx, 550, 800, 30)
        add(sym(s), Z["col"]); add(sym(b), Z["cap"]); add(sym(c), Z["cap"])
    # entablature
    add(r(FX0 + 5, 534, FX1 - 5, 552), Z["frieze"] - 0.4)               # architrave
    add(r(FX0 + 5, 505, FX1 - 5, 534), Z["frieze"])                      # frieze
    for k in range(13):                                                  # frieze ornaments (rosettes)
        x = FX0 + 28 + k * (FX1 - FX0 - 56) / 12
        add(Point(x, 519.5).buffer(6.5), Z["orn"])
    add(r(FX0, 488, FX1, 505), Z["cornice"])                             # cornice
    # pediment
    tri = Polygon([(140, 488), (CX, 436), (465, 488)])
    add(tri, Z["ped"])
    add(Polygon([(140 + 30, 484), (CX, 452), (465 - 30, 484)]), Z["ped_in"])  # recessed tympanum
    add(Point(CX, 470).buffer(9), Z["orn"])                             # central ornament
    # acroteria / lions on the attic corners
    add(sym(affinity.scale(Point(72, 470).buffer(10), 1.6, 0.9)), Z["ped"])
    # --- upper storey podium
    add(r(FX0 + 10, 445, FX1 - 10, 488), Z["attic"])
    add(r(FX0 + 15, 420, FX1 - 15, 445), Z["band"])
    for k in range(17):
        x = FX0 + 30 + k * (FX1 - FX0 - 60) / 16
        add(r(x - 3, 428, x + 3, 437), Z["orn"] - 0.6)
    # statues on pedestals in the upper bays
    for cx, cy in ((118, 322), (CX, 330)):
        g = affinity.scale(Point(cx, cy).buffer(15), 1.0, 2.1)
        ped = r(cx - 22, 372, cx + 22, 418)
        if cx == CX:
            add(g, Z["relief"]); add(ped, Z["col_in"])
        else:
            add(sym(g), Z["relief"]); add(sym(ped), Z["col_in"])
    # upper columns: inner recessed (222) then front (70, 165) and tholos (268)
    s, b, c = column(222, 248, 418, 22)
    add(sym(s), Z["col_in"]); add(sym(b), Z["col_in"] + 0.4); add(sym(c), Z["col_in"] + 0.4)
    for cx in (70, 165, 266):
        s, b, c = column(cx, 248, 418, 26)
        add(sym(s), Z["col"]); add(sym(b), Z["cap"]); add(sym(c), Z["cap"])
    # side pavilions: entablature + broken (half) pediments
    add(sym(r(38, 196, 202, 228)), Z["frieze"])
    for k in range(6):
        add(sym(Point(52 + k * 27, 212).buffer(5)), Z["orn"])
    add(sym(r(32, 183, 207, 196)), Z["cornice"])
    add(sym(Polygon([(32, 183), (200, 183), (200, 128)])), Z["ped"])
    add(sym(Polygon([(80, 180), (192, 180), (192, 144)])), Z["ped_in"])
    add(sym(affinity.scale(Point(196, 112).buffer(14), 1.3, 1.0)), Z["ped"])     # eagles on the pediment tops
    add(sym(affinity.scale(Point(50, 160).buffer(12), 1.4, 1.0)), Z["ped"])
    # tholos: drum entablature (curved bottom), conical roof, capital, urn
    drum = Polygon([(208, 190), (397, 190), (397, 238)] + [(CX + 94.5 * math.cos(a), 238 + 14 * math.sin(a))
                                                          for a in np.linspace(0, math.pi, 30)] + [(208, 238)])
    add(drum, Z["drum"])
    for k in range(7):
        add(Point(222 + k * 26.5, 214).buffer(5.5), Z["orn"] + 0.3)
    add(Polygon([(214, 190), (391, 190), (340, 150), (265, 150)]), Z["roof"])
    for k in range(9):                                                   # scalloped roof edge
        add(Point(220 + k * 20.5, 190).buffer(6), Z["roof"] + 0.4)
    add(Polygon([(272, 150), (333, 150), (322, 112), (283, 112)]), Z["drum"])   # capital under the urn
    add(affinity.scale(Point(CX, 92).buffer(17), 1.0, 1.15), Z["urn"])
    add(Point(CX, 68).buffer(7.5), Z["urn"])
    return E


# ----- picture px -> mm placement of the facade inside the niche
FAC_W = 104.0
SC = FAC_W / (FX1 - FX0)
FAC_X0 = 46.0                 # left of facade (mm)
FAC_Y0 = 54.0                 # bottom of facade (mm)


def to_mm(g):
    g = affinity.translate(g, -FX0, -FY1)
    g = affinity.scale(g, SC, -SC, origin=(0, 0))
    return affinity.translate(g, FAC_X0, FAC_Y0)


def wobble(poly, amp, seed, step=1.5, sigma=3.0):
    """rough rock edge: resample outline, push points in/out with smoothed noise."""
    from scipy.ndimage import gaussian_filter1d
    rng = np.random.default_rng(seed)
    ring = poly.exterior
    n = max(int(ring.length / step), 32)
    pts = np.array([ring.interpolate(i * ring.length / n).coords[0] for i in range(n)])
    c = np.array(poly.centroid.coords[0])
    nz = gaussian_filter1d(rng.normal(0, 1, n), sigma, mode="wrap")
    nz = nz / (np.abs(nz).max() + 1e-9) * amp
    d = pts - c
    d /= np.linalg.norm(d, axis=1)[:, None]
    return Polygon(pts + d * nz[:, None]).buffer(0)


def contour_polys(field, xs, ys, level):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig = plt.figure()
    cs = plt.contourf(xs, ys, field, levels=[level, field.max() + 1])
    polys = []
    for path in cs.get_paths():
        for poly in path.to_polygons():
            if len(poly) >= 4:
                polys.append(Polygon(poly))
    plt.close(fig)
    # even-odd: outer rings and holes come mixed -> rebuild by symmetric difference
    g = Polygon()
    for p in sorted(polys, key=lambda p: -p.area):
        g = g.symmetric_difference(p.buffer(0))
    return g


def build():
    plate = wobble(box(0, 0, W, H).buffer(-4).buffer(4, join_style=1), 2.2, 1)
    # niche: straight-ish top, right side cliff bulging in like the picture
    niche = Polygon([(40, 47), (171, 47), (171, 120), (166, 150), (169, 180), (164, 208), (44, 207), (40, 180)])
    niche = wobble(niche, 1.6, 2, step=1.0, sigma=4)
    rail = box(14, 22, 186, 38).buffer(1.5)
    # sandstone strata: noise stretched horizontally, levels give terraces
    from scipy.ndimage import gaussian_filter
    rng = np.random.default_rng(7)
    xs = np.linspace(-5, W + 5, 420); ys = np.linspace(-5, H + 5, 460)
    f = gaussian_filter(rng.normal(0, 1, (460, 420)), (2.2, 14))          # (y, x): strata run horizontally
    f += 0.6 * gaussian_filter(rng.normal(0, 1, (460, 420)), (9, 9))
    f = (f - f.min()) / (f.max() - f.min())
    rock_area = plate.difference(niche.buffer(0.01))
    rock = [(rock_area, ROCK_LEVELS[0])]
    for i, lv in enumerate(ROCK_LEVELS[1:]):
        q = (0.42, 0.55, 0.68)[i]
        g = contour_polys(f, xs, ys, np.quantile(f, q)).buffer(-0.4).buffer(0.4)
        g = g.intersection(rock_area.buffer(-1.5 - i * 0.8))
        rock.append((g, lv))
    # niche back: faint strata at two levels so the cliff behind the facade looks like stone
    nb = gaussian_filter(rng.normal(0, 1, (460, 420)), (1.6, 18))
    back2 = contour_polys(nb, xs, ys, np.quantile(nb, 0.6)).intersection(niche.buffer(-1))
    fac = [(to_mm(g), z) for g, z in facade()]
    hooks_x = [30 + k * 35 for k in range(5)]
    hooks = [box(x - 4, 24, x + 4, 32) for x in hooks_x]                 # peg footprint (lip rises toward +y in 3D)
    L = dict(plate=plate, niche=niche, rock=rock, back2=back2, fac=fac, rail=rail, hooks=hooks)
    return L


def paint(ax, g, color, ec="none", lw=0.0):
    from matplotlib.patches import PathPatch
    from matplotlib.path import Path as MP
    for p in ([g] if g.geom_type == "Polygon" else getattr(g, "geoms", [])):
        if p.geom_type != "Polygon" or p.is_empty:
            if hasattr(p, "geoms"):
                paint(ax, p, color, ec, lw)
            continue
        verts, codes = [], []
        for ring in [p.exterior] + list(p.interiors):
            c = list(ring.coords)
            verts += c; codes += [MP.MOVETO] + [MP.LINETO] * (len(c) - 2) + [MP.CLOSEPOLY]
        ax.add_patch(PathPatch(MP(verts, codes), fc=color, ec=ec, lw=lw))


def shade(z):
    """sandstone colour, lighter = higher."""
    t = np.clip((z - 2.5) / 10.5, 0, 1)
    lo, hi = np.array([0.42, 0.25, 0.20]), np.array([0.96, 0.80, 0.66])
    return tuple(lo + (hi - lo) * t)


def draw(L, path, ref=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    n = 2 if ref else 1
    fig, axs = plt.subplots(1, n, figsize=(7 * n, 8), dpi=150)
    axs = np.atleast_1d(axs)
    ax = axs[0]
    paint(ax, L["plate"], shade(Z["plate"]))
    for g, z in L["rock"]:
        paint(ax, g, shade(z), ec=(0.3, 0.17, 0.12), lw=0.25)
    paint(ax, L["niche"], shade(Z["niche"]))
    paint(ax, L["back2"], shade(Z["niche"] + 0.8))
    for g, z in L["fac"]:
        paint(ax, g, shade(z), ec=(0.35, 0.2, 0.15), lw=0.3)
    paint(ax, L["rail"], shade(Z["rail"]), ec=(0.3, 0.17, 0.12), lw=0.4)
    for h in L["hooks"]:
        paint(ax, h, shade(13.5), ec="k", lw=0.5)
    ax.set_xlim(-5, W + 5); ax.set_ylim(-5, H + 5); ax.set_aspect("equal")
    ax.set_title("Petra key holder 200 x 220 mm  (lighter = higher)")
    ax.set_xticks(range(0, 201, 50)); ax.set_yticks(range(0, 221, 50)); ax.grid(alpha=0.2)
    if ref:
        from PIL import Image
        axs[1].imshow(Image.open(ref)); axs[1].axis("off"); axs[1].set_title("reference")
    fig.tight_layout(); fig.savefig(path); plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("--ref")
    a = ap.parse_args()
    draw(build(), a.out, a.ref)
    print("wrote", a.out)
