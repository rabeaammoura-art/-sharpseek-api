"""Light cleanup of the traced layers: ONLY remove the ground shadow, the ring blob and tiny specks. Shapes stay as traced.
usage: python clean_light.py SEG.npy OUT_PNG"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
cls = np.load(sys.argv[1]); H, W = cls.shape
yy, xx = np.mgrid[0:H, 0:W]
BG, GR, SI, WH, BK = range(5)
cls[(yy >= 612) & (cls == SI)] = BG                      # ground shadow strip
cls[(np.hypot(xx-193, yy-380) < 22) & (xx < 214) & (cls != BK)] = BG   # blob inside the key ring
for c in (GR, SI, WH, BK):                               # tiny specks -> surrounding colour
    lab, n = ndi.label(cls == c)
    areas = ndi.sum(cls == c, lab, range(1, n+1))
    for i, a in enumerate(areas, 1):
        if a < 20:
            m = lab == i
            ring = ndi.binary_dilation(m, iterations=2) & ~m
            v = cls[ring]; v = v[v != c]
            if len(v): cls[m] = np.bincount(v).argmax()
np.save(sys.argv[2].replace(".png", ".npy"), cls)
pal = np.array([[255,255,255],[107,138,78],[185,188,192],[242,242,242],[21,21,21]], np.uint8)
Image.fromarray(pal[cls]).save(sys.argv[2])
