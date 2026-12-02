"""Car-front keychain the way the reference (Pixely) video makes them: ONE slab in the customer's car colour with the details CUT OUT
(headlights, grille slots, bumper slits), a hanging ear, and a window for the plate; the plate is a separate white insert with black digits
that drops in from the back.  Body = 1 colour, no colour changes.
  ORIGINAL_NUMBER=<number on the input plate> python keychain/make_w115_pixely.py PATH_TO_w115_exact_keychain.3mf [PLATE_NUMBER]
The input 3MF is only a guide (silhouette and where the details are).  Output: keychain/out_pixely/ (git-ignored):
  keychain_body.3mf (1 colour)   plate_insert.3mf (white + black digits)   preview.png"""
import os, sys, json, numpy as np, trimesh
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union
from shapely import affinity
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); OUT = os.path.join(HERE, 'out_pixely'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'cad')); sys.path.insert(0, HERE)
from threemf import build_project_settings, write_bambu_3mf
import plate_font as pf
SRC = sys.argv[1]; NUMBER = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('PLATE_NUMBER', '00-00000')
ORIGINAL = os.environ.get('ORIGINAL_NUMBER') or sys.exit('set ORIGINAL_NUMBER = the number written on the input 3MF plate')
BODY_COLOUR = os.environ.get('BODY_COLOUR', '#B7C28F')
T, C, FL = 3.5, 0.10, 0.7                      # body thickness, fit clearance, insert flange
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
def simplify(g, w, minarea):
    r = w / 2; g = g.buffer(r * 0.4).buffer(-r * 0.4 - r).buffer(r)
    return unary_union([q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.area > minarea])
def parts_of(g): return list(g.geoms) if hasattr(g, 'geoms') else [g]

# silhouette + ear
sil = section(G['Base_Black'], 1.0); sil = Polygon(sil.exterior) if sil.geom_type == 'Polygon' else unary_union([Polygon(q.exterior) for q in sil.geoms])
sil = sil.intersection(box(4.3, -1e3, 1e3, 1e3)).buffer(-5.0).buffer(5.0).buffer(0.6).buffer(-0.6); b = sil.bounds; cx = (b[0] + b[2]) / 2     # (the original side ear, x<4.3, is cropped: the body is symmetric about x=44.5)
ear = Point(cx, b[3] + 1.8).buffer(5.0, 48); hole = Point(cx, b[3] + 2.3).buffer(2.3, 48)
outline = unary_union([sil, ear]).difference(hole).buffer(0.03, join_style=2).buffer(-0.03, join_style=2)

# plate window (where the original has its plate) + the cut-out details
pc = section(G['Plate_Border_Black'], 3.0).centroid; PW, PH = 28.0, 7.6
window = box(pc.x - PW / 2, pc.y - PH / 2, pc.x + PW / 2, pc.y + PH / 2).buffer(0.8, join_style=1).buffer(-0.8, join_style=1)
chrome = simplify(section(G['Chrome_Headlights_Raised'], 3.5), 1.2, 6.0); trim = simplify(section(G['Black_Recessed_Grille_Trim'], 2.3), 1.2, 6.0)
cut = []
for q in parts_of(chrome):                                         # headlights (big) and bumper slits (long, thin)
    bb = q.bounds
    if q.area > 100 and (bb[3] - bb[1]) > 10: cut.append(q.buffer(-0.7))
    elif (bb[2] - bb[0]) > 20 and (bb[3] - bb[1]) < 6 and q.area < 80: cut.append(q.buffer(-0.7))
for q in parts_of(trim):                                           # grille slats: shrink so that 1.2 mm bars stay between them
    bb = q.bounds
    if 25 < bb[0] + (bb[2] - bb[0]) / 2 < 65 and 11 < bb[1] and bb[3] < 27 and q.area > 40: cut.append(q.buffer(-0.6))
def rounded_box(q, r):                                              # clean rounded rectangle of the same extent
    bb = q.bounds; return box(*bb).buffer(-r).buffer(r)
cut = [rounded_box(c, 1.6 if c.area > 100 else 0.7) for c in cut if not c.is_empty]
cut = unary_union(cut).difference(window.buffer(1.6)).intersection(sil.buffer(-1.5))
cut = unary_union([q for q in parts_of(cut) if q.area > 4.0])
print('cut-outs:', len(parts_of(cut)), 'area %.0f mm2' % cut.area)

body2d = outline.difference(cut).difference(window)
pocket = window.buffer(FL + C, join_style=2)                       # back half: room for the insert's flange
body = trimesh.boolean.union([ext(body2d.difference(pocket), 0, 1.5), ext(body2d, 1.5, T)], engine='manifold')
c = body.bounds.mean(axis=0); body.apply_translation([-c[0], -c[1], 0])
tpl = open(os.path.join(ROOT, 'cad', 'config', 'bambu_project_4fil_pla.config'), 'rb').read()
ps = json.loads(build_project_settings(tpl, [BODY_COLOUR, '#FFFFFF', '#101010', '#101010'], None)); ps['detect_thin_wall'] = '1'
write_bambu_3mf(os.path.join(OUT, 'keychain_body.3mf'), [('body', body, 1)], center=(140.0, 160.0), name='keychain_body', project_settings=json.dumps(ps))
body.export(os.path.join(OUT, 'keychain_body.stl'))

# plate insert: white block (window size, front 0.5 mm below the body front) + flange at the back, black digits on top
ins_w = window.buffer(-C, join_style=2); flange = window.buffer(FL, join_style=2).difference(ins_w.buffer(0.0))
white = trimesh.boolean.union([ext(ins_w, 0, T - 0.5), ext(window.buffer(FL, join_style=2), 0, 1.5)], engine='manifold')
label, glyphs, gh, x0, yb = pf.original_glyphs(G[TEXT], ORIGINAL)
digits, xe = pf.number_polygon(glyphs, gh, NUMBER, 0.0, 0.0); k = 4.4 / gh; digits = affinity.scale(digits, k, k, origin=(0, 0)); w = digits.bounds[2] - digits.bounds[0]
if w > PW - 3.0: digits = affinity.scale(digits, (PW - 3.0) / w, 1.0, origin=(0, 0)); w = PW - 3.0
digits = affinity.translate(digits, pc.x - w / 2 - digits.bounds[0], pc.y - 2.2).buffer(0.1)
ink = ext(digits, T - 0.7, T - 0.1)                                # 0.4 mm on top, overlapping the white by 0.2 mm
cc = white.bounds.mean(axis=0)
for m in (white, ink): m.apply_translation([-cc[0], -cc[1], 0])
tpl4 = json.loads(build_project_settings(tpl, ['#FFFFFF', '#101010', '#101010', '#101010'], (200.0, 120, 14))); tpl4['detect_thin_wall'] = '1'
write_bambu_3mf(os.path.join(OUT, 'plate_insert.3mf'), [('insert_white', white, 1), ('digits_black', ink, 2)], center=(140.0, 160.0), name='plate_insert', project_settings=json.dumps(tpl4))
white.export(os.path.join(OUT, 'insert_white.stl')); ink.export(os.path.join(OUT, 'insert_digits.stl'))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, a = plt.subplots(figsize=(10, 5))
for q in parts_of(body2d): a.fill(*q.exterior.xy, color=BODY_COLOUR); [a.fill(*i.xy, color='#222') for i in q.interiors]
for q in parts_of(window): a.fill(*q.exterior.xy, color='#fff')
for q in parts_of(digits): a.fill(*q.exterior.xy, color='#111')
a.set_facecolor('#222'); a.set_aspect('equal'); a.axis('off'); plt.savefig(os.path.join(OUT, 'preview.png'), dpi=90, facecolor='#222')
print('body size', body.extents.round(1), 'insert', white.extents.round(1))
