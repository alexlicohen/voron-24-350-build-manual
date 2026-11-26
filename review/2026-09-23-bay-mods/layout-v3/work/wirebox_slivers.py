"""Remove the two tine slivers the 18 mm port cut (remix_v3.py step 4) left beside the port of
V3L_WIRE_BOX_PORT. Run after wirebox_gap.py. Usage: wirebox_slivers.py in.stl out.stl"""
import sys, numpy as np, trimesh, manifold3d as mf
src, dst = sys.argv[1], sys.argv[2]
m = trimesh.load(src)
M = mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
# the port's own y/z extent (y -83..-75, z -7.5..14.5), widened in x to take in both neighbours' edges
E = 0.01   # stay off the port's own cut faces (coplanar faces give zero-volume films)
slab = mf.Manifold.cube([40.0 - 14.0, 8.0, 22.0 - E]).translate([14.0, -83.0 + E, -7.5])
out = M; n = 0
for p in (M ^ slab).decompose():
    b = p.bounding_box()
    if p.volume() > 1.0 and (15.0 < b[0] < 17.0 or 36.0 < b[3] < 38.1):   # a tine remnant beside the port
        print('sliver', round(p.volume(), 2), 'mm3', np.round(b, 2).tolist()); out = out - (p + p.translate([0, -E, 0]) + p.translate([0, 0, E])); n += 1
    else:
        print('kept  ', round(p.volume(), 2), 'mm3', np.round(b, 2).tolist())
assert n == 2, n
big = sorted((p for p in out.decompose() if p.volume() > 0.01), key=lambda p: -p.volume())
for p in big[1:]: print('detached', round(p.volume(), 3), 'mm3', np.round(p.bounding_box(), 2).tolist())
out = big[0]
g = out.to_mesh(); o = trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=False)
print('vol', round(M.volume(), 2), '->', round(out.volume(), 2), 'is_volume', o.is_volume, 'bbox', o.bounds.round(2).tolist())
assert o.is_volume
o.export(dst)
