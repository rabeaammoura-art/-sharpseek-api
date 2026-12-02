"""Remove the thin silver/white fringe lines the owner circled (hood top + corners, beside the lamps, beside the grille,
above the bumper). Opens SI/WH only inside those boxes; real thick parts stay.   usage: python clean_edges.py IN.npy OUT.png"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
cls = np.load(sys.argv[1]); H, W = cls.shape
yy, xx = np.mgrid[0:H, 0:W]; BG, GR, SI, WH, BK = range(5)
def B(x0, x1, y0, y1): return (xx >= x0) & (xx <= x1) & (yy >= y0) & (yy <= y1)
zones = (B(0, W, 120, 262) | B(320, 380, 270, 445) | B(432, 505, 305, 490) | B(1135, 1200, 345, 455)
         | B(195, 530, 462, 510) | B(860, 1180, 462, 510))
r = 4; yk, xk = np.ogrid[-r:r+1, -r:r+1]; disk = xk**2 + yk**2 <= r*r
for c in (SI, WH):
    m = cls == c
    keep = ndi.binary_opening(m, structure=disk)
    drop = m & ~keep & zones
    for _ in range(3):                       # reassign dropped pixels to the surrounding colour (green mostly)
        ring = ndi.binary_dilation(drop, iterations=1) & ~drop
        nb = cls.copy(); nb[drop] = 9
        vals = np.zeros((10, H, W))
        for k in (BG, GR, SI, WH, BK):
            if k != c: vals[k] = ndi.uniform_filter((nb == k).astype(float), 5)
        new = vals.argmax(0)
        cls[drop] = np.where(vals.max(0)[drop] > 0, new[drop], GR)
        drop = np.zeros_like(drop)
        break
bz = (B(195, 530, 462, 512) | B(860, 1180, 462, 512)) & (cls == WH)   # white highlight specks on the silver bumper
cls[bz] = SI
np.save(sys.argv[2].replace(".png", ".npy"), cls)
pal = np.array([[255,255,255],[107,138,78],[185,188,192],[242,242,242],[21,21,21]], np.uint8)
Image.fromarray(pal[cls]).save(sys.argv[2])
