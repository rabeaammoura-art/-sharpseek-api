"""Front depth map of a dense triangle mesh (millions of faces) with a vectorised z-buffer (numpy only).

depth_map(tri, x0, z_top, res, W, H) -> 2D array of the front-most y (front = -y) per pixel, NaN where nothing is hit.
tri: (F, 3, 3) triangles in the wall frame (x right, y into the wall, z up).
"""
import numpy as np


def _raster(px, pz, py, K, W, H):
    """triangles whose bbox fits in K x K pixels: every candidate pixel centre at once."""
    x0 = np.floor(px.min(1)).astype(np.int64)
    z0 = np.floor(pz.min(1)).astype(np.int64)
    off = np.arange(K)
    cx = (x0[:, None] + off[None, :]).astype(float) + 0.5            # (F, K)
    cz = (z0[:, None] + off[None, :]).astype(float) + 0.5
    gx = np.broadcast_to(cx[:, None, :], (len(px), K, K))            # (F, Kz, Kx)
    gz = np.broadcast_to(cz[:, :, None], (len(px), K, K))
    ax, ay, bx, by, qx, qy = px[:, 0, None, None], pz[:, 0, None, None], px[:, 1, None, None], pz[:, 1, None, None], px[:, 2, None, None], pz[:, 2, None, None]
    den = (by - qy) * (ax - qx) + (qx - bx) * (ay - qy)
    ok = np.abs(den) > 1e-12
    den = np.where(ok, den, 1.0)
    w0 = ((by - qy) * (gx - qx) + (qx - bx) * (gz - qy)) / den
    w1 = ((qy - ay) * (gx - qx) + (ax - qx) * (gz - qy)) / den
    w2 = 1.0 - w0 - w1
    inside = (w0 >= -1e-9) & (w1 >= -1e-9) & (w2 >= -1e-9) & ok
    y = w0 * py[:, 0, None, None] + w1 * py[:, 1, None, None] + w2 * py[:, 2, None, None]
    ix = np.broadcast_to((x0[:, None] + off[None, :])[:, None, :], inside.shape)
    iz = np.broadcast_to((z0[:, None] + off[None, :])[:, :, None], inside.shape)
    sel = inside & (ix >= 0) & (ix < W) & (iz >= 0) & (iz < H)
    return (iz[sel] * W + ix[sel]), y[sel]


def depth_map(tri, x0, z_top, res, W, H, chunk=200000):
    px = (tri[:, :, 0] - x0) / res
    pz = (z_top - tri[:, :, 2]) / res
    py = tri[:, :, 1]
    span = np.maximum(px.max(1) - np.floor(px.min(1)), pz.max(1) - np.floor(pz.min(1)))
    D = np.full(W * H, np.inf)
    done = np.zeros(len(tri), bool)
    for K in (2, 4, 8, 16, 32, 64):
        idx = np.nonzero(~done & (span < K))[0]
        for s in range(0, len(idx), max(chunk // (K * K // 4 + 1), 1000)):
            i = idx[s:s + max(chunk // (K * K // 4 + 1), 1000)]
            k, y = _raster(px[i], pz[i], py[i], K, W, H)
            np.minimum.at(D, k, y)
        done[idx] = True
    rest = np.nonzero(~done)[0]
    for i in rest:                                                    # very large triangles (rare): one by one
        K = int(span[i]) + 2
        k, y = _raster(px[i:i + 1], pz[i:i + 1], py[i:i + 1], K, W, H)
        np.minimum.at(D, k, y)
    D[np.isinf(D)] = np.nan
    return D.reshape(H, W)
