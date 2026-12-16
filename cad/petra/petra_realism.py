"""EXPERIMENT (2026-12-16, waiting for the owner's choice): petra_relief build + "look more real" options.

Same pipeline as petra_relief.py, plus: Treasury zone (the niche box + plaza) 3 mm deeper and slightly sharpened, the rock
frame lifted to >= 24.2 mm so colours can change by print height cleanly (dark < 12.5 < beige < 22.6 < terracotta, see
layer_colours_3mf.py), chipped and worn outer edges, an uneven niche lip, and an optional sandstone texture:
  --style none        smooth rock (option 2 shown to the owner: 5h47m in 3 colours, 0.28 + lightning)
  --style strata0.5   half-strength horizontal strata (option 3: 6h20m)
  --style strata      full strata (6h51m); --style fine = strata + pits + cracks (7h19m: many small islands per layer)
Usage: python petra_realism.py slab.glb out_dir [--style none|strata0.5|strata|fine] [--plain]"""
import sys, math, argparse
from pathlib import Path
import numpy as np, trimesh, manifold3d as mf
from scipy.ndimage import gaussian_filter, gaussian_filter1d, binary_closing, binary_opening, binary_fill_holes, distance_transform_edt
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from matplotlib.path import Path as MPath
sys.path.insert(0, str(Path(__file__).resolve().parent))
from depthmap import depth_map
from petra_keyholder import to_mf, to_tm, slot, hook_profile
from petra_relief import GLB_TO_WALL, heightfield_solid, outline_polygon, cross_section, rock_texture


TREASURY_DROP, ROCK_MIN = 3.0, 24.2


def noise(shape, res, rng, scale):
    n = gaussian_filter(rng.normal(0, 1, shape), scale / res / 2)
    return n / (n.std() + 1e-9)


STYLE = "strata"


def sandstone(shape, res, rng):
    """rough sandstone relief (mm), mean ~0. STYLE "fine": strata + erosion + pits + cracks (slow to print: many small
    islands per layer); "strata": long horizontal ledges + broad erosion only (few contours per layer)."""
    rows, cols = shape
    if STYLE == "none":
        return np.zeros(shape)
    if STYLE.startswith("strata"):
        k = float(STYLE[6:] or 1.0)
        h = 0.9 * noise(shape, res, rng, 16) + 0.3 * noise(shape, res, rng, 6)
        h += 1.6 * rock_texture(rows, cols, res, int(rng.integers(1e6)), layer=5.0, amp=1.0, bump=0.0)
        return k * (h - np.median(h))
    h = 1.0 * noise(shape, res, rng, 14) + 0.6 * noise(shape, res, rng, 5) + 0.3 * noise(shape, res, rng, 2)
    h += 1.2 * rock_texture(rows, cols, res, int(rng.integers(1e6)), layer=4.5, amp=1.0, bump=0.0)
    # pits
    pit = np.zeros(shape)
    n = int(rows * cols * res * res / 90)
    r, c = rng.integers(0, rows, n), rng.integers(0, cols, n)
    pit[r, c] = 1
    d = distance_transform_edt(pit == 0) * res
    rad = 0.5 + 0.9 * (noise(shape, res, rng, 6) > 0.8)
    h -= 0.9 * np.clip(1 - d / rad, 0, 1) ** 1.5
    # cracks: random walks, mostly vertical
    cr = np.zeros(shape, bool)
    for _ in range(int(rows * cols * res * res / 2500)):
        x, y = rng.uniform(0, cols), rng.uniform(0, rows)
        a = math.pi / 2 + rng.normal(0, 0.5)
        for _ in range(int(rng.uniform(12, 45) / res)):
            a += rng.normal(0, 0.15)
            x += math.cos(a); y += math.sin(a)
            if 0 <= y < rows and 0 <= x < cols:
                cr[int(y), int(x)] = True
    d = distance_transform_edt(~cr) * res
    h -= 1.3 * np.clip(1 - d / 0.55, 0, 1)
    return h - np.median(h)


def rasterize(poly, nr, nc, res):
    Y, X = np.mgrid[0:nr, 0:nc]
    pts = np.c_[X.ravel() * res, (nr - 1 - Y.ravel()) * res]
    return MPath(np.asarray(poly.exterior.coords)).contains_points(pts).reshape(nr, nc)


def build(glb, plain=False, width=200.0, frame_h=24.0, s_in=0.5, s_out=0.4, band_h=36.0, res=0.3, floor=3.0, n_hooks=5,
          hook_pitch=36.0, seed=3, cut_mm=3.5):
    rng = np.random.default_rng(seed + 11)
    m = trimesh.load(glb, force="mesh")
    m.apply_transform(GLB_TO_WALL)
    m.apply_scale(width / m.extents[0])
    (x0, _, z0), (x1, _, z1) = m.bounds
    W, Hs = int((x1 - x0) / res) + 1, int((z1 - z0) / res) + 1
    D = depth_map(m.triangles, x0, z1, res, W, Hs)
    hit = np.isfinite(D)
    mask = binary_opening(binary_closing(hit, np.ones((5, 5))), np.ones((3, 3)))
    _, (iy, ix) = distance_transform_edt(~hit, return_indices=True)
    D = D[iy, ix]
    fr = np.zeros_like(mask); fr[:, :int(0.12 * W)] = True; fr[:int(0.06 * Hs), :] = True
    Dfr = float(np.median(D[fr & mask]))
    d = D - Dfr
    dmax = float(np.percentile(d[mask], 99.5))
    s_in = min(s_in, (frame_h - floor) / dmax)
    Hrel = frame_h - np.where(d >= 0, s_in * np.minimum(d, dmax), s_out * d)
    Hrel = np.clip(gaussian_filter(Hrel, 1.0), floor, None)
    kc = int(round(cut_mm / res))
    Hrel, mask, d = Hrel[:-kc], mask[:-kc], d[:-kc]
    # --- zones: niche = the deep box behind the Treasury (bbox of d > 8, +1 mm); rock = the rest of the slab
    deep = (d > 14) & mask
    from scipy.ndimage import label
    lab, _ = label(binary_opening(deep, np.ones((9, 9))))            # drop thin deep strips along the slab edges
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    rr, cc = np.nonzero(lab == sizes.argmax())
    (r0, r1), (c0, c1) = np.percentile(rr, [0.5, 99.5]).astype(int), np.percentile(cc, [0.5, 99.5]).astype(int)
    pad = int(1.0 / res)
    niche = np.zeros_like(mask); niche[max(r0 - pad, 0):, max(c0 - pad, 0):c1 + pad] = True   # Treasury + plaza down to the slab bottom
    rock = np.clip(distance_transform_edt(~niche) * res / 3.0, 0, 1)          # 0 in the niche -> 1 at 3 mm outside
    print("niche box mm: x", round(c0 * res, 1), "-", round(c1 * res, 1), " y from top", round(r0 * res, 1), "-", round(r1 * res, 1))
    if not plain:
        # sharper Treasury (unsharp mask, limited), rough sandstone on the frame
        sharp = np.clip(Hrel - gaussian_filter(Hrel, 1.2 / res), -1.2, 1.0)
        Hrel = Hrel + 0.8 * sharp * (1 - rock) - TREASURY_DROP * (1 - rock)        # Treasury a little deeper than the rock
        lp = gaussian_filter(Hrel, 4 / res)
        Hrel = Hrel + rock * np.maximum(0.0, ROCK_MIN - lp)                         # low parts of the rock frame lifted
        Hrel = Hrel + rock * 1.1 * sandstone(Hrel.shape, res, rng)
        # chipped opening of the niche: the frame lip within 3 mm of the niche drops a little, unevenly
        dn = distance_transform_edt(~niche) * res
        lip = np.clip(1 - dn / 3.0, 0, 1) * (dn > 0) * np.clip(1.2 + 1.5 * noise(Hrel.shape, res, rng, 4), 0, 3.5)
        Hrel = Hrel - lip
    nb = int(round(band_h / res))
    band = frame_h + (rock_texture(nb, W, res, seed) if plain else 1.0 + 1.1 * sandstone((nb, W), res, rng))
    nbl = int(6 / res)
    for k in range(nbl):
        t = (k + 1) / (nbl + 1); t = t * t * (3 - 2 * t)
        band[k] = (1 - t) * Hrel[-1] + t * band[k]
    Hall = np.vstack([Hrel, band])
    nr = Hall.shape[0]
    rows_b = np.nonzero(mask[int(0.9 * mask.shape[0]):].any(0))[0]
    xl, xr = rows_b.min() * res, rows_b.max() * res
    xc = (xl + xr) / 2
    zt = band_h * 0.54
    prof = unary_union([hook_profile(zt, rp=0.0), box(-8.0, zt - 9.0, 0.5, zt)])
    hx = xc + hook_pitch * (np.arange(n_hooks) - (n_hooks - 1) / 2)
    Y, X = np.mgrid[0:nr, 0:W]
    Xmm, Ymm = X * res, (nr - 1 - Y) * res
    # outline
    slab_poly = outline_polygon(np.vstack([mask, np.zeros((nb, W), bool)]), res, nr)
    rng2 = np.random.default_rng(seed)
    xs = np.linspace(xl, xr, 60)
    yb = 0.6 + np.abs(gaussian_filter(rng2.normal(0, 1.2, 60), 2))
    band_poly = Polygon([(xl, band_h + 8.0)] + list(zip(xs, yb)) + [(xr, band_h + 8.0)]).buffer(0)
    band_poly = band_poly.buffer(-2, join_style=1).buffer(2, join_style=1)
    outline = unary_union([slab_poly, band_poly]).buffer(0.3).buffer(-0.3)
    if outline.geom_type != "Polygon":
        outline = max(outline.geoms, key=lambda p: p.area)
    outline = Polygon(outline.exterior)
    if not plain:
        # chipped, worn outer edges: irregular outline + rounded top edge
        ins = rasterize(outline, nr, W, res)
        dist = distance_transform_edt(ins) * res
        chip = np.clip(0.6 + 0.9 * noise(Hall.shape, res, rng, 12) + 2.6 * (noise(Hall.shape, res, rng, 8) > 1.7), 0, 4.0)
        disk = np.hypot(*np.mgrid[-5:6, -5:6]) <= 5
        ins2 = binary_opening(dist > chip, disk)
        dist2 = distance_transform_edt(ins2) * res
        A = np.clip(1.8 + 0.6 * noise(Hall.shape, res, rng, 10), 0.8, 3.0)
        Hall = np.maximum(Hall - A * np.clip(1 - dist2 / 5.0, 0, 1) ** 2, floor)
        outline = outline_polygon(ins2, res, nr).buffer(-0.8).buffer(0.8)
    surfs = [float(np.median(Hall[(np.abs(Xmm - cx) < 4) & (Ymm > zt - 9) & (Ymm < zt)])) for cx in hx]
    solid = to_mf(heightfield_solid(Hall, res))
    solid = solid ^ mf.Manifold.extrude(cross_section(outline), float(Hall.max()) + 20).translate([0, 0, -5])
    hooks = []
    for cx, surf in zip(hx, surfs):
        h = trimesh.creation.extrude_polygon(prof, 8.0)
        h.apply_transform(np.array([[0, 0, 1, cx - 4.0], [0, 1, 0, 0], [1, 0, 0, surf], [0, 0, 0, 1.0]]))
        if h.volume < 0: h.invert()
        hooks.append(to_mf(h))
    solid = mf.Manifold.batch_boolean([solid] + hooks, mf.OpType.Add)
    ky = band_h + 0.62 * (nr - nb) * res
    keys = []
    for cx in (xl + 21.0, xr - 21.0):
        fp = (np.abs(Xmm - cx) < 9) & (Ymm > ky - 7) & (Ymm < ky + 18)
        keys.append((round(cx, 1), round(float(Hall[fp].min()), 1)))
        head = mf.Manifold.extrude(cross_section(slot(cx, ky, ky + 11, 9.6)), 8.0).translate([0, 0, -0.5])
        lipreg = box(cx - 9, ky - 7, cx + 9, ky + 18).difference(slot(cx, ky, ky, 9.6)).difference(slot(cx, ky, ky + 11, 4.6))
        solid = (solid - head) + mf.Manifold.extrude(cross_section(lipreg), 3.5)
    out = to_tm(solid)
    keep = [b for b in out.split(only_watertight=False) if len(b.faces) > 12 and abs(b.volume) > 1.0]
    out = trimesh.util.concatenate(keep); out.merge_vertices()
    out.apply_translation(-out.bounds[0] * [1, 1, 0])
    return out, Hall, dict(size=np.round(out.extents, 1).tolist(), keys=keys, hooks_surf=[round(s, 1) for s in surfs])


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("glb"); ap.add_argument("out"); ap.add_argument("--plain", action="store_true")
    ap.add_argument("--style", default="strata")
    a = ap.parse_args()
    STYLE = a.style
    o = Path(a.out); o.mkdir(parents=True, exist_ok=True)
    m, Hall, info = build(a.glb, a.plain)
    m.export(o / "petra_relief.stl"); np.save(o / "heights.npy", Hall.astype(np.float32))
    print("watertight", m.is_watertight, "bodies", len(m.split(only_watertight=False)), "faces", len(m.faces), info)
