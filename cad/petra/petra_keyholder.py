"""Petra Treasury key holder made from a THIRD-PARTY standing model (the owner has the designer's OK).

The model itself is NOT in git: pass its 3MF/STL path. This script only adds my own work:
  * scales the model (X, Z to WIDTH; depth Y squeezed by Y_SCALE so it hangs close to the wall),
  * cuts the back flat and fills every hidden void behind what is seen from the front (a relief),
    so it prints FACE UP (back on the bed) with no supports (the original needs tree supports upright),
  * a base band under it with a raised rail, 5 printed hooks (lip with a 45 deg back, no supports)
    and 2 keyhole slots in the back (on the bed side) for wall screws.
Output STL is in print orientation (back on the bed, top of the wall piece toward +Y).
Usage: python petra_keyholder.py model.3mf out_dir [--width 200] [--y-scale 2] [--band 38]
"""
import argparse, math
from pathlib import Path
import numpy as np
import trimesh
import manifold3d as mf
from shapely.geometry import Polygon, box, Point
from shapely.ops import unary_union

Y_CUT_ORIG = 82.0      # back cut plane in the original model's Y (deepest point seen from the front is ~81.2)


def to_mf(m):
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))


def to_tm(M):
    g = M.to_mesh()
    return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=True)


def extrude_yz(profile_yz, x0, x1):
    """polygon in the (y, z) plane extruded along X from x0 to x1."""
    m = trimesh.creation.extrude_polygon(Polygon(profile_yz).buffer(0).simplify(0.02), x1 - x0)
    m.merge_vertices()
    m.apply_transform(np.array([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]]))
    if m.volume < 0:
        m.invert()
    return m


def extrude_xz(poly_xz, y0, y1):
    """polygon in the (x, z) plane extruded along Y from y0 to y1 (y1 > y0)."""
    m = trimesh.creation.extrude_polygon(poly_xz.buffer(0).simplify(0.02), y1 - y0)
    m.merge_vertices()
    m.apply_transform(np.array([[1, 0, 0, 0], [0, 0, 1, y0], [0, 1, 0, 0], [0, 0, 0, 1.0]]))
    if m.volume < 0:
        m.invert()
    return m


def slot(cx, z0, z1, w):
    r = w / 2
    return unary_union([Point(cx, z0).buffer(r, 48), box(cx - r, z0, cx + r, z1), Point(cx, z1).buffer(r, 48)])


def sweep_back(m):
    """Fill everything behind the front-visible surface down to the back plane y = 0 (relief, no undercuts)."""
    V, F = m.vertices, m.faces
    n = m.face_normals
    hulls = [to_mf(m)]
    for f in np.nonzero(n[:, 1] < -1e-4)[0]:
        tri = V[F[f]]
        if m.area_faces[f] * -n[f, 1] < 1e-5:
            continue
        back = tri.copy(); back[:, 1] = 0.0
        hulls.append(mf.Manifold.hull_points(np.vstack([tri, back]).astype(np.float32)))
    return mf.Manifold.batch_boolean(hulls, mf.OpType.Add)


def build(model_path, width=200.0, y_scale=2.0, band_h=38.0, band_d=20.0, n_hooks=5):
    m = trimesh.load(model_path, force="mesh")
    m.merge_vertices()
    (x0, y0, z0), (x1, y1, z1) = m.bounds
    s = width / (x1 - x0)
    S = np.diag([s, y_scale, s, 1.0])
    S[0, 3] = -(x0 + x1) / 2 * s
    S[1, 3] = -Y_CUT_ORIG * y_scale            # back plane at y = 0, front toward -y
    S[2, 3] = -z0 * s + band_h - 0.3            # model sinks 0.3 into the band
    m.apply_transform(S)
    cutter = mf.Manifold.cube([2 * width, 200.0, 400.0]).translate([-width, -200.0, -50.0])
    cut = to_tm(to_mf(m) ^ cutter)
    body = sweep_back(cut)

    half = width / 2
    # --- base band (relief only band_d deep), rounded front corners, flat back
    fp = box(-half, -band_d, half, 0).buffer(-6, join_style=1).buffer(6, join_style=1).union(box(-half, -3, half, 0))
    band = trimesh.creation.extrude_polygon(fp, band_h)
    parts = [body, to_mf(band)]
    # --- rail: raised bar, chamfered edges
    zr = band_h / 2 + 1.0
    rh, rp = 11.0, 3.0
    yf = -band_d
    rail = extrude_yz([(yf + 1, zr - rh), (yf - rp + 1, zr - rh), (yf - rp, zr - rh + 1), (yf - rp, zr + rh - 1),
                       (yf - rp + 1, zr + rh), (yf + 1, zr + rh)], -half + 12, half - 12)
    parts.append(to_mf(rail))
    for cx in (-half + 19, half - 19):                       # rivets at the rail ends
        d = trimesh.creation.icosphere(subdivisions=3, radius=3.2)
        d.apply_scale([1, 0.55, 1]); d.apply_translation([cx, yf - rp, zr])
        parts.append(to_mf(d))
    # --- hooks: u = forward from the band face, z up the wall. Peg + lip whose back is a 45 deg ramp (face-up printable)
    L, peg_h, lip_h, lip_top = 17.0, 8.0, 5.5, 3.0
    zt = zr - 1.0                                             # peg top = where the key ring sits
    u2 = L - lip_top; u1 = u2 - lip_h
    prof_u = [(-1.0, zt - peg_h), (L, zt - peg_h), (L, zt + lip_h), (u2, zt + lip_h), (u1, zt), (-1.0, zt)]
    xs = np.linspace(-half + 36, half - 36, n_hooks)
    for cx in xs:
        h = extrude_yz([(yf - u, z) for u, z in prof_u], cx - 5.0, cx + 5.0)
        parts.append(to_mf(h))
    solid = mf.Manifold.batch_boolean(parts, mf.OpType.Add)
    # --- keyhole slots in the back of the band (screw head up to 9 mm, shank 4 mm): entrance, slot going up
    kz0, kz1 = 12.0, 24.0
    for cx in (-60.0, 60.0):
        head = to_mf(extrude_xz(slot(cx, kz0, kz1, 9.6), -7.5, 0.5))
        lips = to_mf(extrude_xz(box(cx - 9, kz0 - 8, cx + 9, kz1 + 8).difference(slot(cx, kz0, kz0, 9.6)).difference(slot(cx, kz0, kz1, 4.6)), -3.5, 0.0))
        solid = (solid - head) + lips
    for _ in range(3):              # two solids touching only along an edge -> fuse with a 0.5 mm cube (invisible)
        t = to_tm(solid)
        u, cnt = np.unique(t.edges_sorted, axis=0, return_counts=True)
        bad = u[cnt != 2]
        if not len(bad):
            break
        for e in bad:
            c = t.vertices[e].mean(0)
            solid = solid + mf.Manifold.cube([0.5, 0.5, 0.5], center=True).translate(c.tolist())
    solid = solid.trim_by_plane([0.0, -1.0, 0.0], 0.0)      # keep y <= 0: nothing may stick out of the flat back
    out = to_tm(solid)
    keep = [b for b in out.split(only_watertight=False) if len(b.faces) > 12 and abs(b.volume) > 1.0]   # drop zero-volume slivers
    out = trimesh.util.concatenate(keep)
    out.merge_vertices()
    # wall frame -> print frame: back (y = 0) on the bed, front up, top of the piece toward +Y
    R = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1.0]])
    out.apply_transform(R)
    out.apply_translation(-np.array([0, out.bounds[0][1], out.bounds[0][2]]))
    return out, dict(scale=round(s, 4), y_scale=y_scale, hooks_x=[round(float(x), 1) for x in xs])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model"); ap.add_argument("out")
    ap.add_argument("--width", type=float, default=200.0)
    ap.add_argument("--y-scale", type=float, default=2.0)
    ap.add_argument("--band", type=float, default=38.0)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    solid, info = build(a.model, a.width, a.y_scale, a.band)
    solid.export(out / "petra_keyholder.stl")
    print("size mm (print: x, y up the wall, z height)", np.round(solid.extents, 1), "watertight", solid.is_watertight,
          "bodies", len(solid.split(only_watertight=False)), "volume cm3", round(solid.volume / 1000, 1), "faces", len(solid.faces))
    print(info)


if __name__ == "__main__":
    main()
