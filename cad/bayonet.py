"""Parametric bayonet (twist-lock) generator + automatic fit check, for round parts printed on the H2D.

Frame: the lock axis is z. Male part = ring with N lugs (on the base). Female part = sleeve with N L-grooves (on the ball/lid).
z is measured from the sleeve rim (z=0 = where the sleeve rests on the base plate).

Usage (python):
    from bayonet import Spec, lugs, groove_cutters, report, verify
    s = Spec(r_ring=31.1, r_sleeve=31.3, lug_r=32.7, groove_r=33.2)
    base = union(base_without_lugs, *lugs(s)) ; sleeve = difference(sleeve_blank, *groove_cutters(s))
    print(report(s)); print(verify(base_mesh, sleeve_mesh, s))

Everything is computed from numbers: clearances, entry window, travel, ramp preload. Change a number, rerun, read the report.
"""
from dataclasses import dataclass
import numpy as np, trimesh
from trimesh.creation import extrude_polygon
import shapely.geometry as g

E = 'manifold'


@dataclass
class Spec:
    n: int = 2                  # number of lugs (spread evenly)
    r_ring: float = 31.1        # male ring outer radius
    r_sleeve: float = 31.3      # female sleeve inner radius
    lug_r: float = 32.7         # lug outer radius
    groove_r: float = 33.2      # groove outer radius (female)
    lug_w: float = 27.0         # lug width, degrees
    lug_z0: float = 2.3         # lug bottom, above sleeve rim
    lug_h: float = 4.0          # lug height
    groove_z0: float = 2.0      # circumferential groove bottom
    groove_h: float = 5.2       # groove height
    entry0: float = 26.5        # groove start angle (deg), female frame
    entry_w: float = 37.0       # entry slot width (deg)
    groove_len: float = 82.0    # circumferential groove length (deg)
    ramp: float = 0.0           # lug bottom drops by this many mm along the twist (0 = flat). Must be < lug_z0 - groove_z0, else it jams.
    detent: float = 0.0         # small bump (mm radial) at the end of the twist that gives a click

    # derived
    def radial_gap(self): return self.r_sleeve - self.r_ring
    def lug_radial_gap(self): return self.groove_r - self.lug_r
    def axial_play(self): return self.lug_z0 - self.groove_z0 - self.ramp   # ball lifts until the lip under the groove hits the lug bottom (end of twist: minus ramp)
    def entry_window(self): return self.entry_w - self.lug_w
    def travel(self): return self.groove_len - self.lug_w


def report(s: Spec) -> str:
    wob = np.degrees(np.arctan2(2 * s.radial_gap(), 7.0))
    return (f"radial gap ring/sleeve {s.radial_gap():.2f} mm (tilt about +-{wob/2:.1f} deg over a 7 mm spigot)\n"
            f"lug/groove radial gap {s.lug_radial_gap():.2f} mm | lug height {s.lug_h} in groove {s.groove_h} -> axial play (ball lift before the lip hits the lug) {s.axial_play():.2f} mm"
            f" (ramp {s.ramp} mm)\n"
            f"entry window {s.entry_window():.1f} deg | twist travel {s.travel():.1f} deg"
            + ("" if s.entry_window() >= 8 else "  <-- entry window under 8 deg: hard to align by hand"))


def _sector(r0, r1, a0, a1, z0, h, steps=None):
    steps = steps or max(4, int(abs(a1 - a0) / 2))
    t = np.radians(np.linspace(a0, a1, steps + 1))
    pts = [(r1 * np.cos(x), r1 * np.sin(x)) for x in t] + [(r0 * np.cos(x), r0 * np.sin(x)) for x in t[::-1]]
    m = extrude_polygon(g.Polygon(pts), h)
    m.apply_translation([0, 0, z0])
    return m


def lugs(s: Spec, lug_a0_deg=None):
    """Lug solids. Lug centre angles are spread evenly; first lug sits in the entry slot (angle entry0 + (entry_w-lug_w)/2)."""
    out = []
    a_first = s.entry0 + (s.entry_w - s.lug_w) / 2 if lug_a0_deg is None else lug_a0_deg
    for k in range(s.n):
        a0 = a_first + k * 360 / s.n
        if s.ramp <= 0:
            out.append(_sector(s.r_ring - 0.3, s.lug_r, a0, a0 + s.lug_w, s.lug_z0, s.lug_h))
        else:       # ramp: stack of slices whose top climbs along the twist direction
            st = 8      # ramp on the lug BOTTOM: it lowers along the twist, so the lip under the groove is caught with ~0 play
            for i in range(st):
                aa = a0 + i * s.lug_w / st
                drop = s.ramp * (st - i) / st      # largest drop at the LOW-angle end = where the lug ends up when locked
                out.append(_sector(s.r_ring - 0.3, s.lug_r, aa, aa + s.lug_w / st + 0.01, s.lug_z0 - drop, s.lug_h + drop))
        if s.detent > 0:
            out.append(_sector(s.lug_r - 0.1, s.lug_r + s.detent, a0 + s.lug_w - 3, a0 + s.lug_w, s.lug_z0, s.lug_h))
    return out


def groove_cutters(s: Spec):
    out = []
    for k in range(s.n):
        off = k * 360 / s.n
        out.append(_sector(s.r_sleeve - 0.5, s.groove_r, s.entry0 + off, s.entry0 + s.groove_len + off, s.groove_z0, s.groove_h))
        out.append(_sector(s.r_sleeve - 0.5, s.groove_r, s.entry0 + off, s.entry0 + s.entry_w + off, -0.1, s.groove_z0 + s.groove_h + 0.1))
    return out


def verify(base: trimesh.Trimesh, sleeve: trimesh.Trimesh, base_z_of_rim: float, step=4, lo=0, hi=360, tol=1.0):
    """Boolean scan: rotate the female part over the male part and measure interference volume (mm3).
    Returns the free twist window, the vertical-entry window and whether lifting at the end of the twist is blocked."""
    from trimesh.transformations import rotation_matrix as RM
    s0 = sleeve.copy(); s0.apply_translation([0, 0, base_z_of_rim])

    def iv(a, lift=0):
        m = s0.copy(); m.apply_translation([0, 0, lift]); m.apply_transform(RM(np.radians(a), [0, 0, 1]))
        return trimesh.boolean.intersection([base, m], engine=E).volume

    free = [a for a in range(lo, hi, step) if iv(a) < tol]
    ent = [a for a in free if all(iv(a, l) < tol for l in (1, 3, 6))]
    res = {'free_twist_deg': (min(free), max(free)) if free else None,
           'entry_deg': (min(ent), max(ent)) if ent else None}
    if free:
        res['lift_blocked_at_end'] = iv(max(free) - step, 5) > tol
    return res


if __name__ == '__main__':
    s = Spec()
    print(report(s))
