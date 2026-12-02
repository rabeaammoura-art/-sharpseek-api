"""Layered 3D keychain from the traced colour layers (green base, silver / white / black raised parts, own key ring).
usage: python build3d.py LAYERS.npy OUT_DIR [--width 60]   -> OUT_DIR/stl/*.stl, mercedes_keychain.3mf, preview.png"""
import argparse, sys
from pathlib import Path
import numpy as np, trimesh
from scipy import ndimage as ndi
from shapely.geometry import Point, box, MultiPolygon, Polygon
from shapely.ops import unary_union
from shapely import affinity
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from trace_layers import polys_from_mask
from threemf import build_project_settings, write_bambu_3mf
ap = argparse.ArgumentParser(); ap.add_argument("layers"); ap.add_argument("out"); ap.add_argument("--width", type=float, default=60.0)
a = ap.parse_args(); out = Path(a.out); (out / "stl").mkdir(parents=True, exist_ok=True)
cls0 = np.load(a.layers)
BG, GR, SI, WH, BK = range(5)
F = 3                                                # smooth edges: blur the class probabilities at 3x resolution, then argmax
stack = np.stack([ndi.gaussian_filter(ndi.zoom((cls0 == k).astype(float), F, order=1), 3.2) for k in range(5)])
cls = stack.argmax(0); H, W = cls.shape
np.save(out / "cls3.npy", cls)
yy, xx = np.mgrid[0:H, 0:W]; yy = (yy + 0.5) / F - 0.5; xx = (xx + 0.5) / F - 0.5   # back to picture-pixel coordinates
keep = xx >= 214                                     # drop the old traced ring, own ring below
S = ndi.binary_fill_holes((cls != BG) & keep)
S = S.astype(bool)
sc = a.width / 995.0                                 # mm per picture pixel (car body 195..1190 px)
BASE, T_GR, T_SI, T_WH = 3.0, 3.6, 4.4, 4.6
ring = Point(165, 380).buffer(60).difference(Point(165, 380).buffer(33))   # hole ~4 mm: a real key ring fits
def polys(mask):
    g = polys_from_mask(mask, 6 * F * F)
    g = affinity.scale(g, 1 / F, 1 / F, origin=(0, 0))
    return g.simplify(0.12).buffer(0).difference(ring)
def biggest(g):
    return max(g.geoms, key=lambda q: q.area) if hasattr(g, "geoms") else g
def ext(g, z0, z1):
    ms = []
    for p in (g.geoms if hasattr(g, "geoms") else [g]):
        if isinstance(p, Polygon) and not p.is_empty and p.area > 0.5:
            for q in (p, p.buffer(0.4).buffer(-0.4).simplify(0.3), p.buffer(-0.3).buffer(0.3).simplify(0.3)):
                parts = q.geoms if hasattr(q, "geoms") else [q]
                tri = [trimesh.creation.extrude_polygon(r, z1 - z0) for r in parts if isinstance(r, Polygon) and r.area > 0.5]
                if tri and all(t.is_watertight for t in tri): break
            for m in tri: m.apply_translation([0, 0, z0]); ms.append(m)
    return ms
def finish(ms):
    for q in ms:
        q.vertices = np.c_[(q.vertices[:, 0]-693)*sc, -(q.vertices[:, 1]-385)*sc, q.vertices[:, 2]]
        q.invert()                                   # the y flip reverses the winding
    bad = [q for q in ms if not q.is_volume]
    if bad: print("dropping", len(bad), "non-volume pieces, area", round(sum(q.area for q in bad), 1))
    ms = [q for q in ms if q.is_volume]
    m = trimesh.boolean.union(ms, engine="manifold") if len(ms) > 1 else ms[0]
    m.merge_vertices(); return m
gr = {n: [] for n in ("green", "black", "silver", "white")}
gr["green"] += ext(biggest(polys(S).buffer(2).buffer(-2).buffer(-2.5).buffer(2.5)), 0, BASE) + ext(polys((cls == GR) & keep).buffer(-0.4), BASE, T_GR)
gr["silver"] += ext(polys((cls == SI) & keep), BASE, T_SI)
gr["white"] += ext(polys((cls == WH) & keep), BASE, T_WH)
bk = (cls == BK) & keep
grille = (xx > 470) & (xx < 915) & (yy > 262) & (yy < 492)
plate = (xx > 535) & (xx < 852) & (yy > 510) & (yy < 583)
hood = (yy < 345) & ~grille
low = yy > 600
gr["black"] += ext(polys(bk & plate), BASE, T_WH)
gr["black"] += ext(polys(bk & grille & ~plate), BASE, 3.4)
gr["black"] += ext(polys(bk & (hood | low) & ~grille & ~plate), BASE, 3.2)
gr["black"] += ext(polys(bk & ~grille & ~plate & ~hood & ~low), BASE, 4.0)
gr["black"] += ext(ring, 0, T_GR)
meshes = {n: finish(v) for n, v in gr.items()}
for n, m in meshes.items(): m.export(out / "stl" / f"mercedes__{n}.stl")
allm = trimesh.util.concatenate(list(meshes.values())); b = allm.bounds
print("size mm", (b[1]-b[0]).round(1).tolist(), "zmin", b[0][2].round(2))
mid = ((b[0][0]+b[1][0])/2, (b[0][1]+b[1][1])/2)
for m in meshes.values(): m.apply_translation([-mid[0], -mid[1], 0])
tpl = (Path(__file__).resolve().parents[1] / "config" / "bambu_project_4fil_pla.config").read_bytes()
cols = ["#6B8A4E", "#1A1A1A", "#B9BCC0", "#F2F2F2"]
plist = [("green", meshes["green"], 1), ("black", meshes["black"], 2), ("silver", meshes["silver"], 3), ("white", meshes["white"], 4)]
write_bambu_3mf(str(out / "mercedes_keychain.3mf"), plist, center=(110, 110), name="mercedes_keychain",
                project_settings=build_project_settings(tpl, cols, (200, 200, 30)))
# preview (tilted, flat shading by normal)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
fig = plt.figure(figsize=(11, 6), dpi=110); ax = fig.add_subplot(111, projection="3d")
for (n, m), c in zip(meshes.items(), cols):
    tri = m.vertices[m.faces]; nz = m.face_normals
    shade = (0.55 + 0.45*np.clip(nz @ np.array([-0.3, -0.4, 0.85]), 0, 1))[:, None]
    rgb = np.array(matplotlib.colors.to_rgb(c))[None]*shade
    ax.add_collection3d(Poly3DCollection(tri, facecolors=rgb, edgecolors="none"))
ax.set_xlim(-34, 34); ax.set_ylim(-34, 34); ax.set_zlim(0, 68); ax.set_box_aspect((68, 68, 68)); ax.view_init(52, -90); ax.axis("off")
fig.savefig(out / "preview.png", bbox_inches="tight"); print("ok")
