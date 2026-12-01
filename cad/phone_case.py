#!/usr/bin/env python3
"""Plain TPU phone case from measurements (no trial print needed: generous cutouts, printable without supports).

    python cad/phone_case.py cad/phones/honor_x6b.json [out_dir]

Outputs <out_dir>/<stem>.3mf (one TPU part, back face on the bed), .stl and _back.png (flat view from outside).

Coordinates while building = "outside view": looking at the BACK of the phone, x to the right, y down from the top end.
The mesh is NOT mirrored: printer frame = outside-view frame. Back-down on the bed, Bambu Studio's bottom view (key 2) shows the back like the phone (top up, camera top-left). NEVER mirror in x alone: that makes a mirror-image case.

Design rules (all printable without supports):
- back plate 1.6 mm, wall 1.6 mm, pocket = phone + 0.2 mm each side
- 45 degree staircase lip (0.2 mm steps) that overlaps the front by 1.2 mm and stands 0.6 mm above the glass
- camera = one big through cutout in the back plate (margin around the island)
- buttons / bottom = notches open to the top (a long closed slot would be a 45 mm TPU bridge and sag)
- outer back edge chamfered 0.6 mm in 3 steps (no elephant foot, each layer grows outward)
"""
import json, sys, zipfile
from pathlib import Path
import numpy as np
import manifold3d as mf
import trimesh
from shapely.geometry import box, Polygon
from shapely import set_precision

TB = 1.6        # back plate
WALL = 1.6
CLR = 0.2       # clearance per side
LIP = 1.2       # overlap over the front
STEP = 0.2
LOGO_T = 0.61    # logo layer thickness = pocket depth (3 layers of 0.2; 0.61 keeps the top face off the 0.6 plane)
EPS = 0.01       # keep step faces off the exact 0.2 mm planes (slicers cut at mid-layer; avoids coincident-plane artefacts)


def rrect(x0, y0, x1, y1, r):
    r = max(min(r, (x1 - x0) / 2 - 1e-3, (y1 - y0) / 2 - 1e-3), 0)
    return box(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r, resolution=24) if r > 0 else box(x0, y0, x1, y1)


def cs(poly):
    rings = []
    geoms = list(poly.geoms) if hasattr(poly, "geoms") else [poly]
    for g in geoms:
        if g.geom_type != "Polygon" or g.area < 1e-4:
            continue
        g = set_precision(g.simplify(0.003), 0.001)
        rings.append(np.array(g.exterior.coords[:-1], float))
        for r in g.interiors:
            rings.append(np.array(r.coords[:-1], float))
    return mf.CrossSection(rings, mf.FillRule.EvenOdd)


def prism(poly, z0, z1):
    m = mf.Manifold.extrude(cs(poly), z1 - z0)
    return m.translate((0, 0, z0))


def cam_shape(cam, extra=0.0):
    """Camera cutout as a shapely polygon in phone coordinates (outside view). Either a list of points ("polygon", taken from a
    measured case) or a rounded rectangle E/F/G/H; "margin" grows it; extra grows it again (pink sheet clearance)."""
    from shapely.geometry import Polygon as _P
    M = cam.get("margin", 0.0) + extra
    if cam.get("polygon"):
        return _P(cam["polygon"]).buffer(M, join_style=1, resolution=16)
    E, F, G, H = cam["E"], cam["F"], cam["G"], cam["H"]
    return rrect(E - M, F - M, E + G + M, F + H + M, cam.get("radius", 8.0) + extra)


def cam_center(cam):
    from shapely.geometry import Polygon as _P
    if cam.get("polygon"):
        c = _P(cam["polygon"]).centroid
        return c.x, c.y
    return cam["E"] + cam["G"] / 2, cam["F"] + cam["H"] / 2


def build(cfg):
    global CLR, LIP, WALL
    WALL = cfg.get("wall", 1.6)           # side wall thickness (a thicker wall allows rounder outer corners at the same minimum corner wall)
    CLR = cfg.get("clearance", 0.2)        # pocket clearance per side (first real print, 2026-11-25: 0.2 was a touch loose -> 0.1)
    lc = cfg.get("lip", {})
    LIP = lc.get("inset", 1.2)             # how far the front lip overlaps the screen (the owner's proven iPhone case: 2.37 mm)
    lip_above = lc.get("above", 0.6)       # how far it stands above the glass (proven case: 1.1 mm)
    A, B, C, R = cfg["A"], cfg["B"], cfg["C"], cfg["R"]
    cam = cfg["camera"]
    ox0, oy0, ox1, oy1 = -CLR - WALL, -CLR - WALL, B + CLR + WALL, A + CLR + WALL
    corner_extra = cfg.get("corner_extra", 0.0)   # outer corner radius beyond the concentric one: rounder look, corner wall gets thinner by 0.414 x extra
    R_out = R + CLR + WALL + corner_extra
    outer = rrect(ox0, oy0, ox1, oy1, R_out)
    pocket = rrect(-CLR, -CLR, B + CLR, A + CLR, R + CLR)
    min_wall = outer.exterior.distance(pocket.exterior)
    print(f"  corner radius outer {R_out:.1f} mm (pocket {R + CLR:.1f}); thinnest wall (at the corners) {min_wall:.2f} mm")
    if min_wall < 0.9:
        raise SystemExit(f"corner_extra {corner_extra} leaves a corner wall of only {min_wall:.2f} mm (min 0.9)")
    # z levels (multiples of 0.2 where it matters)
    z_c0 = round((TB + C - LIP - 0.2) / STEP) * STEP + EPS   # lip chamfer starts (45 deg staircase, ends 0.2 below the glass plane)
    z_c1 = z_c0 + LIP                                  # chamfer ends (inset = LIP)
    z_top = round((TB + C + lip_above) / STEP) * STEP

    # outer body. "round": rounded back edge (stair-stepped, grows outward <= ~0.23 mm per 0.2 mm layer) and rounded front rim edge
    # (steps inward only, so always supported). Without "round" the old 0.6 mm chamfer + square rim.
    rd = cfg.get("round") or {}
    parts = []
    bar = cfg.get("barrel")
    if bar:
        # "barrel": outer wall profile measured on the owner's downloaded case for this phone: [[z from the back, half width of the
        # outside at that height], ...]. One prism per 0.2 mm layer; the outside grows <= ~0.13 mm per layer on the way up (no supports).
        bz, bh = [q[0] for q in bar], [q[1] for q in bar]
        half0 = (ox1 - ox0) / 2
        nz = int(round(z_top / STEP))
        for k in range(nz):
            delta = float(np.interp((k + 0.5) * STEP, bz, bh)) - half0
            top_k = z_top if k == nz - 1 else (k + 1) * STEP + EPS
            parts.append(prism(outer.buffer(delta, join_style=1, resolution=24), 0 if k == 0 else k * STEP + EPS, top_k))
    elif rd:
        th = rd.get("top", 0.0)                     # A: outer top corner radius
        nt = int(round(th / STEP))
        if rd.get("back"):
            bh = rd["back"]; nb = int(round(bh / STEP))
            for k in range(nb):
                inset = 0.69 * bh * (1 - (k + 0.5) / nb) ** 2
                parts.append(prism(outer.buffer(-inset), 0 if k == 0 else k * STEP + EPS, (k + 1) * STEP + EPS))
        else:                                       # back edge as in v7: 0.6 mm chamfer in 3 steps
            nb = 3
            for i, inset in enumerate((0.6, 0.4, 0.2)):
                parts.append(prism(outer.buffer(-inset), 0 if i == 0 else i * STEP + EPS, (i + 1) * STEP + EPS))
        z_mid = z_top - nt * STEP + EPS
        parts.append(prism(outer, (nb * STEP + EPS) if rd.get("back") else 0.6 + EPS, z_mid))
        for j in range(nt):
            h = th - (j + 0.5) * STEP                         # depth below the top at the layer centre
            inset = th - (th ** 2 - (th - h) ** 2) ** 0.5     # quarter-circle fillet of radius th
            parts.append(prism(outer.buffer(-inset), z_mid + j * STEP, z_mid + (j + 1) * STEP - (EPS if j == nt - 1 else 0)))
    else:
        for i, inset in enumerate((0.6, 0.4, 0.2)):
            parts.append(prism(outer.buffer(-inset), 0 if i == 0 else i * STEP + EPS, (i + 1) * STEP + EPS))
        parts.append(prism(outer, 0.6 + EPS, z_top))
    body = parts[0]
    for p_ in parts[1:]:
        body = body + p_

    # cavity: straight part, staircase chamfer, lip throat
    cav = [prism(pocket, TB, z_c0)]
    n = int(round(LIP / STEP))
    for i in range(1, n + 1):
        cav.append(prism(pocket.buffer(-STEP * i), z_c0 + STEP * (i - 1), z_c0 + STEP * i))
    rb = rd.get("inner_top", 0.0)                  # B: inner top corner of the lip
    nbi = int(round(rb / STEP))
    if nbi:
        cav.append(prism(pocket.buffer(-LIP), z_c1, z_top - nbi * STEP + EPS))
        for j in range(nbi):
            h = rb - (j + 0.5) * STEP                  # depth below the top at the layer centre
            off = rb - (rb ** 2 - (rb - h) ** 2) ** 0.5     # the inner face curves outward by this much
            top_z = z_top - nbi * STEP + (j + 1) * STEP + (EPS if j < nbi - 1 else 1.0)
            cav.append(prism(pocket.buffer(-(LIP - off)), z_top - nbi * STEP + j * STEP + EPS, top_z))
    else:
        cav.append(prism(pocket.buffer(-LIP), z_c1, z_top + 1.0))
    # camera through-hole in the back plate
    camhole = prism(cam_shape(cam), -1.0, TB + 0.01)
    cut = cav[0]
    for c in cav[1:]:
        cut = cut + c
    cut = cut + camhole

    # notches open to the top: rounded rectangle in the side plane, extruded through the wall + lip
    nz0 = TB + 1.5
    L = WALL + CLR + LIP + 2.0
    for nt in cfg.get("notches", []):
        if nt["side"] == "left":
            sec = rrect(nt["from_top"], nz0, nt["to_top"], z_top + 3.0, 1.2)       # (y, z) plane
            m = mf.Manifold.extrude(cs(sec), L)
            M3 = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)       # x = h, y = p, z = q
            cut = cut + m.transform(M3).translate((-CLR - WALL - 1.0, 0, 0))
        elif nt["side"] == "right":                                                # right edge seen from the back
            sec = rrect(nt["from_top"], nz0, nt["to_top"], z_top + 3.0, 1.2)       # (y, z) plane
            m = mf.Manifold.extrude(cs(sec), L)
            M3 = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]], float)
            cut = cut + m.transform(M3).translate((B + CLR + WALL + 1.0 - L, 0, 0))
        elif nt["side"] == "bottom":
            sec = rrect(nt["x0"], nz0, nt["x1"], z_top + 3.0, 1.2)                 # (x, z) plane
            m = mf.Manifold.extrude(cs(sec), L)
            M3 = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], float)       # x = p, y = h, z = q
            cut = cut + m.transform(M3).translate((0, A + CLR - LIP - 1.0, 0))
        elif nt["side"] == "top":
            sec = rrect(nt["x0"], nz0, nt["x1"], z_top + 3.0, 1.2)                 # (x, z) plane
            m = mf.Manifold.extrude(cs(sec), L)
            M3 = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0]], float)
            cut = cut + m.transform(M3).translate((0, -CLR - WALL - 1.0, 0))
    # optional flush logo on the back: pocket in the plate + two colour parts (navy, orange) of the same shape
    logo = {}
    lg = cfg.get("logo")
    if lg:
        import pickle
        import shapely
        from shapely import wkb
        from shapely.affinity import affine_transform
        navy, orange, foot, uc, vc = [wkb.loads(x) if isinstance(x, bytes) else x for x in pickle.load(open(lg["polys"], "rb"))]
        sc = lg.get("scale", 0.85)
        T = [sc, 0, 0, -sc, lg["cx"] - sc * uc, lg["cy"] + sc * vc]      # reading view (v up) -> outside view (y down)

        def lp(g):
            g = affine_transform(g, T).buffer(-0.02, join_style=2).buffer(0.02, join_style=2).simplify(0.004)
            return shapely.set_precision(g, 0.001)
        navy_p, orange_p, foot_p = lp(navy), lp(orange), lp(foot)
        # "cover": clear TPU laid over the logo (first layer(s) from the bed). 0 = logo flush with the outside face.
        cover = lg.get("cover", 0.0)
        thick = lg.get("thickness", 0.6)
        z0 = cover + EPS if cover else 0.0
        z1 = z0 + (thick if cover else LOGO_T)
        cut = cut + prism(foot_p, z0 if cover else -1.0, z1)       # sealed: an enclosed pocket, filled exactly by the colour parts
        logo = {"Logo_navy": (prism(navy_p, z0, z1), 2), "Logo_orange": (prism(orange_p, z0, z1), 3)}
        logo_polys = (navy_p, orange_p)
    else:
        logo_polys = None

    # optional colour sheet sealed inside the back plate, behind the logo (clear TPU outside 0.6 | colour 0.4 | clear TPU inside):
    # inset from the phone outline and away from the camera cutout so a stiff PETG sheet never reaches the bending edges
    pk = cfg.get("pink")
    pink_poly = None
    if pk:
        import shapely
        cm = pk.get("cam_margin", 3.0)
        cam_box = cam_shape(cam, cm)
        pink_poly = shapely.set_precision(rrect(0, 0, B, A, R).buffer(-pk.get("inset", 5.0)).difference(cam_box).simplify(0.003), 0.001)
        if lg and lg.get("cover"):
            pz0, pz1 = z0, z1          # same band as the logo; the logo footprint stays free of pink (the logo sits IN the pink)
            pink_poly = shapely.set_precision(pink_poly.difference(foot_p).simplify(0.003), 0.001)
        else:
            pz0, pz1 = LOGO_T, LOGO_T + pk.get("thickness", 0.4)
        cut = cut + prism(pink_poly, pz0, pz1)                   # pocket = exactly the part volume
        logo["Pink_PETG"] = (prism(pink_poly, pz0, pz1), 4)

    # optional cross-stitch (tatreez) on the back. Every stitch = two crossing strokes with round ends; red = slot 2, green = slot 3.
    #  - flush (default): colour inlay in the first 0.61 mm of the back, same idea as the logo (case printed back-down).
    #  - "print": "face_up": case printed back-UP (open end on the bed): the stitches are RAISED 0.6 mm (three layers, each a bit
    #    narrower = rounded thread) and also sunk 0.4 mm into the plate so the TPU holds them; "mandrel" = a light printed core
    #    (thin skin + ribs) inside the cavity that carries the back plate while it prints (slot 4, pulled out afterwards).
    face_up = cfg.get("print") == "face_up"
    tat = cfg.get("tatreez")
    tat_polys = None
    if tat:
        import shapely
        from shapely.geometry import LineString
        from shapely.ops import unary_union
        data = json.loads((Path(__file__).parent / tat).read_text())
        per = {}
        for g in data["groups"]:
            pp, aa = g["pitch"], g["inset"] * g["pitch"]
            segs = []
            for c, r in g["cells"]:
                x, y = g["x0"] + c * pp, g["y0"] + r * pp
                segs.append(LineString([(x + aa, y + aa), (x + pp - aa, y + pp - aa)]))
                segs.append(LineString([(x + pp - aa, y + aa), (x + aa, y + pp - aa)]))
            per.setdefault(g["colour"], []).append(unary_union(segs).buffer(g["stroke"] / 2, cap_style=1, resolution=8))
        red_p = unary_union(per["red"])
        green_p = unary_union(per["green"]).difference(red_p)
        red_p, green_p = [shapely.set_precision(q.simplify(0.004), 0.001) for q in (red_p, green_p)]
        foot_t = shapely.set_precision(unary_union([red_p, green_p]), 0.001)
        if cfg.get("tatreez_style") == "sunken":
            # SUNKEN (coaster method, case printed back-down): the stitch is a groove straight through the first TPU face layers
            # (recess of "groove" mm open to the outside), the colour starts above it and is WIDER than the groove ("wider" mm per
            # side) so it rests on TPU and only bridges the narrow groove. The widened colour band hides under the TPU face.
            gv, wd, bt = cfg.get("groove", 0.4), cfg.get("wider", 0.45), cfg.get("band", 0.6)
            red_b = red_p.buffer(wd, join_style=1, resolution=8).difference(green_p.buffer(0.05))
            green_b = green_p.buffer(wd, join_style=1, resolution=8).difference(red_p.buffer(0.05)).difference(red_b)
            # TPU islands: small face-layer TPU pieces completely enclosed by stitch grooves (the diamonds of a dense lattice) would be
            # loose dots on the plate (first print: some fell off). Keep the colour band off them so they continue up as TPU into the body.
            from shapely.geometry import Polygon as _Pg
            isl = [_Pg(r) for q in getattr(foot_t, "geoms", [foot_t]) if q.geom_type == "Polygon" for r in q.interiors]
            isl = [h for h in isl if h.area < cfg.get("island_area", 12.0)]
            if isl:
                islands = unary_union(isl)
                isl_g = islands.buffer(0.03, join_style=2)
                red_b, green_b = red_b.difference(isl_g), green_b.difference(isl_g)
            red_b = shapely.set_precision(red_b.simplify(0.004), 0.001); green_b = shapely.set_precision(green_b.simplify(0.004), 0.001)
            cut = cut + prism(foot_t, -1.0, gv + 0.005)                          # open groove through the face layers
            band_all = shapely.set_precision(unary_union([red_b, green_b]), 0.001)
            cut = cut + prism(band_all, gv, gv + bt)                             # pocket for the two colour bands
            logo["Tat_red"] = (prism(red_b, gv + 0.005, gv + bt), 2)
            logo["Tat_green"] = (prism(green_b, gv + 0.005, gv + bt), 3)
            tat_polys = (red_p, green_p)
        elif not face_up:
            cut = cut + prism(foot_t, -1.0, LOGO_T)                    # pocket = exactly the volume of the two colour parts
            logo["Tat_red"] = (prism(red_p, 0.0, LOGO_T), 2)
            logo["Tat_green"] = (prism(green_p, 0.0, LOGO_T), 3)
        else:
            rl = cfg.get("relief", {})
            emb, hgt = rl.get("embed", 0.4), rl.get("height", 0.6)
            cut = cut + prism(foot_t, -1.0, emb)                       # sunk part: pocket open to the outer face
            nl = int(round(hgt / STEP))
            for nm, poly, sl in (("Tat_red", red_p, 2), ("Tat_green", green_p, 3)):
                parts_t = [prism(poly, -STEP + 0.0, emb)]                # embedded part + first raised layer (full width)
                for k in range(1, nl):                                   # each further layer 0.05 mm narrower per side
                    q = poly.buffer(-0.05 * k, join_style=1)
                    if not q.is_empty:
                        parts_t.append(prism(q, -STEP * (k + 1) + 0.003, -STEP * k + 0.005))
                m = parts_t[0]
                for p_ in parts_t[1:]:
                    m = m + p_
                logo[nm] = (m, sl)
        tat_polys = (red_p, green_p)

    if face_up and cfg.get("mandrel") is not None:
        import shapely
        from shapely.geometry import LineString
        from shapely.ops import unary_union
        mc = cfg["mandrel"]
        gap, sg = mc.get("gap", 0.2), mc.get("side_gap", 0.25)
        rib, rw, wl, sk = mc.get("rib", 12.0), mc.get("rib_w", 0.8), mc.get("wall", 1.2), mc.get("skin", 0.6)
        bx0, by0, bx1, by1 = pocket.bounds
        lines = [LineString([(x, by0 - 1), (x, by1 + 1)]) for x in np.arange(bx0 + rib / 2, bx1, rib)] + \
                [LineString([(bx0 - 1, y), (bx1 + 1, y)]) for y in np.arange(by0 + rib / 2, by1, rib)]
        grid = unary_union(lines).buffer(rw / 2, cap_style=2)
        zones = [(TB + gap, z_c0, pocket.buffer(-sg))]
        for i in range(1, n + 1):                                          # follows the 45 degree lip staircase of the cavity
            zones.append((z_c0 + STEP * (i - 1) - (0.0 if i > 1 else 0.0), z_c0 + STEP * i, pocket.buffer(-(STEP * i + sg))))
        zones.append((z_c1, z_top, pocket.buffer(-(LIP + sg))))
        mand = prism(zones[0][2], TB + gap, TB + gap + sk)                   # top skin under the back plate (0.2 mm gap)
        for z0_, z1_, pg in zones:
            solid = pg.difference(pg.buffer(-wl)).union(pg.intersection(grid))
            if not solid.is_empty:
                mand = mand + prism(solid, z0_ - (0.005 if z0_ > TB + gap else 0.0), z1_ + (0.005 if z1_ < z_top else 0.0))
        logo["Mandrel"] = (mand, mc.get("slot", 4))

    def to_tm(m):
        mesh = m.to_mesh()   # printer frame = outside-view frame (x right, y down, z into the phone): Bambu Studio 'bottom view' (key 2) shows the back exactly like the phone
        return trimesh.Trimesh(np.array(mesh.vert_properties)[:, :3].astype(float), np.array(mesh.tri_verts), process=False)
    tm = to_tm(body - cut)
    extras = [(name, to_tm(m), ext) for name, (m, ext) in logo.items()]
    return tm, dict(z_top=z_top, z_c0=z_c0, z_c1=z_c1, outer=(ox1 - ox0, oy1 - oy0), logo_polys=logo_polys, pink_poly=pink_poly, tat_polys=tat_polys), extras


def write_3mf(tm, out, name, extras=(), body_colour=None, logo_colours=None):
    """Bambu-native 3MF (same writer as the coasters): case = filament slot 1 (clear TPU, right nozzle), extras = [(name, mesh, slot)].
    All parts share one shift so the colour parts sit exactly in the pocket."""
    sys.path.insert(0, str(Path(__file__).parent))
    from threemf import write_bambu_3mf
    b = tm.bounds
    shift = [-(b[0][0] + b[1][0]) / 2, -(b[0][1] + b[1][1]) / 2, -b[0][2]]
    parts = []
    for pn, m, ex in [(name + "_case_TPU", tm, 1)] + list(extras):
        m = m.copy(); m.apply_translation(shift); parts.append((pn, m, ex))
    cfg = json.loads((Path(__file__).parent / "config" / "bambu_project_4fil_petg.config").read_text())
    lc = logo_colours or ["#1E34A0", "#FF6E14"]
    cfg["filament_colour"] = [body_colour or "#E8F1F5", lc[0], lc[1], "#F4A6C6" if any(e == 4 for _, _, e in extras) else "#FFFFFF"]
    cfg["filament_map_mode"], cfg["filament_map"] = "Manual", ["2", "1", "1", "1"]
    write_bambu_3mf(Path(out), parts, (175.0, 160.0), name, json.dumps(cfg, indent=4))


def preview(cfg, out, info=None):
    """Flat view of the BACK from outside with all cutouts (to scale)."""
    from PIL import Image, ImageDraw
    A, B, R, cam = cfg["A"], cfg["B"], cfg["R"], cfg["camera"]
    S = 6.0; pad = 40
    W, H = int((B + 2 * (CLR + WALL)) * S) + 2 * pad, int((A + 2 * (CLR + WALL)) * S) + 2 * pad
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    off = CLR + WALL
    P = lambda x, y: (pad + (x + off) * S, pad + (y + off) * S)
    def rr(x0, y0, x1, y1, r, **k): d.rounded_rectangle((*P(x0, y0), *P(x1, y1)), radius=r * S, **k)
    rr(-off, -off, B + off, A + off, R + off + cfg.get("corner_extra", 0.0), fill=(205, 232, 238), outline=(28, 52, 160), width=3)
    rr(-CLR, -CLR, B + CLR, A + CLR, R + CLR, fill=(255, 255, 255), outline=(150, 150, 150), width=2)
    cs_ = cam_shape(cam)
    d.polygon([P(x, y) for x, y in cs_.exterior.coords], fill=(0, 0, 0))
    for nt in cfg.get("notches", []):
        if nt["side"] == "left":
            d.rectangle((*P(-off - 0.5, nt["from_top"]), *P(LIP, nt["to_top"])), fill=(255, 110, 20))
        elif nt["side"] == "right":
            d.rectangle((*P(B + CLR - LIP, nt["from_top"]), *P(B + off + 0.5, nt["to_top"])), fill=(255, 110, 20))
        elif nt["side"] == "bottom":
            d.rectangle((*P(nt["x0"], A + CLR - LIP), *P(nt["x1"], A + off + 0.5)), fill=(255, 110, 20))
        elif nt["side"] == "top":
            d.rectangle((*P(nt["x0"], -off - 0.5), *P(nt["x1"], LIP)), fill=(255, 110, 20))
    pp = (info or {}).get("pink_poly")
    if pp is not None:
        for q in (pp.geoms if hasattr(pp, "geoms") else [pp]):
            d.polygon([P(x, y) for x, y in q.exterior.coords], fill=(250, 214, 228))
            for r in q.interiors:
                d.polygon([P(x, y) for x, y in r.coords], fill=(255, 255, 255))
    lp = (info or {}).get("logo_polys")
    if lp:
        for g, col in zip(lp, ((28, 52, 160), (255, 110, 20))):
            for q in (g.geoms if hasattr(g, "geoms") else [g]):
                if q.geom_type != "Polygon":
                    continue
                d.polygon([P(x, y) for x, y in q.exterior.coords], fill=col)
                for r in q.interiors:
                    d.polygon([P(x, y) for x, y in r.coords], fill=(250, 214, 228) if pp is not None else (255, 255, 255))
    tp = (info or {}).get("tat_polys")
    if tp:
        for g, col in zip(tp, ((196, 32, 47), (88, 160, 62))):
            for q in (g.geoms if hasattr(g, "geoms") else [g]):
                if q.geom_type == "Polygon":
                    d.polygon([P(x, y) for x, y in q.exterior.coords], fill=col)
                    for h in q.interiors:
                        d.polygon([P(x, y) for x, y in h.coords], fill=(255, 255, 255))
    im.save(out)


def load_cfg(path):
    cfg = json.loads(Path(path).read_text())
    if "extends" in cfg:
        base = load_cfg(Path(path).parent / cfg["extends"])
        base.update({k: v for k, v in cfg.items() if k != "extends"})
        cfg = base
    return cfg


def check_orientation(tm, cfg):
    """Fail loudly if the case is a mirror image: the camera cutout must be a hole where the config puts it (x small = left seen
    from the back) and solid at the mirrored spot. Printer frame = outside-view frame, so this is a plain coordinate test."""
    cam = cfg["camera"]
    b = tm.bounds
    cx, cy = (b[0][0] + b[1][0]) / 2, (b[0][1] + b[1][1]) / 2
    ccx, ccy = cam_center(cam)
    dx, dy = ccx - cfg["B"] / 2, ccy - cfg["A"] / 2
    z = 1.2 if cfg.get("tatreez_style") == "sunken" else 0.7 if cfg.get("tatreez") and cfg.get("print") != "face_up" else (0.5 if cfg.get("print") == "face_up" else 0.1)     # (tatreez pockets are flush, 0-0.61: test above them)  below the colour sheet and the logo pockets (first layer), so the plate is solid except at the camera cutout
    from shapely.geometry import Polygon, Point
    sec = tm.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    region = None
    for loop in sec.discrete:                       # even-odd fill of the section: robust, unlike ray tests on a 600k-face mesh
        pg = Polygon(loop[:, :2]).buffer(0)
        region = pg if region is None else region.symmetric_difference(pg)
    inside = [region.contains(Point(cx + dx, cy + dy)), region.contains(Point(cx - dx, cy + dy)), region.contains(Point(cx + dx, cy - dy))]
    if inside[0] or not inside[1] or not inside[2]:
        raise SystemExit(f"ORIENTATION CHECK FAILED (mirror image?): camera spot solid={inside[0]}, mirrored spots solid={inside[1:]}")


def main():
    cfg_path = Path(sys.argv[1]); out_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("cad/out/phones")
    out_dir.mkdir(parents=True, exist_ok=True)
    cfg = load_cfg(cfg_path)
    tm, info, extras = build(cfg)
    check_orientation(tm, cfg)
    if cfg.get("print") == "face_up":          # turn the whole job over: 180 degrees about x (a rotation, NOT a mirror): back up, open end on the bed
        def flip(m):
            m = m.copy(); m.vertices = m.vertices * np.array([1.0, -1.0, -1.0]); return m
        tm = flip(tm); extras = [(n_, flip(m_), e_) for n_, m_, e_ in extras]
        dz = -tm.bounds[0][2]
        tm.apply_translation((0, 0, dz))
        for _, m_, _ in extras:
            m_.apply_translation((0, 0, dz))
    stem = cfg_path.stem
    tm.export(out_dir / f"{stem}.stl")
    for n, m, e in extras:
        m.export(out_dir / f"{stem}_{n}.stl")          # same coordinates as the case STL (for print_test)
    write_3mf(tm, out_dir / f"{stem}.3mf", stem, extras, cfg.get("body_colour"), cfg.get("logo_colours"))
    preview(cfg, out_dir / f"{stem}_back.png", info)
    t2 = trimesh.Trimesh(tm.vertices, tm.faces, process=True)
    print(f"{stem}: watertight={t2.is_watertight} volume={t2.volume:.0f} mm3 (TPU ~{t2.volume * 1.21 / 1000:.1f} g solid)")
    for n, m, e in extras:
        t3 = trimesh.Trimesh(m.vertices, m.faces, process=True)
        print(f"  {n}: slot {e} watertight={t3.is_watertight} volume={t3.volume:.0f} mm3")
    print("bounds", (t2.bounds[1] - t2.bounds[0]).round(2).tolist(), {k: v for k, v in info.items() if k not in ("logo_polys", "pink_poly", "tat_polys")})


if __name__ == "__main__":
    main()
