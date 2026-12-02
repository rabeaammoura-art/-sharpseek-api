"""Layered 3D keychain from the owner's layered SVG (clean vector layers, mm units, y down).
usage: python build_svg.py LAYERED.svg OUT_DIR [--width 85]  -> OUT_DIR/stl/*.stl, mercedes_keychain.3mf, relief.png
Heights (mm): base black 1.2 | body green 3.0 | creases 2.4 | black trim 2.2 | silver 3.8 | headlight white 4.0 | star 4.4 | plate (border+white+text) 3.8
Own key ring (hole 4.4 mm) replaces the SVG's small C-ring."""
import argparse, re, sys
from pathlib import Path
import numpy as np, trimesh
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union
from shapely import affinity
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from threemf import build_project_settings, write_bambu_3mf
ap = argparse.ArgumentParser(); ap.add_argument("svg"); ap.add_argument("out"); ap.add_argument("--width", type=float, default=85.0)
ap.add_argument("--fast", action="store_true", help="flush, thinner heights (fewer colour-change layers): base 1.0, body 2.6, details 3.0")
ap.add_argument("--thin", action="store_true", help="2.4 mm total: base 0.8, body 1.8, details 2.2-2.4 (multiples of 0.2)")
ap.add_argument("--mode", default="full", choices=("full", "body", "plate"), help="body = no plate (window left open), plate = only the plate insert (white + black text/border)")
ap.add_argument("--copies", default="1x1", help="COLSxROWS pieces on one plate (they share every colour change)")
a = ap.parse_args(); out = Path(a.out); (out / "stl").mkdir(parents=True, exist_ok=True)
txt = open(a.svg, encoding="utf-8").read()
def geom_of(d):                                   # evenodd: XOR of all sub-paths
    g = None
    for sp in re.findall(r"M[^M]*", d):
        pts = [tuple(map(float, m)) for m in re.findall(r"(-?\d+\.?\d*),(-?\d+\.?\d*)", sp)]
        if len(pts) < 3: continue
        p = Polygon(pts).buffer(0)
        g = p if g is None else g.symmetric_difference(p)
    return g
L = {}
for m in re.finditer(r'<g id="([^"]*)"[^>]*>(.*?)</g>', txt, re.S):
    gs = [geom_of(d) for d in re.findall(r'<path[^>]*d="([^"]*)"', m.group(2))]
    L[m.group(1)] = unary_union([g for g in gs if g is not None])
_s = a.width / 85.0; _R = 4.2 / _s; _r = 2.2 / _s          # ring size in real mm (hole 4.4 mm whatever the width)
ring = Point(6.1 - _R, 19.4).buffer(_R).difference(Point(6.1 - _R, 19.4).buffer(_r))
base = L["Base_Black"].intersection(box(5.6, -10, 100, 60))      # drop the SVG's small C-ring
base = base.buffer(0)
T = dict(plate=3.8, star=4.4, lamp=4.0, silver=3.8, trim=2.2, crease=2.4, body=3.0, ring=3.0, base=1.2)
if a.fast: T = dict(plate=3.0, star=3.0, lamp=3.0, silver=3.0, trim=2.6, crease=2.6, body=2.6, ring=3.0, base=1.0)
if a.thin: T = dict(plate=2.2, star=2.4, lamp=2.4, silver=2.2, trim=1.6, crease=1.6, body=1.8, ring=2.4, base=0.8)
spec = [  # name, geometry, filament, z top (priority: first = on top)
    ("plate_text", L["Plate_Text_10_38709"], "black", T["plate"]),
    ("plate_insert", L["Plate_Insert_White"], "white", T["plate"]),
    ("plate_border", L["Plate_Border_Black"], "black", T["plate"]),
    ("star", L["Mercedes_Star_Raised"], "white", T["star"]),
    ("headlights", L["Headlights_White_Inner"], "white", T["lamp"]),
    ("silver", L["Silver_Grille_Lights_Bumper"], "silver", T["silver"]),
    ("black_trim", L["Black_Recessed_Trim_Creases"], "black", T["trim"]),
    ("creases", L["Hood_Creases_Recessed_BodyColor"], "green", T["crease"]),
    ("body", L["Car_Body_Variable"], "green", T["body"])]
BASE_T = T['base']
taken = ring; layers = []
for name, g, fil, zt in spec:
    ex = g.difference(taken).buffer(0)
    taken = taken.union(g).buffer(0)
    layers.append((name, ex, fil, zt))
def ext(g, z0, z1):
    ms = []
    for p in (g.geoms if hasattr(g, "geoms") else [g]):
        if isinstance(p, Polygon) and p.area > 0.002:
            for q in (p.simplify(0.02), p.buffer(0.03).buffer(-0.03).simplify(0.03), p.buffer(-0.03).buffer(0.03).simplify(0.05)):
                qs = [r for r in (q.geoms if hasattr(q, "geoms") else [q]) if isinstance(r, Polygon) and r.area > 0.002]
                tri = [trimesh.creation.extrude_polygon(r, z1 - z0) for r in qs]
                if tri and all(t.is_watertight for t in tri): break
            for m in tri: m.apply_translation([0, 0, z0]); ms.append(m)
    return ms
parts = {k: [] for k in ("black", "green", "silver", "white")}
if a.mode == "plate": pass
elif a.thin:      # key ring in the body colour (green): black then only reaches the trim height, except the plate
    parts["black"] += ext(base.difference(ring).buffer(0), 0, BASE_T); parts["green"] += ext(ring, 0, T['ring'])
else:
    parts["black"] += ext(base.union(ring).buffer(0), 0, BASE_T) + ext(ring, BASE_T, T['ring'])
PL = ("plate_text", "plate_insert", "plate_border")
if a.mode == "body":
    plate_all = unary_union([g for n, g, f, z in layers if n in PL])
    layers = [x for x in layers if x[0] not in PL]
    base = base.difference(plate_all.buffer(0.0)).buffer(0)
if a.mode == "plate":
    d = {n: g for n, g, f, z in layers if n in PL}
    layers = [("plate_text", d["plate_text"], "black", T["plate"]), ("plate_border", d["plate_border"], "black", T["plate"]), ("plate_insert", d["plate_insert"], "white", T["plate"])]
    base = Polygon(); BASE_T = 0.0
grp = {}
for name, g, fil, zt in layers: grp.setdefault((fil, zt), []).append(g)      # same colour + same height -> one solid (no pinch edges)
for (fil, zt), gs in grp.items(): parts[fil] += ext(unary_union(gs).buffer(-0.02), BASE_T, zt)
s = a.width / 85.0; cx, cy = 42.5, 19.4
def finish(ms):
    for q in ms:
        q.vertices = np.c_[(q.vertices[:, 0]-cx)*s, -(q.vertices[:, 1]-cy)*s, q.vertices[:, 2]]; q.invert()
    bad = [q for q in ms if not q.is_volume]
    if bad: print("dropping", len(bad), "non-volume pieces", [(round(q.area, 2), q.bounds[:, :2].round(1).tolist()) for q in bad])
    ms = [q for q in ms if q.is_volume]
    m = trimesh.boolean.union(ms, engine="manifold"); m.merge_vertices(); return m
meshes = {k: finish(v) for k, v in parts.items() if v}
for k, m in meshes.items(): m.export(out / "stl" / f"mercedes__{k}.stl"); print(k, m.is_watertight, round(m.volume, 1))
b = trimesh.util.concatenate(list(meshes.values())).bounds; print("size mm", (b[1]-b[0]).round(1).tolist())
mid = ((b[0][0]+b[1][0])/2, (b[0][1]+b[1][1])/2)
for m in meshes.values(): m.apply_translation([-mid[0], -mid[1], 0])
tpl = (Path(__file__).resolve().parents[1] / "config" / "bambu_project_4fil_pla.config").read_bytes()
import json
def fixed_settings(txt, n=4):
    cfg = json.loads(txt); one = [('0' if i == j else '280') for i in range(n) for j in range(n)]
    cfg['flush_volumes_matrix'] = one * 2; cfg['flush_volumes_vector'] = ['1', '1'] * n; return json.dumps(cfg, indent=4)
cols = ["#1A1A1A", "#6B7B58", "#CBD5E1", "#FFFFFF"]
plist = [(k, meshes[k], i+1) for i, k in enumerate(("black", "green", "silver", "white")) if k in meshes]
nc, nr = map(int, a.copies.lower().split("x")); pw, ph = a.width + 8, 36.0 * s + 8
if nc * nr == 1:
    write_bambu_3mf(str(out / "mercedes_keychain.3mf"), plist, center=(110, 110), name="mercedes_keychain", project_settings=fixed_settings(build_project_settings(tpl, cols, (230, 40, 30))))
else:
    from threemf import write_bambu_3mf_multi
    objs = [(f"keychain_{r}_{c}", plist, (150 + (c - (nc-1)/2) * pw, 130 + (r - (nr-1)/2) * ph)) for r in range(nr) for c in range(nc)]
    write_bambu_3mf_multi(str(out / "mercedes_keychain.3mf"), objs, fixed_settings(build_project_settings(tpl, cols, (150, 40, 30))))
# shaded relief (10 px/mm)
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
R = 14; x0, y0 = -5.5, -1; Wp, Hp = int(95*R), int(43*R)
z = np.zeros((Hp, Wp)); col = np.full((Hp, Wp, 3), 255, np.uint8)
cmap = {"black": (30, 30, 30), "green": (107, 123, 88), "silver": (203, 213, 225), "white": (255, 255, 255)}
def paint(g, zt, c):
    zi = Image.new("F", (Wp, Hp), 0); ci = Image.new("L", (Wp, Hp), 0)
    for p in (g.geoms if hasattr(g, "geoms") else [g]):
        if not isinstance(p, Polygon) or p.is_empty: continue
        tr = lambda pts: [((x-x0)*R, (y-y0)*R) for x, y in pts]
        ImageDraw.Draw(ci).polygon(tr(p.exterior.coords), fill=255)
        for h in p.interiors: ImageDraw.Draw(ci).polygon(tr(h.coords), fill=0)
    m = np.array(ci) > 0; z[m] = zt; col[m] = c
paint(base.difference(ring), BASE_T, cmap["black"]); paint(ring, T['ring'], cmap["green" if a.thin else "black"])
for name, g, fil, zt in layers[::-1]: paint(g, zt, cmap[fil])
zs = ndi.gaussian_filter(z, 1.0); gy, gx = np.gradient(zs, 1/R)
n = np.dstack([-gx, -gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
sh = 0.5 + 0.7*np.clip(n @ np.array([-0.5, -0.6, 0.62]), 0, 1)
img = np.clip(col*sh[..., None], 0, 255).astype(np.uint8); img[z == 0] = 255
Image.fromarray(img).save(out / "relief.png"); print("ok")
