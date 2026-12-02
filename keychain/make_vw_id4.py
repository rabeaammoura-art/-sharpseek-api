"""VW ID.4 keychain: takes the owner's multi-part 3MF, rebuilds it print-ready.
  ORIGINAL_NUMBER=<number on the input plate> python keychain/make_vw_id4.py PATH_TO_vw_id4_exact_keychain.3mf [PLATE_NUMBER]     (new number also from env PLATE_NUMBER; default is a dummy)
Changes: (1) open mesh of Black_Recessed_Trim rebuilt from its footprint, (2) bigger key-ring ear on top (hole 4.6 mm, wall 2.7 mm, 3 mm thick),
(3) the old small hole is filled, (4) plate number = the original's digit style (keychain/plate_font.py), the Arabic / JORDAN label kept.
Output: keychain/out/ (git-ignored): vw_id4_keychain.3mf (black / white / body colour, PETG, prime tower) + STL parts.
The input 3MF and the outputs are NOT committed (they carry a real plate number)."""
import os, sys, json, numpy as np, trimesh
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
from shapely import affinity
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'cad')); from threemf import build_project_settings, write_bambu_3mf
SRC = sys.argv[1]; NUMBER = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('PLATE_NUMBER', '00-00000')
BODY_COLOUR = os.environ.get('BODY_COLOUR', '#1B2B5A')
sc = trimesh.load(SRC); P = {n: g for n, g in sc.geometry.items()}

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

# (1) trim: the mesh is open, so rebuild it from its footprint (the top faces projected to xy), 0.6 mm thick like the original
t = P['Black_Recessed_Trim']; ztop = t.bounds[1][2]; zbot = t.bounds[0][2]
tri = t.vertices[t.faces]; keep = (np.abs(tri[:, :, 2] - ztop) < 1e-3).all(axis=1)
foot = unary_union([Polygon(x[:, :2]).buffer(0.002) for x in tri[keep] if Polygon(x[:, :2]).area > 1e-9]).buffer(-0.002).buffer(0)
P['Black_Recessed_Trim'] = ext(foot, zbot, ztop)
print('trim volume original %.0f  rebuilt %.0f mm3' % (t.volume, P['Black_Recessed_Trim'].volume))

# (1b) the white lights start at z=2.6 and in a few spots nothing is under them (0.6 mm of air): add a white pedestal there
lf = section(P['Lights_White_Raised'], 2.65)
under = unary_union([section(P['Black_Recessed_Trim'], 2.3), section(P['Car_Body_Variable'], 2.3), section(P['Base_Black'], 1.0).buffer(0).difference(lf).buffer(0).intersection(lf).buffer(0)]).buffer(0.0)
ped = lf.difference(section(P['Black_Recessed_Trim'], 2.3)).difference(section(P['Car_Body_Variable'], 2.3))
ped = ped.buffer(-0.05, join_style=2).buffer(0.0)   # a hair smaller than the light footprint: no shared edges
if not ped.is_empty and ped.area > 0.05:
    P['Lights_White_Raised'] = trimesh.boolean.union([P['Lights_White_Raised'], ext(ped, 2.0, 2.8)], engine='manifold')
    print('pedestal under lights: %.1f mm2' % ped.area)

# (2)+(3) base outline + ear, old hole filled
base = P['Base_Black']; outline = section(base, 1.0); b = outline.bounds
solid = Polygon(outline.exterior) if outline.geom_type == 'Polygon' else outline
cx = (b[0] + b[2]) / 2; ear = Point(cx, b[3] + 1.8).buffer(5.0, 48); hole = Point(cx, b[3] + 2.3).buffer(2.3, 48)
base2d = unary_union([solid, ear]).difference(hole).buffer(0.03, join_style=2).buffer(-0.03, join_style=2)   # closes corner-touching pinches (non-manifold edge)
ear_zone = unary_union([ear, Point(cx, b[3] - 1).buffer(6.0)]).intersection(base2d.buffer(-0.25, join_style=2))   # inset, so no edge is shared with the outline       # ear + root, thicker (3 mm)
P['Base_Black'] = trimesh.boolean.union([ext(base2d, 0, 2.0), ext(ear_zone, 0, 3.0)], engine='manifold')

# (4) plate number: the original's own digit style (narrow, 0.53 mm strokes) + its small Arabic / JORDAN label kept as is
sys.path.insert(0, HERE); import plate_font as pf
ORIGINAL = os.environ.get('ORIGINAL_NUMBER')            # the number written in the input file's plate (kept out of the repo)
if not ORIGINAL: sys.exit('set ORIGINAL_NUMBER to the number on the plate of the input 3MF (it is only used to cut its digits into a font)')
label, glyphs, gh, x0 = pf.original_glyphs(P['Plate_Text_Original'], ORIGINAL)
tb = P['Plate_Text_Original'].bounds; ybase = min(q.bounds[1] for q in label + []) if False else tb[0][1]
digits, xe = pf.number_polygon(glyphs, gh, NUMBER, x0, tb[0][1] + 0.0)
room = tb[1][0] - x0
if xe - x0 > room + 0.05:                                  # a longer number than the original: squeeze it to the same room
    k = room / (xe - x0); digits = affinity.scale(digits, k, 1.0, origin=(x0, 0))
ink = unary_union([digits] + label).buffer(0)
P['Plate_Text_Original'] = ext(ink, tb[0][2], tb[1][2])
print('digits %.2f..%.2f mm wide (room %.2f), height %.2f' % (x0, min(xe, x0 + room), room, gh))

slots = {'Base_Black': 1, 'Black_Recessed_Trim': 1, 'Plate_Border_Black': 1, 'Plate_Text_Original': 1,
         'Car_Body_Variable': 3, 'Lights_White_Raised': 2, 'VW_Logo_Raised': 2, 'Plate_Insert_White': 2}
allb = trimesh.util.concatenate(list(P.values())).bounds; c = (allb[0] + allb[1]) / 2
parts = []
for n, m in P.items():
    m = m.copy(); m.apply_translation([-c[0], -c[1], 0]); m.export(os.path.join(OUT, n + '.stl')); parts.append((n, m, slots[n]))
tpl = open(os.path.join(ROOT, 'cad', 'config', 'bambu_project_4fil_petg.config'), 'rb').read()
ps = json.loads(build_project_settings(tpl, ['#000000', '#FFFFFF', BODY_COLOUR, '#000000'], (200.0, 120, 14))); ps['detect_thin_wall'] = '1'
write_bambu_3mf(os.path.join(OUT, 'vw_id4_keychain.3mf'), parts, center=(140.0, 160.0), name='VW_ID4_keychain', project_settings=json.dumps(ps))
print('size', (allb[1] - allb[0]).round(1), 'written', os.path.join(OUT, 'vw_id4_keychain.3mf'))
