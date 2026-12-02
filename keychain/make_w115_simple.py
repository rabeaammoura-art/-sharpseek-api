"""W115 keychain, simple bold version (like the keychains in the Pixely reference video): ONE flat base 2 mm in the customer's car colour (BODY_COLOUR), a few big white raised details
(headlights, grille bars, bumper, plate), black digits on the white plate.  Only 2 colour changes while printing (no black/white alternation).
  ORIGINAL_NUMBER=<number on the input plate> python keychain/make_w115_simple.py PATH_TO_w115_exact_keychain.3mf [PLATE_NUMBER]
The input is the owner's 3MF: its silhouette and its details are only used as a guide (simplified to strokes >= 1.2 mm).
Output: keychain/out_simple/ (git-ignored): w115_simple_keychain.3mf (+ preview png, STL parts)."""
import os, sys, json, numpy as np, trimesh
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union
from shapely import affinity
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); OUT = os.path.join(HERE, 'out_simple'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'cad')); sys.path.insert(0, HERE)
from threemf import build_project_settings, write_bambu_3mf
import plate_font as pf
SRC = sys.argv[1]; NUMBER = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('PLATE_NUMBER', '00-00000')
ORIGINAL = os.environ.get('ORIGINAL_NUMBER') or sys.exit('set ORIGINAL_NUMBER = the number written on the input 3MF plate')
BASE_T, DETAIL_T, INK_T = 2.0, 1.2, 0.4
BODY_COLOUR = os.environ.get('BODY_COLOUR', '#B7C28F')        # the customer's car colour (the spool you load in slot 1)
DETAIL_COLOUR = os.environ.get('DETAIL_COLOUR', '#FFFFFF')    # white on dark / mid bodies; use a dark colour on very light bodies
sc = trimesh.load(SRC); G = dict(sc.geometry.items()); TEXT = [n for n in G if n.startswith('Plate_Text')][0]

def section(m, z):
    s = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    p, _ = s.to_2D(to_2D=np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, -z], [0, 0, 0, 1]]))
    return unary_union(list(p.polygons_full)).buffer(0)
def ext(g, z0, z1):
    ms = []
    for q in (g.geoms if hasattr(g, 'geoms') else [g]):
        if q.area < 0.05: continue
        m = trimesh.creation.extrude_polygon(q.simplify(0.01), z1 - z0)
        if m.is_volume: ms.append(m)
    m = trimesh.boolean.union(ms, engine='manifold') if len(ms) > 1 else ms[0]
    m.apply_translation([0, 0, z0]); return m
def simplify(g, w, minarea):       # merge gaps and drop strokes thinner than w, drop dust
    r = w / 2; g = g.buffer(r * 0.4).buffer(-r * 0.4 - r).buffer(r)
    return unary_union([q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.area > minarea])

# silhouette (smoothed) + ear
sil = section(G['Base_Black'], 1.0); sil = Polygon(sil.exterior) if sil.geom_type == 'Polygon' else unary_union([Polygon(q.exterior) for q in sil.geoms])
sil = sil.buffer(-5.0).buffer(5.0).buffer(0.6).buffer(-0.6)     # opening drops the original side ear and the thin 'shadow' slivers under the car
b = sil.bounds; cx = (b[0] + b[2]) / 2
ear = Point(cx, b[3] + 1.8).buffer(5.0, 48); hole = Point(cx, b[3] + 2.3).buffer(2.3, 48)
base2d = unary_union([sil, ear]).difference(hole).buffer(0.03, join_style=2).buffer(-0.03, join_style=2)
zone = unary_union([ear, Point(cx, b[3] - 1).buffer(6.0)]).intersection(base2d.buffer(-0.25, join_style=2))     # ear + root 3 mm thick

# plate: a white rectangle where the original has its plate, a bit bigger
pc = section(G['Plate_Border_Black'], 3.0).centroid; PW, PH = 28.0, 7.6
plate = box(pc.x - PW / 2, pc.y - PH / 2, pc.x + PW / 2, pc.y + PH / 2).buffer(0.8, join_style=1).buffer(-0.8, join_style=1)

# white details: big shapes only
chrome = simplify(section(G['Chrome_Headlights_Raised'], 3.5), 1.2, 6.0); trim = simplify(section(G['Black_Recessed_Grille_Trim'], 2.3), 1.2, 6.0)
white = unary_union([chrome, trim]).difference(plate.buffer(1.0)).intersection(sil.buffer(-0.4))
white = simplify(unary_union([white, plate]), 0.6, 6.0).buffer(0)

# digits in the original's style, bigger (4.4 mm high) and a little bolder
label, glyphs, gh, x0, yb = pf.original_glyphs(G[TEXT], ORIGINAL)
digits, xe = pf.number_polygon(glyphs, gh, NUMBER, 0.0, 0.0); k = 4.4 / gh
digits = affinity.scale(digits, k, k, origin=(0, 0)); w = digits.bounds[2] - digits.bounds[0]
if w > PW - 3.0: digits = affinity.scale(digits, (PW - 3.0) / w, 1.0, origin=(0, 0)); w = PW - 3.0
digits = affinity.translate(digits, pc.x - w / 2 - digits.bounds[0], pc.y - 4.4 / 2).buffer(0.1)

base = trimesh.boolean.union([ext(base2d, 0, BASE_T), ext(zone, 0, 3.0)], engine='manifold')
det = ext(white, BASE_T - 0.2, BASE_T + DETAIL_T)                      # overlaps the base by 0.2 mm
ink = ext(digits, BASE_T + DETAIL_T - 0.2, BASE_T + DETAIL_T + INK_T)  # overlaps the white plate by 0.2 mm
allb = trimesh.util.concatenate([base, det, ink]).bounds; c = (allb[0] + allb[1]) / 2
parts = []
for n, m, s in (('Body', base, 1), ('Details', det, 2), ('Plate_Digits', ink, 3)):
    m = m.copy(); m.apply_translation([-c[0], -c[1], 0]); m.export(os.path.join(OUT, n + '.stl')); parts.append((n, m, s))
tpl = open(os.path.join(ROOT, 'cad', 'config', 'bambu_project_4fil_pla.config'), 'rb').read()
ps = json.loads(build_project_settings(tpl, [BODY_COLOUR, DETAIL_COLOUR, '#101010', '#101010'], (200.0, 120, 14))); ps['detect_thin_wall'] = '1'
write_bambu_3mf(os.path.join(OUT, 'w115_simple_keychain.3mf'), parts, center=(140.0, 160.0), name='W115_simple_keychain', project_settings=json.dumps(ps))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, a = plt.subplots(figsize=(10, 5))
for g, col in ((base2d, BODY_COLOUR), (white, DETAIL_COLOUR), (digits, '#111')):
    for q in (g.geoms if hasattr(g, 'geoms') else [g]):
        a.fill(*q.exterior.xy, color=col); [a.fill(*i.xy, color='#fff') for i in q.interiors]
a.set_aspect('equal'); a.axis('off'); plt.savefig(os.path.join(OUT, 'preview.png'), dpi=90)
print('size', (allb[1] - allb[0]).round(1), 'white area %.0f mm2' % white.area)
