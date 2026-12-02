"""Flat 2/3-tone car-front picture  ->  keychain in the Pixely style (1 colour slab with cut-outs + separate plate insert).
  ORIGINAL_NUMBER=<number on the plate of FONT_3MF> python keychain/image_to_keychain.py PICTURE FONT_3MF [PLATE_NUMBER] [--width 90]
Picture rules: BLACK = body, WHITE inside the body = cut-out (through), GREY = recessed 1.2 mm (chrome rims), an empty white rectangle at the bottom
centre = the plate window, white outside = background.  The picture's own hanging loop, star emblem and rims are kept as drawn (nothing is moved or redrawn); the plate is the original Jordanian plate (frame, Arabic/English label, digits).
FONT_3MF = a keychain 3MF whose plate text gives the digit style (see plate_font.py).  Output: keychain/out_image/ (git-ignored)."""
import os, sys, json, argparse, numpy as np, cv2, trimesh
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union
from shapely import affinity
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); OUT = os.path.join(HERE, 'out_image'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, 'cad')); sys.path.insert(0, HERE)
from threemf import build_project_settings, write_bambu_3mf
import plate_font as pf
ap = argparse.ArgumentParser(); ap.add_argument('picture'); ap.add_argument('font3mf'); ap.add_argument('number', nargs='?', default=os.environ.get('PLATE_NUMBER', '00-00000'))
ap.add_argument('--width', type=float, default=90.0); a = ap.parse_args()
ORIGINAL = os.environ.get('ORIGINAL_NUMBER') or sys.exit('set ORIGINAL_NUMBER')
BODY_COLOUR = os.environ.get('BODY_COLOUR', '#4E6B3C')
REC = float(os.environ.get('RIM_DEPTH', '0.6'))                     # grey areas are cut this deep (mm); RIM_MODE=raise makes them stand up instead
RAISE = os.environ.get('RIM_MODE', 'recess') == 'raise'
GLUE = os.environ.get('PLATE_MODE', 'glue') == 'glue'                # glue: no plate and no window, only a shallow pocket to stick the plate in later; insert: the old drop-in insert
T, C, FL, BAR = 3.5, 0.10, 0.7, 0.35                              # thickness, clearance, flange, erosion of thin slots (bars get 0.7 mm thicker)

img = cv2.imread(a.picture, cv2.IMREAD_GRAYSCALE); H, W = img.shape; mm = a.width / W
hsv = cv2.cvtColor(cv2.imread(a.picture), cv2.COLOR_BGR2HSV).astype(int); Sx, Vx = hsv[:, :, 1], hsv[:, :, 2]
COLOUR = ((hsv[:, :, 0] >= 30) & (hsv[:, :, 0] <= 90) & (Sx > 60) & (Vx > 40)).mean() > 0.03       # a 4-colour picture: green body, grey = silver, black = black filament, white = holes
k3 = np.ones((3, 3), np.uint8)
if COLOUR:
    white = (Vx >= 215) & (Sx < 40); black = Vx < 45
    grey = cv2.morphologyEx(((Sx < 45) & (Vx >= 110) & (Vx < 205)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    gm = (hsv[:, :, 0] >= 30) & (hsv[:, :, 0] <= 90) & (Sx > 60) & (Vx > 40)
    if 'BODY_COLOUR' not in os.environ:
        r_, g_, b_ = [int(np.median(cv2.imread(a.picture)[:, :, i][gm])) for i in (2, 1, 0)]; BODY_COLOUR = '#%02X%02X%02X' % (r_, g_, b_)
else:
    white = img > 215; black = img < 80
    grey = cv2.morphologyEx(((img >= 125) & (img <= 205)).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0          # flat grey only: the 2-3 px anti-alias bands between black and white are not grey areas
# smooth the noisy edges of the grey areas (the picture has jpeg-like ripples) but leave the small star emblem as drawn
sb_ = [float(v) for v in os.environ.get('STAR_BOX', '0.44,0.10,0.56,0.38').split(',')]
zone = np.zeros_like(grey); zone[int(sb_[1] * H):int(sb_[3] * H), int(sb_[0] * W):int(sb_[2] * W)] = True
grey_s = cv2.medianBlur(grey.astype(np.uint8) * 255, 7 if COLOUR else 13) > 127          # the 4-colour picture has thin slats: a lighter smoothing
grey = np.where(zone, grey, grey_s)
ff = (white.astype(np.uint8) * 255).copy(); mask = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff, mask, (0, 0), 128)
bg = ff == 128                                                      # white connected to the corner = background
body_px = ~bg; holes_px = white & body_px
def polys(mask_px, minarea_mm2=0.5):
    cs, hier = cv2.findContours(mask_px.astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); out = []
    if hier is None: return unary_union([])
    for i, c in enumerate(cs):
        if hier[0][i][3] != -1 or len(c) < 4: continue
        outer = [(x * mm, (H - y) * mm) for x, y in c[:, 0]]; holes = []
        j = hier[0][i][2]
        while j != -1:
            if len(cs[j]) >= 4: holes.append([(x * mm, (H - y) * mm) for x, y in cs[j][:, 0]])
            j = hier[0][j][0]
        p = Polygon(outer, holes).buffer(0)
        if p.area > minarea_mm2: out.append(p)
    return unary_union(out)
sil = polys(body_px).buffer(0.05)
sil = Polygon(max((sil.geoms if hasattr(sil, 'geoms') else [sil]), key=lambda q: q.area).exterior)
hole_all = polys(holes_px, 0.3)
grey_all = polys(grey, 1.0)
sb = sil.bounds; cx = (sb[0] + sb[2]) / 2
sil2 = sil.buffer(-0.3).buffer(0.3)                                   # the picture's own loop stays exactly where it is drawn
print('picture %dx%d px -> %.1f x %.1f mm' % (W, H, sb[2] - sb[0], sb[3] - sb[1]))
# plate window: the white hole at the bottom centre with a plate-like aspect
cands = []
for q in (hole_all.geoms if hasattr(hole_all, 'geoms') else [hole_all]):
    bb = q.bounds; w_, h_ = bb[2] - bb[0], bb[3] - bb[1]
    if 3.0 < w_ / max(h_, 1e-6) < 7.0 and abs((bb[0] + bb[2]) / 2 - cx) < 0.08 * (sb[2] - sb[0]) and bb[1] < sb[1] + 0.35 * (sb[3] - sb[1]): cands.append(q)
assert cands, 'no plate-like white rectangle at the bottom centre'
pl = max(cands, key=lambda q: q.area); pb = pl.bounds
PW, PH = max(pb[2] - pb[0], 27.0), max(pb[3] - pb[1], 6.4); pcx, pcy = (pb[0] + pb[2]) / 2, (pb[1] + pb[3]) / 2
window = box(pcx - PW / 2, pcy - PH / 2, pcx + PW / 2, pcy + PH / 2).buffer(0.8, join_style=1).buffer(-0.8, join_style=1)
hl = lambda g: list(g.geoms) if hasattr(g, 'geoms') else [g]
def is_loop(q):  return q.centroid.y > sb[3] - 0.22 * (sb[3] - sb[1]) and q.area < 30 and (q.centroid.x < sb[0] + 0.25 * (sb[2] - sb[0]) or q.centroid.x > sb[2] - 0.25 * (sb[2] - sb[0]))
keep, slots = [], []
for q in hl(hole_all):
    if q is pl or q.area < 3.0: continue
    bb = q.bounds; asp = (bb[2] - bb[0]) / max(bb[3] - bb[1], 1e-6)
    (slots if (asp > 3.0 and q.area < 80) else keep).append(q)
slots = unary_union([q.buffer(-BAR, join_style=1) for q in slots]); slots = unary_union([q for q in hl(slots) if not q.is_empty and q.area > 3.0])
holes = unary_union(keep + hl(slots))
loop_h = unary_union([q for q in keep if is_loop(q)])                 # the key-ring hole goes through the black backing too; the headlight holes show the black backing
# grey areas: thin ones (the star ring, thin rims) are widened a little so they print as a visible groove
zone_poly = box(sb_[0] * W * mm, (H - sb_[3] * H) * mm, sb_[2] * W * mm, (H - sb_[1] * H) * mm)          # the star emblem area
ring_poly = unary_union([box(sb_[0] * W * mm, (H - 0.30 * H) * mm, sb_[2] * W * mm, (H - sb_[1] * H) * mm),
                          box(W * mm / 2 - 1.4, (H - 0.33 * H) * mm, W * mm / 2 + 1.4, (H - 0.28 * H) * mm)])        # ring + arms + the stem are widened; the base and its black outline are not
thin = grey_all.difference(grey_all.buffer(-0.5).buffer(0.5)).intersection(ring_poly)                    # only there the thin ring is widened
stem_box = box(W * mm / 2 - 1.4, (H - 0.33 * H) * mm, W * mm / 2 + 1.4, (H - 0.28 * H) * mm)
grey_w = unary_union([grey_all, thin.difference(stem_box).buffer(0.06), thin.intersection(stem_box).buffer(0.06)] + [q.buffer(0.3) for q in hl(grey_all) if q.buffer(-0.5).is_empty and not q.intersects(zone_poly)])
pre = grey_w.difference(unary_union([hole_all.buffer(0.05), window.buffer(1.0)]))
recess = pre.buffer(-0.1)
recess = unary_union([recess.difference(zone_poly), pre.intersection(zone_poly)])       # no shrinking in the star area
recess_raw = recess
parts_r = [q for q in hl(recess) if not q.is_empty]            # big rims/bars get a strong smoothing, but NOT in the star area: its black outline around the stem base must stay open
recess_s = unary_union([q.buffer(0.45).buffer(-0.45).buffer(-0.15).buffer(0.15) if q.area > 40 else q for q in parts_r])
recess = unary_union([recess_s.difference(zone_poly), recess_raw.intersection(zone_poly)])
# the star ring is rebuilt as a perfect circle (the picture's ring is slightly uneven)
base_poly = None
emb = [q for q in hl(recess) if q.intersects(zone_poly) and q.bounds[0] > zone_poly.bounds[0] - 5 and q.bounds[2] < zone_poly.bounds[2] + 5 and q.area < 120 and q.bounds[1] > zone_poly.bounds[1] - 6]
if emb:
    em = max(emb, key=lambda q: q.area); eb = em.bounds
    Rr = (eb[2] - eb[0]) / 2; ccx = (eb[0] + eb[2]) / 2; ccy = eb[3] - Rr; tt = 0.6
    circ = Point(ccx, ccy)
    ring_new = circ.buffer(Rr, 96).difference(circ.buffer(Rr - tt, 96))
    inner_part = em.intersection(circ.buffer(Rr - tt + 0.25, 96)); outer_part = em.difference(circ.buffer(Rr, 96))
    em_new = unary_union([ring_new, inner_part, outer_part.buffer(0.08)]).buffer(0); base_poly = outer_part
    recess = unary_union([q for q in hl(recess) if q is not em] + [em_new])
recess = unary_union([q for q in hl(recess) if not q.is_empty and q.area > 0.6])
outline = sil2
# the black bands of the bumper (between the two silver bars): printed with the BLACK filament like in the reference picture
bands = []
for q in hl(grey_all):
    bb = q.bounds
    if (bb[2] - bb[0]) > 20 and (bb[3] - bb[1]) < 5.5 and bb[3] < sb[1] + 0.3 * (sb[3] - sb[1]):             # a lower bumper bar (long, thin, near the bottom)
        reg = box(bb[0], bb[3], bb[2], bb[3] + 7.0).difference(grey_all.buffer(0.1)).difference(hole_all.buffer(0.1)).intersection(sil.buffer(-0.5))
        reg = unary_union([p for p in hl(reg) if p.area > 5 and p.bounds[1] < bb[3] + 0.6])
        bands.append(reg.buffer(-0.15).buffer(0.15))
        left_side = (bb[0] + bb[2]) / 2 < cx
        cap_box = box(sb[0], bb[1] - 0.5, bb[0] + 1.8, bb[3] + 6.5) if left_side else box(bb[2] - 1.8, bb[1] - 0.5, sb[2], bb[3] + 6.5)       # the black end cap of the bumper (reference: the bumper ends are black)
        cap = cap_box.difference(grey_all.buffer(0.1)).difference(hole_all.buffer(0.1)).intersection(sil)
        bands.append(unary_union([p for p in hl(cap) if p.area > 3]).buffer(-0.1).buffer(0.1))
bands = unary_union(bands).difference(window.buffer(1.0)) if bands else Polygon()
if COLOUR:                                                           # 4-colour picture: the black parts of the picture ARE the black filament
    bk = cv2.morphologyEx((black & body_px).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    bk = cv2.medianBlur(bk.astype(np.uint8) * 255, 7) > 127
    bands = polys(bk, 0.3).intersection(sil)
    bands = unary_union([q for q in hl(bands) if not q.is_empty and q.area > 0.3])
    if base_poly is not None and not base_poly.is_empty:                       # the groove around the stem base (inside the silver frame) is BLACK, not car colour
        bpb = base_poly.bounds; ell = base_poly.intersection(box(bpb[0], bpb[1], bpb[2], bpb[1] + 0.55 * (bpb[3] - bpb[1])))          # the oval base (without the stem)
        outl = ell.buffer(0.85).difference(base_poly).intersection(grey_all.buffer(1.0).buffer(-1.0)).intersection(box(-1e3, -1e3, 1e3, ell.centroid.y + 0.25)).difference(grey_all.buffer(0.03))
        bands = unary_union([bands, outl.buffer(-0.05).buffer(0.05)])
print('black bumper bands: %.0f mm2' % bands.area)
body2d = outline.difference(holes) if GLUE else outline.difference(holes).difference(window)
def ext(g, z0, z1):
    ms = []
    for q in (g.geoms if hasattr(g, 'geoms') else [g]):
        if q.area < 0.05: continue
        m = trimesh.creation.extrude_polygon(q.simplify(0.01), z1 - z0)
        if m.is_volume: ms.append(m)
    m = trimesh.boolean.union(ms, engine='manifold') if len(ms) > 1 else ms[0]; m.apply_translation([0, 0, z0]); return m
if GLUE:
    PD, PCK = 1.2, window.buffer(0.2, join_style=2)                    # glue mode: pocket 1.2 mm deep, 0.2 mm bigger than the plate, floor in the car colour
    black = ext(outline.difference(loop_h), 0, zs_g := 0.86)
    low = ext(body2d, 0.86, 1.5)
    mid = ext(body2d, 1.5, T - PD); mid_b = ext(body2d.difference(PCK), T - PD, T - REC); top = ext(body2d.difference(recess).difference(bands).difference(PCK), T - REC, T)
    body = trimesh.boolean.union([low, mid, mid_b, top], engine='manifold')
else:
    pocket = window.buffer(FL + C, join_style=2)
    NS = 7                                                              # the pocket for the insert's flange is a cone (narrow at the front, wide at the back): no overhang for either part
    zs = [i * 1.5 / NS for i in range(NS + 1)]
    KB = 4                                                              # the first 4 steps (0.86 mm) are the BLACK backing under the whole car: the cut-outs show black, not the table
    pk = lambda i: window.buffer(FL * (1 - (zs[i] + zs[i + 1]) / 3.0) + C, join_style=2)
    black = trimesh.boolean.union([ext(outline.difference(pk(i)).difference(loop_h), zs[i], zs[i + 1]) for i in range(KB)], engine='manifold')
    low = trimesh.boolean.union([ext(body2d.difference(pk(i)), zs[i], zs[i + 1]) for i in range(KB, NS)], engine='manifold')
    z_b = zs[KB]
    if RAISE:
        mid = ext(body2d, 1.5, T); top = ext(recess.intersection(body2d), T - 0.2, T + REC)
    else:
        mid = ext(body2d, 1.5, T - REC); top = ext(body2d.difference(recess).difference(bands), T - REC, T)
    body = trimesh.boolean.union([low, mid, top], engine='manifold')
RIM_COLOUR = os.environ.get('RIM_COLOUR', '#C0C0C0')                  # silver chrome: the grooves are filled with this filament (3 top layers only)
rim = ext(recess.intersection(body2d).difference(PCK if GLUE else window), T - REC, T) if not RAISE else None
cc = black.bounds.mean(axis=0)
for m_ in (body, black): m_.apply_translation([-cc[0], -cc[1], 0])
parts = [('backing_black', black, 1), ('body', body, 3)]
if not bands.is_empty:
    bl = ext(bands.intersection(body2d), T - REC, T); bl.apply_translation([-cc[0], -cc[1], 0]); parts.append(('black_bumper', bl, 1)); bl.export(os.path.join(OUT, 'keychain_black_bumper.stl'))       # slot order matters for the slicer: black 1, silver 2, body colour 3
if rim is not None: rim.apply_translation([-cc[0], -cc[1], 0]); parts.append(('silver_rims', rim, 2)); rim.export(os.path.join(OUT, 'keychain_rims.stl'))
tpl = open(os.path.join(ROOT, 'cad', 'config', 'bambu_project_4fil_pla.config'), 'rb').read()
ps = json.loads(build_project_settings(tpl, ['#101010', RIM_COLOUR, BODY_COLOUR, '#101010'], (200.0, 120, 14))); ps['detect_thin_wall'] = '1'
write_bambu_3mf(os.path.join(OUT, 'keychain_body.3mf'), parts, center=(140.0, 160.0), name='keychain_body', project_settings=json.dumps(ps)); body.export(os.path.join(OUT, 'keychain_body.stl')); black.export(os.path.join(OUT, 'keychain_backing.stl'))
if not GLUE:
    # plate insert
    G = dict(trimesh.load(a.font3mf).geometry.items()); TEXT = [n for n in G if n.startswith('Plate_Text')][0]
    label, glyphs, gh, x0, yb = pf.original_glyphs(G[TEXT], ORIGINAL)
    ins_w = window.buffer(-C, join_style=2)
    digits, xe = pf.number_polygon(glyphs, gh, a.number, x0, yb)
    frame_r = max((q.bounds[2] for q in label if q.bounds[2] - q.bounds[0] > 10), default=None)            # the plate's own frame: the digits must stay inside it
    if frame_r is not None and xe > frame_r - 0.9:
        digits = affinity.scale(digits, (frame_r - 0.9 - x0) / (xe - x0), 1.0, origin=(x0, 0))
    art = unary_union(label + [digits]).buffer(0)                    # frame + Arabic/English label + digits, in the original 1:1 layout
    ab = art.bounds; sc_ = min((PW - 1.6) / (ab[2] - ab[0]), (PH - 1.0) / (ab[3] - ab[1]), 1.0)
    art = affinity.scale(art, sc_, sc_, origin=((ab[0] + ab[2]) / 2, (ab[1] + ab[3]) / 2)); ab = art.bounds
    digits = affinity.translate(art, pcx - (ab[0] + ab[2]) / 2, pcy - (ab[1] + ab[3]) / 2)
    digits = digits.buffer(0.0)
    # the insert is printed FACE DOWN on the bed: the black text is the first 0.4 mm (flush, glossy, crisp like a decal), white above; the back flange is chamfered
    INK_T, TH = 0.4, T - 0.5
    art_b = digits.buffer(0.05)                                       # a little bolder, like the real plate
    cxm = (window.bounds[0] + window.bounds[2]) / 2
    ink_poly = affinity.scale(art_b, -1, 1, origin=(cxm, 0)).intersection(ins_w.buffer(-0.2))          # mirrored: it reads correctly from the bed side
    white_parts = [ext(ins_w.difference(ink_poly), 0, INK_T), ext(ins_w, INK_T, TH)]
    zs_ = [i * 1.5 / 7 for i in range(8)]
    for i in range(7): white_parts.append(ext(window.buffer(FL * (1 - (zs_[i] + zs_[i + 1]) / 3.0), join_style=2), TH - 1.5 + 0 if False else 3.0 - zs_[i + 1], 3.0 - zs_[i]))   # flange: wide at the back (top while printing), narrow at the front
    white_m = trimesh.boolean.union(white_parts, engine='manifold'); ink = ext(ink_poly, 0, INK_T); c2 = white_m.bounds.mean(axis=0)
    for m in (white_m, ink): m.apply_translation([-c2[0], -c2[1], 0])
    p2 = json.loads(build_project_settings(tpl, ['#FFFFFF', '#101010', '#101010', '#101010'], (200.0, 120, 14))); p2['detect_thin_wall'] = '1'
    write_bambu_3mf(os.path.join(OUT, 'plate_insert.3mf'), [('insert_white', white_m, 1), ('text_black', ink, 2)], center=(140.0, 160.0), name='plate_insert_face_down', project_settings=json.dumps(p2))
    white_m.export(os.path.join(OUT, 'insert_white.stl')); ink.export(os.path.join(OUT, 'insert_digits.stl'))
digits = None if GLUE else digits
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch
fig, ax = plt.subplots(figsize=(11, 5.6)); ax.set_facecolor('#222')
def draw(g, color):                                                   # polygons WITH their holes (even-odd)
    for q in hl(g):
        if q.is_empty: continue
        rings = [q.exterior] + list(q.interiors); verts = np.concatenate([np.asarray(r.coords) for r in rings]); codes = np.concatenate([[MPath.MOVETO] + [MPath.LINETO] * (len(r.coords) - 2) + [MPath.CLOSEPOLY] for r in rings])
        ax.add_patch(PathPatch(MPath(verts, codes), facecolor=color, edgecolor='none'))
draw(body2d, BODY_COLOUR); draw(recess.intersection(body2d), RIM_COLOUR); draw(bands, '#111'); draw(window, '#fff')
if digits is not None: draw(digits, '#111')
ax.autoscale_view(); ax.set_aspect('equal'); ax.axis('off'); plt.savefig(os.path.join(OUT, 'preview.png'), dpi=90, facecolor='#222')
print('body', body.extents.round(1), 'plate window %.1f x %.1f' % (PW, PH), 'holes', len(holes.geoms) if hasattr(holes, 'geoms') else 1, 'recess parts', len(recess.geoms) if hasattr(recess, 'geoms') else 1)
