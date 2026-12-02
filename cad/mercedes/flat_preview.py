"""Flat 2D preview of the Mercedes-front keychain (picture px coords, clean parametric shapes).
usage: python flat_preview.py REF_IMAGE OUT_PNG"""
import sys, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Circle, Rectangle
from PIL import Image
ref, out = sys.argv[1], sys.argv[2]
GREEN, SILVER, WHITE, BLACK = "#6b8a4e", "#b9bcc0", "#f2f2f2", "#151515"
W, H = 1376, 768
def rbox(ax, x0, y0, x1, y1, r, fc, z, ec="none"):
    ax.add_patch(FancyBboxPatch((x0+r, y0+r), x1-x0-2*r, y1-y0-2*r, boxstyle=f"round,pad={r}", fc=fc, ec=ec, zorder=z))
def draw(ax):
    # body: hood + sides + curved lower valance
    half = [(693-468, 330), (693-453, 215), (693-393, 160), (693-323, 148)]
    half += [(693-468, 470), (693-420, 560), (693-330, 610), (693-200, 624), (693, 626)]
    half = [(693-468, 330), (693-453, 215), (693-393, 160), (693-323, 148), (693, 148)]
    lower = [(693-472, 470), (693-440, 555), (693-380, 600), (693-250, 622), (693, 626)]
    left = half[:-1] + [(693, 148)]
    pts = [(693-468,330),(693-453,215),(693-393,160),(693-323,148)] + [(693+323,148),(693+393,160),(693+453,215),(693+468,330),(693+472,470)] \
          + [(2*693-x, y) for (x, y) in lower[1:]] + lower[1:][::-1][1:] + [(693-472, 470)][::1]
    pts = [(693-468,330),(693-453,215),(693-393,160),(693-323,148),(693+323,148),(693+393,160),(693+453,215),(693+468,330),(693+472,470)]
    pts += [(2*693-x, y) for (x, y) in lower[1:]][::1]
    pts += lower[1:][::-1][1:]
    pts += [(693-472, 470)]
    ax.add_patch(Polygon(pts, closed=True, fc=GREEN, ec="none", zorder=1))
    # hood crease lines
    for sx in (1, -1):
        cx = 693
        ax.plot([cx+sx*325, cx+sx*340], [160, 310], color="#4f6a39", lw=2, zorder=2)
    # bumper
    rbox(ax, 195, 460, 1190, 548, 28, SILVER, 3)
    rbox(ax, 195, 505, 525, 540, 12, BLACK, 4); rbox(ax, 865, 505, 1190, 540, 12, BLACK, 4)
    # number plate
    rbox(ax, 535, 510, 852, 583, 6, WHITE, 5, "#444")
    ax.text(724, 548, "10-38709", fontsize=26, fontweight="bold", color=BLACK, ha="center", va="center", zorder=6, family="DejaVu Sans")
    ax.text(568, 556, "JORDAN", fontsize=5, color=BLACK, ha="center", zorder=6)
    ax.text(570, 531, "الأردن", fontsize=7, color=BLACK, ha="center", zorder=6)
    # grille
    rbox(ax, 470, 262, 915, 492, 22, SILVER, 3)
    rbox(ax, 487, 303, 899, 480, 6, BLACK, 4)
    ys = np.linspace(312, 474, 13)
    for x0, x1 in ((487, 688), (698, 899)):
        for y in ys: ax.add_patch(Rectangle((x0, y), x1-x0, 7, fc=SILVER, ec="none", zorder=5))
    ax.add_patch(Rectangle((688, 295), 10, 190, fc=SILVER, zorder=5))
    ax.add_patch(Circle((690, 292), 14, fc="none", ec="#777", lw=1.5, zorder=5))
    # headlamps
    for x0, x1 in ((215, 343), (1045, 1168)):
        rbox(ax, x0, 268, x1, 472, 30, SILVER, 3)
        rbox(ax, x0+8, 277, x1-8, 462, 24, WHITE, 4)
        cx = (x0+x1)/2
        ax.add_patch(Circle((cx, 357), 53, fc="#dedede", ec="#aaa", lw=1, zorder=5))
    # key ring loop (black, left side)
    ax.add_patch(Circle((182, 383), 40, fc="none", ec=BLACK, lw=16, zorder=0))
fig = plt.figure(figsize=(13.76, 7.68), dpi=100)
for k, ov in enumerate((False, True)):
    pass
for name, alpha in (("flat", 0), ("overlay", 1)):
    fig = plt.figure(figsize=(13.76, 7.68), dpi=100); ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")
    if alpha: ax.imshow(Image.open(ref), extent=(0, W, H, 0), zorder=-2)
    draw(ax)
    if alpha:
        for a in ax.patches: a.set_alpha(0.5)
    fig.savefig(out.replace(".png", f"_{name}.png")); plt.close(fig)
