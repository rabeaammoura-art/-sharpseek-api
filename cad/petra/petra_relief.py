"""Petra Treasury key holder from a GENERATED 3D slab (image-to-3D of the owner's picture; the mesh is NOT in git).

The dense generated mesh becomes a face-up relief (front heightmap: no undercuts, no supports, flat back on the bed).
Under it: a stone band of the same rock with 5 printed J hooks coming straight out of the stone (owner 2026-12-16:
no rail). Two keyhole slots in the back, high in the side frames (the piece hangs below the screws). One colour.

Usage: python petra_relief.py slab.glb out_dir [--width 200] [--frame-h 24] [--band 36] [--res 0.3]
Output: petra_relief.stl in print orientation (back on the bed, top of the wall piece toward +Y), heights.npy.
"""
import argparse, math, sys
from pathlib import Path
import numpy as np
import trimesh
import manifold3d as mf
from scipy.ndimage import gaussian_filter, gaussian_filter1d, binary_closing, binary_opening, distance_transform_edt
from shapely.geometry import Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

sys.path.insert(0, str(Path(__file__).resolve().parent))
from depthmap import depth_map
from petra_keyholder import to_mf, to_tm, slot, hook_profile

GLB_TO_WALL = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])   # glb (x, y up, z front) -> wall


def heightfield_solid(Hg, res):
    """closed solid: top z = Hg (array row 0 = top of the piece, i.e. largest y), flat bottom z = 0."""
    nr, nc = Hg.shape
    ys = (nr - 1 - np.arange(nr)) * res
    xs = np.arange(nc) * res
    X, Y = np.meshgrid(xs, ys)
    top = np.stack([X.ravel(), Y.ravel(), Hg.ravel()], 1)
    idx = np.arange(nr * nc).reshape(nr, nc)
    a, b, c, d = idx[:-1, :-1].ravel(), idx[:-1, 1:].ravel(), idx[1:, :-1].ravel(), idx[1:, 1:].ravel()
    faces = [np.stack([a, c, d], 1), np.stack([a, d, b], 1)]                  # normals +z
    ring = np.array(list(idx[0, :]) + list(idx[1:, -1]) + list(idx[-1, -2::-1]) + list(idx[-2:0:-1, 0]))  # clockwise from +z
    bot = top[ring].copy(); bot[:, 2] = 0.0
    bidx = len(top) + np.arange(len(ring))
    V = np.vstack([top, bot, [[xs.mean(), ys.mean(), 0.0]]])
    nxt = np.roll(np.arange(len(ring)), -1)
    side = [np.stack([ring, ring[nxt], bidx[nxt]], 1), np.stack([ring, bidx[nxt], bidx], 1)]
    bottom = np.stack([bidx[nxt], np.full(len(ring), len(V) - 1), bidx], 1)
    return trimesh.Trimesh(V, np.vstack(faces + side + [bottom]), process=False)


def outline_polygon(mask, res, nr):
    """largest outer contour of a boolean mask (rows of the full heightmap with nr rows) as a shapely polygon in mm."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig = plt.figure()
    cs = plt.contour(np.pad(mask.astype(float), 1), levels=[0.5])
    polys = []
    for p in cs.get_paths():
        for v in p.to_polygons():
            if len(v) > 3:
                polys.append(Polygon(np.c_[(v[:, 0] - 1) * res, (nr - 1 - (v[:, 1] - 1)) * res]).buffer(0))
    plt.close(fig)
    return max(polys, key=lambda p: p.area).simplify(0.15)


def cross_section(poly):
    """shapely polygon (any ring orientation, with holes) -> manifold CrossSection."""
    poly = orient(poly, 1.0)                                           # outer ring counter-clockwise, holes clockwise
    return mf.CrossSection([np.asarray(poly.exterior.coords[:-1])] + [np.asarray(i.coords[:-1]) for i in poly.interiors])


def rock_texture(rows, cols, res, seed, layer=5.5, amp=1.0, bump=0.6):
    """sandstone look (mm, mean 0): wavy horizontal strata, each layer rounded at its top with a small step under it,
    some layers stronger than others, soft bumps, and the bottom edge worn down."""
    rng = np.random.default_rng(seed)
    y = (rows - 1 - np.arange(rows))[:, None] * res                     # 0 at the bottom edge
    wave = gaussian_filter1d(rng.normal(0, 1, cols), 14 / res)
    wave = 1.8 * wave / (wave.std() + 1e-9)
    phase = (y + wave[None, :]) / layer
    k = np.floor(phase).astype(int)
    saw = phase - k
    amps = amp * (0.45 + rng.random(k.max() - k.min() + 2))
    h = amps[k - k.min()] * (1 - (1 - saw) ** 2)
    b = gaussian_filter(rng.normal(0, 1, (rows, cols)), 3 / res)
    h = gaussian_filter(h, 0.5 / res) + bump * b / (b.std() + 1e-9)
    h -= 1.6 * (1 - np.clip(y / 4.0, 0, 1)) ** 2                          # worn bottom edge
    return np.clip(h - np.median(h), -3.0, 3.0)


def build(glb, width=200.0, frame_h=24.0, s_in=0.5, s_out=0.4, band_h=36.0, res=0.3, floor=3.0, n_hooks=5,
          hook_pitch=36.0, seed=3, cut_mm=3.5):
    m = trimesh.load(glb, force="mesh")
    m.apply_transform(GLB_TO_WALL)
    m.apply_scale(width / m.extents[0])
    (x0, _, z0), (x1, _, z1) = m.bounds
    W, Hs = int((x1 - x0) / res) + 1, int((z1 - z0) / res) + 1
    D = depth_map(m.triangles, x0, z1, res, W, Hs)                      # front-most y per pixel (front = -y)
    hit = np.isfinite(D)
    mask = binary_opening(binary_closing(hit, np.ones((5, 5))), np.ones((3, 3)))
    _, (iy, ix) = distance_transform_edt(~hit, return_indices=True)
    D = D[iy, ix]                                                      # holes / outside: nearest hit
    # --- depth -> print height. Reference = the front of the rock frame (left and top strips) -> frame_h.
    fr = np.zeros_like(mask); fr[:, :int(0.12 * W)] = True; fr[:int(0.06 * Hs), :] = True
    Dfr = float(np.median(D[fr & mask]))
    d = D - Dfr                                                        # > 0 deeper than the frame, < 0 sticking out
    dmax = float(np.percentile(d[mask], 99.5))
    s_in = min(s_in, (frame_h - floor) / dmax)
    Hrel = frame_h - np.where(d >= 0, s_in * np.minimum(d, dmax), s_out * d)
    Hrel = np.clip(gaussian_filter(Hrel, 1.0), floor, None)
    # --- the last mm of the generated slab are its base-plate edge (a raised lip, then a groove): cut them off
    kc = int(round(cut_mm / res))
    Hrel, mask = Hrel[:-kc], mask[:-kc]
    # --- stone band under the slab: sandstone strata + soft bumps around the frame level, blended into the slab
    nb = int(round(band_h / res))
    band = frame_h + rock_texture(nb, W, res, seed)
    nbl = int(6 / res)
    for k in range(nbl):
        t = (k + 1) / (nbl + 1)
        t = t * t * (3 - 2 * t)
        band[k] = (1 - t) * Hrel[-1] + t * band[k]
    Hall = np.vstack([Hrel, band])
    nr = Hall.shape[0]
    rows_b = np.nonzero(mask[int(0.9 * mask.shape[0]):].any(0))[0]
    xl, xr = rows_b.min() * res, rows_b.max() * res
    xc = (xl + xr) / 2
    # --- hooks: root 8 mm into the stone, front of the root on the local stone surface
    zt = band_h * 0.54                                                 # notch bottom (hook spans zt-9 .. zt+6)
    prof = unary_union([hook_profile(zt, rp=0.0), box(-8.0, zt - 9.0, 0.5, zt)])
    hx = xc + hook_pitch * (np.arange(n_hooks) - (n_hooks - 1) / 2)
    Y, X = np.mgrid[0:nr, 0:W]
    Xmm, Ymm = X * res, (nr - 1 - Y) * res
    surfs = [float(np.median(Hall[(np.abs(Xmm - cx) < 4) & (Ymm > zt - 9) & (Ymm < zt)])) for cx in hx]
    # --- solid: heightfield cut to the outline (slab contour + band with a slightly rough bottom edge)
    slab_poly = outline_polygon(np.vstack([mask, np.zeros((nb, W), bool)]), res, nr)
    rng = np.random.default_rng(seed)
    xs = np.linspace(xl, xr, 60)
    yb = 0.6 + np.abs(gaussian_filter(rng.normal(0, 1.2, 60), 2))
    band_poly = Polygon([(xl, band_h + 8.0)] + list(zip(xs, yb)) + [(xr, band_h + 8.0)]).buffer(0)
    band_poly = band_poly.buffer(-2, join_style=1).buffer(2, join_style=1)
    outline = unary_union([slab_poly, band_poly]).buffer(0.3).buffer(-0.3)
    if outline.geom_type != "Polygon":
        outline = max(outline.geoms, key=lambda p: p.area)
    outline = Polygon(outline.exterior)
    solid = to_mf(heightfield_solid(Hall, res))
    solid = solid ^ mf.Manifold.extrude(cross_section(outline), float(Hall.max()) + 20).translate([0, 0, -5])
    hooks = []
    for cx, surf in zip(hx, surfs):
        h = trimesh.creation.extrude_polygon(prof, 8.0)                # (u, z_wall, along) -> print (x, y, z)
        h.apply_transform(np.array([[0, 0, 1, cx - 4.0], [0, 1, 0, 0], [1, 0, 0, surf], [0, 0, 0, 1.0]]))
        if h.volume < 0:
            h.invert()
        hooks.append(to_mf(h))
    solid = mf.Manifold.batch_boolean([solid] + hooks, mf.OpType.Add)
    # --- keyhole slots (screw head up to 9 mm, shank 4 mm), high in the left and right frames
    ky = band_h + 0.62 * (nr - nb) * res
    keys = []
    for cx in (xl + 21.0, xr - 21.0):
        fp = (np.abs(Xmm - cx) < 9) & (Ymm > ky - 7) & (Ymm < ky + 18)
        keys.append((round(cx, 1), round(float(Hall[fp].min()), 1)))
        head = mf.Manifold.extrude(cross_section(slot(cx, ky, ky + 11, 9.6)), 8.0).translate([0, 0, -0.5])
        lipreg = box(cx - 9, ky - 7, cx + 9, ky + 18).difference(slot(cx, ky, ky, 9.6)).difference(slot(cx, ky, ky + 11, 4.6))
        lips = mf.Manifold.extrude(cross_section(lipreg), 3.5)
        solid = (solid - head) + lips
    out = to_tm(solid)
    keep = [b for b in out.split(only_watertight=False) if len(b.faces) > 12 and abs(b.volume) > 1.0]
    out = trimesh.util.concatenate(keep)
    out.merge_vertices()
    out.apply_translation(-out.bounds[0] * [1, 1, 0])
    info = dict(size=np.round(out.extents, 1).tolist(), frame_ref_y=round(Dfr, 1), s_in=round(s_in, 3),
                max_h=round(float(Hall.max()), 1), hooks_x=[round(float(x), 1) for x in hx],
                hook_surface=[round(s, 1) for s in surfs], keyholes_x_minthick=keys, keyhole_y=round(ky, 1))
    return out, Hall, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("glb"); ap.add_argument("out")
    ap.add_argument("--width", type=float, default=200.0)
    ap.add_argument("--frame-h", type=float, default=24.0, help="print height of the rock frame front (mm)")
    ap.add_argument("--s-in", type=float, default=0.5, help="depth scale inside the niche (front view unchanged)")
    ap.add_argument("--s-out", type=float, default=0.4, help="depth scale for rock sticking out of the frame")
    ap.add_argument("--band", type=float, default=36.0, help="stone band under the slab for the hooks (mm)")
    ap.add_argument("--res", type=float, default=0.3, help="heightmap step (mm)")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    m, Hall, info = build(a.glb, a.width, a.frame_h, a.s_in, a.s_out, a.band, a.res)
    m.export(out / "petra_relief.stl")
    np.save(out / "heights.npy", Hall.astype(np.float32))
    print("watertight", m.is_watertight, "bodies", len(m.split(only_watertight=False)), "faces", len(m.faces),
          "volume cm3", round(m.volume / 1000, 1), info)


if __name__ == "__main__":
    main()
