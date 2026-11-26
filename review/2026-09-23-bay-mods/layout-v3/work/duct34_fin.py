"""Remove the fin the 34 mm cut left at the cut end of V3L_34mm_DUCT_HOLE (a slice of a floor boss,
0.5-1.0 mm thick). Usage: duct34_fin.py in.stl out.stl"""
import sys, numpy as np, trimesh, manifold3d as mf
m = trimesh.load(sys.argv[1])
M = mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
box = mf.Manifold.cube([24.56 - 23.3, 212.0 - 203.5, 17.07 + 10.0]).translate([23.3, 203.5, -10.0])   # above the floor top (z 17.08)
out = M; n = 0
for p in (M ^ box).decompose():
    print('piece', round(p.volume(), 2), 'mm3', np.round(p.bounding_box(), 2).tolist())
    if 0.5 < p.volume() < 20: out = out - (p + p.translate([0, 0, 0.01])); n += 1
assert n == 1, n
big = sorted((p for p in out.decompose() if p.volume() > 0.01), key=lambda p: -p.volume()); assert len(big) == 1, len(big); out = big[0]
g = out.to_mesh(); o = trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=False)
print('vol', round(M.volume(), 2), '->', round(out.volume(), 2), 'is_volume', o.is_volume, 'bbox', o.bounds.round(2).tolist())
assert o.is_volume; o.export(sys.argv[2])
