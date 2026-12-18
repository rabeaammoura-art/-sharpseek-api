"""Phone stand - Claude's answer to cad/ai_test/prompt.md (same prompt as the other models).

Built as a 2D side profile (depth y, height z) extruded 80 mm across the width (x), printed standing
upright on its base: every face is vertical, horizontal on top, or leans at most ~42 deg.
"""
import math
import numpy as np
import trimesh
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

W = 80.0          # width (x)
D = 80.0          # base depth (y)
T = 4.0           # wall thickness
LEAN = math.radians(25)   # back rest: 25 deg from vertical = 65 deg from desk
FLOOR = 28.0      # phone floor height (room for the charger plug under it)
LIP = 10.0        # lip above the floor
REST_TOP = 100.0  # top of the back rest
SLOT = 17.0       # floor length between lip and rest (12 mm phone + case, leaning)
CABLE_W = 14.0    # cable hole width

t = math.tan(LEAN)
c, s = math.cos(LEAN), math.sin(LEAN)

# inner face of the back rest goes through (T + SLOT, FLOOR)
y_in = T + SLOT


def rest_inner_y(z):
    return y_in + (z - FLOOR) * t


# back rest plate (from the base up to REST_TOP), thickness T normal to its face
a = (rest_inner_y(T), T)
b = (rest_inner_y(REST_TOP), REST_TOP)
n = (T * c, -T * s)                     # normal towards the back
rest = Polygon([a, b, (b[0] + n[0], b[1] + n[1]), (a[0] + n[0], a[1] + n[1])])
rest = rest.intersection(box(-1, T - 0.01, D + 1, REST_TOP))   # flat bottom on the base, flat top
rest = unary_union([rest, box(rest_inner_y(T), 0, rest_inner_y(T) + T / c + 2, T)])

base = box(0, 0, D, T)
front = box(0, 0, T, FLOOR + LIP)
# phone floor block: underside is ONE 42 deg slope that grows out of the back rest face
# (a V underside would start its tip in mid-air = floating island)
k = math.tan(math.radians(42))          # y change per mm of height
zf = (T + k * (FLOOR - 6) - (y_in - FLOOR * t)) / (t + k)   # where the slope meets the rest face
floor = Polygon([(T, FLOOR), (y_in + 1, FLOOR), (rest_inner_y(zf) + 1, zf),
                 (rest_inner_y(zf), zf), (T, FLOOR - 6)])

# rear brace: from the back of the base up to the back of the rest at z = 65
zb = 65.0
yb = rest_inner_y(zb) + T / c
brace_line = np.array([[D - T / 2, T / 2], [yb, zb]])
d = brace_line[1] - brace_line[0]
d /= np.linalg.norm(d)
nb = np.array([-d[1], d[0]]) * T / 2
brace = Polygon([brace_line[0] + nb, brace_line[1] + nb, brace_line[1] - nb, brace_line[0] - nb])
brace = unary_union([brace, box(D - T, 0, D, T + 2)]).intersection(box(0, 0, D, REST_TOP))

profile = unary_union([base, front, floor, rest, brace])
r = 0.0                                   # no rounding: it left near-flat underside bits (print test)
profile = profile.buffer(0).simplify(0.01)
profile = profile.intersection(box(0, 0, D, REST_TOP + 1))   # keep the bottom flat on the bed

# extrude the profile across the width, then map (y, z, x) -> (x, y, z)
m = trimesh.creation.extrude_polygon(profile, W)
P = np.array([[0, 0, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float)
m.apply_transform(P)

# cable path in the middle: open the phone floor downwards, then out backwards under the rest
x0, x1 = W / 2 - CABLE_W / 2, W / 2 + CABLE_W / 2
drop = trimesh.creation.box(extents=[CABLE_W, y_in - T, FLOOR + 1])
drop.apply_translation([W / 2, (T + y_in) / 2, T + (FLOOR + 1) / 2])
# tunnel through the bottom of the rest, pointed roof (~42 deg) so no bridge
roof_rise = CABLE_W / 2 * 1.1
tunnel2d = Polygon([(x0, T), (x1, T), (x1, FLOOR - 2), (W / 2, FLOOR - 2 + roof_rise), (x0, FLOOR - 2)])
tunnel = trimesh.creation.extrude_polygon(tunnel2d, 40)            # (x, z) profile, along y
tunnel.apply_transform(np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float))
if tunnel.volume < 0:
    tunnel.invert()          # the y/z swap mirrors the mesh
tunnel.apply_translation([0, y_in - 5, 0])

m = m.difference(drop, engine="manifold").difference(tunnel, engine="manifold")   # one at a time: overlapping cutters cancel
m.apply_translation([0, 0, -m.bounds[0][2]])
assert m.is_watertight
m.export("phone_stand.stl")
ext = m.bounds[1] - m.bounds[0]
print("bounding box: %.1f x %.1f x %.1f mm" % tuple(ext))
print("volume: %.1f cm^3" % (m.volume / 1000))
print("Prints standing on its base (as used). The width is a straight extrusion, so all side walls are vertical;")
print("the rest leans 25 deg, the brace ~30 deg, the floor underside and the cable tunnel roof are 42 deg V shapes.")
print("No face overhangs more than 45 deg and there is no bridge, so it needs no supports.")
