"""Segment the reference photo of the green Mercedes front into 4 colour layers (green/silver/white/black).
usage: python trace_mercedes.py REF_IMAGE OUT_PNG   (traces stay local, not committed)"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
import colorsys
im = Image.open(sys.argv[1]).convert("RGB"); a = np.array(im).astype(float)/255
mx = a.max(2); mn = a.min(2); sat = (mx-mn)/(mx+1e-6)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
green = (g > b+0.02) & (g >= r-0.01) & (sat > 0.07) & (mx > 0.12)
H, W = mx.shape
# object mask: not near-white background
bgmask = (mx > 0.93) & (sat < 0.08)
obj = ndi.binary_opening(~bgmask, iterations=2)
lab, n = ndi.label(obj); sizes = ndi.sum(obj, lab, range(1, n+1))
obj = lab == (1+np.argmax(sizes)); yy = np.arange(mx.shape[0])[:, None]
obj &= ~((yy > 598) & (sat < 0.09) & (mx > 0.70))
obj = ndi.binary_fill_holes(obj)
black = (mx < 0.22) & ~green
white = (mx > 0.80) & (sat < 0.12)
silver = ~green & ~black & ~white
cls = np.zeros((H, W), int)  # 0 bg,1 green,2 silver,3 white,4 black
cls[obj & silver] = 2; cls[obj & white] = 3; cls[obj & black] = 4; cls[obj & green] = 1
# smooth labels (mode filter via gaussian argmax)
stack = np.stack([ndi.gaussian_filter((cls == i).astype(float), 1.6) for i in range(5)])
cls = stack.argmax(0)
np.save(sys.argv[2].replace(".png", ".npy"), cls)
pal = np.array([[255,255,255],[107,138,78],[185,188,192],[242,242,242],[21,21,21]], np.uint8)
Image.fromarray(pal[cls]).save(sys.argv[2])
