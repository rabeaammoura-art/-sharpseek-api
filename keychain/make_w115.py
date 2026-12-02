"""Mercedes W115 keychain: takes the owner's multi-part 3MF and rebuilds it print-ready.
  ORIGINAL_NUMBER=<number on the input plate> python keychain/make_w115.py PATH_TO_w115_exact_keychain.3mf [PLATE_NUMBER]
Changes: open meshes repaired part by part, key-ring ear on top (hole 4.6 mm, 3 mm thick), plate number in the original's digit style
(keychain/plate_font.py, label/frame kept).  Output: keychain/out_w115/ (git-ignored): w115_keychain.3mf + STL parts."""
import os, sys, json, numpy as np, trimesh, pymeshfix
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
from shapely import affinity
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); OUT = os.path.join(HERE, 'out_w115'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'cad')); sys.path.insert(0, HERE)
from threemf import build_project_settings, write_bambu_3mf
import plate_font as pf
SRC = sys.argv[1]; NUMBER = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('PLATE_NUMBER', '00-00000')
ORIGINAL = os.environ.get('ORIGINAL_NUMBER') or sys.exit('set ORIGINAL_NUMBER = the number written on the input 3MF plate')
BODY = os.environ.get('BODY_COLOUR', '#B8BCC2')
sc = trimesh.load(SRC); P = dict(sc.geometry.items())
TEXT = [n for n in P if n.startswith('Plate_Text')][0]

def section(m, z):
    s = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    p, _ = s.to_2D(to_2D=np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, -z], [0, 0, 0, 1]]))
    return unary_union(list(p.polygons_full)).buffer(0)
def ext(g, z0, z1):
    ms = []
    for q in (g.geoms if hasattr(g, 'geoms') else [g]):
        if q.area < 0.02: continue
        m = trimesh.creation.extrude_polygon(q.simplify(0.005), z1 - z0)
        if m.is_volume: ms.append(m)
    m = trimesh.boolean.union(ms, engine='manifold') if len(ms) > 1 else ms[0]
    m.apply_translation([0, 0, z0]); return m

def repair(m, name):
    """close the holes of every open component on its own; drop dust that cannot be closed"""
    m = m.copy(); m.merge_vertices(); out = []; before = abs(m.volume)
    for c in m.split(only_watertight=False):
        if not c.is_watertight:
            mf = pymeshfix.MeshFix(np.asarray(c.vertices, float), np.asarray(c.faces, int)); mf.repair()
            c = trimesh.Trimesh(np.asarray(mf.points), np.asarray(mf.faces).reshape(-1, 3), process=True)
        if c.volume < 0: c.invert()
        if c.is_watertight and c.volume > 0.02: out.append(c)
    r = trimesh.util.concatenate(out); print('%-28s volume %.1f -> %.1f mm3, parts %d' % (name, before, abs(r.volume), len(out))); return r
for n in P:
    if not P[n].is_watertight: P[n] = repair(P[n], n)

# the raised chrome starts at z=2.6 and in places nothing is under it (0.6 mm of air): add a pedestal of the same colour there
ch = P['Chrome_Headlights_Raised']; lf = section(ch, 2.65)
ped = lf.difference(section(P['Black_Recessed_Grille_Trim'], 2.3)).difference(section(P['Car_Body_Variable'], 2.3)).buffer(-0.12, join_style=2).buffer(0.0)
if not ped.is_empty and ped.area > 0.05:
    P['Chrome_Pedestal'] = ext(ped, 2.0, 3.0); print('pedestal under the chrome: %.1f mm2' % ped.area)

# the plate parts start at z=2.4: a pedestal under them as well (white under the insert, black under the border)
below = unary_union([section(P['Black_Recessed_Grille_Trim'], 2.3), section(P['Car_Body_Variable'], 2.3)])
for nm in ('Plate_Insert_White', 'Plate_Border_Black'):
    foot = section(P[nm], P[nm].bounds[0][2] + 0.1).difference(below).buffer(-0.12, join_style=2).buffer(0.0)
    if not foot.is_empty and foot.area > 0.05:
        P[nm.replace('_White', '_Pedestal').replace('_Black', '_Pedestal2')] = ext(foot, 2.0, P[nm].bounds[0][2] + 0.4); print('pedestal under', nm, round(foot.area, 1), 'mm2')

# key-ring ear on top, centred
base = P['Base_Black']; outline = section(base, 1.0); b = outline.bounds
solid = Polygon(outline.exterior) if outline.geom_type == 'Polygon' else outline
cx = (b[0] + b[2]) / 2; ear = Point(cx, b[3] + 1.8).buffer(5.0, 48); hole = Point(cx, b[3] + 2.3).buffer(2.3, 48)
base2d = unary_union([solid, ear]).difference(hole).buffer(0.03, join_style=2).buffer(-0.03, join_style=2)
zone = unary_union([ear, Point(cx, b[3] - 1).buffer(6.0)]).intersection(base2d.buffer(-0.25, join_style=2))
P['Base_Black'] = trimesh.boolean.union([ext(base2d, 0, 2.0), ext(zone, 0, 3.0)], engine='manifold')

# plate number
label, glyphs, gh, x0, ybase = pf.original_glyphs(P[TEXT], ORIGINAL); tb = P[TEXT].bounds
digits, xe = pf.number_polygon(glyphs, gh, NUMBER, x0, ybase); room = tb[1][0] - x0
if xe - x0 > room + 0.05: digits = affinity.scale(digits, room / (xe - x0), 1.0, origin=(x0, 0))
P[TEXT] = ext(unary_union([digits] + label).buffer(0), tb[0][2], tb[1][2])

slots = {n: 1 for n in P}; slots['Car_Body_Variable'] = 3
for n in P:
    if 'Insert' in n or 'Chrome' in n or n == 'Plate_Insert_Pedestal': slots[n] = 2     # the pedestal overlaps the chrome by 0.4 mm: the slicer fuses them
allb = trimesh.util.concatenate(list(P.values())).bounds; c = (allb[0] + allb[1]) / 2; parts = []
for n, m in P.items():
    m = m.copy(); m.apply_translation([-c[0], -c[1], 0]); m.export(os.path.join(OUT, n + '.stl')); parts.append((n, m, slots[n]))
tpl = open(os.path.join(ROOT, 'cad', 'config', 'bambu_project_4fil_petg.config'), 'rb').read()
ps = json.loads(build_project_settings(tpl, ['#000000', '#FFFFFF', BODY, '#000000'], (200.0, 120, 14))); ps['detect_thin_wall'] = '1'
write_bambu_3mf(os.path.join(OUT, 'w115_keychain.3mf'), parts, center=(140.0, 160.0), name='W115_keychain', project_settings=json.dumps(ps))
print('size', (allb[1] - allb[0]).round(1), 'slots', {n: s for n, s in slots.items()})
