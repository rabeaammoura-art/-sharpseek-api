"""Shaded relief render of the layered keychain (height map from the colour layers, same heights as build3d.py).
usage: python render_relief.py LAYERS.npy OUT.png"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
cls = np.load(sys.argv[1]); H, W = cls.shape
f = H/768.0
yy, xx = np.mgrid[0:H, 0:W]; yy = yy/f; xx = xx/f; BG, GR, SI, WH, BK = range(5)
sc = 60/995.0/f
z = np.zeros((H, W)); z[cls != BG] = 3.0
z[cls == GR] = 3.6; z[cls == SI] = 4.4; z[cls == WH] = 4.6
grille = (xx > 470) & (xx < 915) & (yy > 262) & (yy < 492); plate = (xx > 535) & (xx < 852) & (yy > 510) & (yy < 583)
bk = cls == BK
z[bk] = 4.0; z[bk & grille] = 3.4; z[bk & plate] = 4.6; z[bk & (yy < 345) & ~grille] = 3.2; z[bk & (yy > 600)] = 3.2
zs = ndi.gaussian_filter(z, 0.8*f)
gy, gx = np.gradient(zs, sc); light = np.array([-0.5, -0.6, 0.62])
n = np.dstack([-gx, gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
sh = np.clip(n @ light, 0, 1); sh = 0.45 + 0.75*sh
pal = np.array([[255,255,255],[107,138,78],[185,188,192],[242,242,242],[40,40,40]], float)
img = np.clip(pal[cls]*sh[..., None], 0, 255).astype(np.uint8); img[cls == BG] = 255
Image.fromarray(img).crop(tuple(int(v*f) for v in (100, 120, 1220, 650))).resize((1680, 795), Image.LANCZOS).save(sys.argv[2])
