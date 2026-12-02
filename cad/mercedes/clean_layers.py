"""Clean + isolate the traced colour layers (v2): symmetric grille, snapped headlamps/plate/bumper, specks removed,
dark outline around each element.   usage: python clean_layers.py SEG.npy OUT_PNG"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
cls = np.load(sys.argv[1]); H, W = cls.shape; orig = cls.copy()
yy, xx = np.mgrid[0:H, 0:W]
BG, GR, SI, WH, BK = range(5)
# body bottom: no silver/black below the plate level, detached shadow -> bg
low = yy > 600
cls[low & (cls == BK)] = GR
cls[low & (cls == SI)] = BG
cls[low & (cls == WH)] = BG
# median clean
cls = ndi.median_filter(cls, size=5)
def rrect(x0, y0, x1, y1, r):
    cx = np.clip(xx, x0+r, x1-r); cy = np.clip(yy, y0+r, y1-r)
    return (xx-cx)**2 + (yy-cy)**2 <= r*r
# grille: mirror left half onto right (x centre 693)
gm = rrect(470, 262, 915, 492, 22)
left = cls[:, :693][:, ::-1]
mir = cls.copy(); mir[:, 693:693+left.shape[1]] = left[:, :W-693]
cls[gm] = mir[gm]
# grille frame cleanup: outer 17px = silver, centre bar silver
inner = rrect(487, 303, 899, 480, 6)
frame = gm & ~inner
cls[frame] = SI
cls[gm & (abs(xx-693) < 5)] = SI
cls[inner & (cls == GR)] = BK
# headlamps: bezel silver, lens white, lens circle ring silver
for x0, x1 in ((215, 343), (1045, 1168)):
    o = rrect(x0, 268, x1, 472, 30); i = rrect(x0+9, 277, x1-9, 463, 24)
    cls[o] = SI; cls[i] = WH
    cx = (x0+x1)/2
    d = np.hypot(xx-cx, yy-357)
    cls[(d > 51) & (d < 55) & i] = SI
# bumper: silver band, black strips
cls[rrect(195, 462, 1190, 548, 28) & (cls != WH) | rrect(195, 462, 1190, 548, 28) & (cls == GR)] = SI
cls[rrect(205, 507, 525, 538, 12)] = BK; cls[rrect(865, 507, 1180, 538, 12)] = BK
# plate (keep traced digits, snap background white)
pm = rrect(535, 510, 852, 583, 6)
cls[pm] = np.where(orig[pm] == BK, BK, WH)
cls[(yy > 520) & (yy < 575) & (xx > 540) & (xx < 604) & pm] = WH  # remove tiny Arabic/JORDAN text
# ring (left): clean black annulus
d = np.hypot(xx-183, yy-382)
cls[(xx < 232) & (d <= 44) & (d >= 19)] = BK
cls[(xx < 215) & (d < 19)] = BG
# isolation: 7px black outline around grille, lamps, plate
for m in (gm, rrect(215, 268, 343, 472, 30), rrect(1045, 268, 1168, 472, 30), pm):
    ring = ndi.binary_dilation(m, iterations=7) & ~m & (cls != BG)
    cls[ring & (cls == GR)] = BK
# remove small specks again
for c in range(1, 5):
    lab, n = ndi.label(cls == c)
    for i, s in enumerate(ndi.sum(cls == c, lab, range(1, n+1)), 1):
        if s < 120: cls[lab == i] = GR if c != GR else cls[lab == i]
np.save(sys.argv[2].replace(".png", ".npy"), cls)
pal = np.array([[255,255,255],[107,138,78],[185,188,192],[242,242,242],[21,21,21]], np.uint8)
Image.fromarray(pal[cls]).save(sys.argv[2])
