"""Widen the gap between an end wall and the two corner tines of V3L_WIRE_BOX_PORT.
Usage: wirebox_gap.py in.stl out.stl delta zfloor [x0 x1]. 2026-11-24: run twice, delta 1.0, zfloor 15.2:
solid end (default x), then the open-end stubs (x -7.1 -4.5 mirror); then wirebox_slivers.py."""
import sys, numpy as np, trimesh, manifold3d as mf
src, dst, delta = sys.argv[1], sys.argv[2], float(sys.argv[3])
m = trimesh.load(src); 
M = mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
print('status', M.status(), 'vol', round(M.volume(), 2), 'watertight', m.is_watertight)
ZF = float(sys.argv[4])           # just above the gap floor (frame: base at z-max)
# x range holding the wall but not the thick part of the corner tine: solid end 68.001..70.6 (default),
# open-end stubs -7.1..-4.5
X0, X1 = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (68.001, 70.6)
def slab(y0, y1): return mf.Manifold.cube([X1 - X0, y1 - y0, ZF + 8.0]).translate([X0, y0, -8.0])
out = M
MIRROR = len(sys.argv) > 7 and sys.argv[7] == 'mirror'   # far cut = the near cut mirrored in y (open end: the far
bb = M.bounding_box(); YM = (bb[1] + bb[4]) / 2            # stub touches its tine, so it cannot be isolated there)
for (y0, y1, sgn) in ((-90.0, -78.0, -1.0), (-128.5, -116.0, +1.0)):
    if MIRROR and sgn > 0:
        R = R.mirror([0, 1, 0]).translate([0, 2 * YM, 0]); print('  removing (mirrored)', round((M ^ R).volume(), 2), 'mm3'); out = out - R; continue
    parts = (M ^ slab(y0, y1)).decompose()
    print('  pieces', [(round(p.volume(), 1), np.round(p.bounding_box(), 2).tolist()) for p in parts])
    W = max(parts, key=lambda p: p.volume())                      # the wall piece (the tine piece is thinner)
    R = W - W.translate([0, sgn * delta, 0])                      # wall material within delta of its tine-side face
    R = R + R.translate([-0.01, 0, 0])                            # reach the wall's inner face at x 68.0
    print('  removing', round(R.volume(), 2), 'mm3', np.round(R.bounding_box(), 2).tolist())
    out = out - R
big = [p for p in out.decompose() if p.volume() > 0.01]; assert len(big) == 1; out = big[0]   # drop zero-volume slivers
g = out.to_mesh(); o = trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=False)
print('out status', out.status(), 'vol', round(out.volume(), 2), 'is_volume', o.is_volume, 'bodies', len(out.decompose()), 'bbox', o.bounds.round(2).tolist())
print('bodies', [(round(p.volume(),3), np.round(p.bounding_box(),2).tolist()) for p in out.decompose()])
assert o.is_volume
o.export(dst)
