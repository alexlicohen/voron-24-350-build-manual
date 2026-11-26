"""Replace one object's mesh inside a PrusaSlicer project 3MF, keeping its placement.
swap_mesh.py project.3mf object_name_substring old.stl new.stl  (old.stl = the model the project holds now)"""
import sys, re, zipfile, itertools, numpy as np, shutil, os
proj, key, old_p, new_p = sys.argv[1:5]
def load(p):
    d = open(p, 'rb').read(); n = int.from_bytes(d[80:84], 'little')
    return np.frombuffer(d, dtype=np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]), count=n, offset=84)['v'].astype(np.float64)
z = zipfile.ZipFile(proj); files = {n: z.read(n) for n in z.namelist()}; infos = {i.filename: i for i in z.infolist()}; z.close()
cfg = files['Metadata/Slic3r_PE_model.config'].decode(); model = files['3D/3dmodel.model'].decode()
objs = re.findall(r'<object id="(\d+)" instances_count="\d+">\s*<metadata type="object" key="name" value="([^"]*)"/>', cfg)
hits = [(i, n) for i, n in objs if key in n]; assert len(hits) == 1, hits
oid = hits[0][0]; print('object', hits[0])
m = re.search(r'(<object id="%s"[^>]*>\s*<mesh>\s*<vertices>)(.*?)(</vertices>\s*<triangles>)(.*?)(</triangles>)' % oid, model, re.S); assert m
V = np.array([[float(a) for a in t] for t in re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', m.group(2))])
ntri_old = len(re.findall(r'<triangle ', m.group(4)))
A = load(old_p); assert len(A) == ntri_old, (len(A), ntri_old)
P = A.reshape(-1, 3); best = None
for flip in (np.diag([1, 1, 1.0]), np.diag([1, -1, -1.0]), np.diag([-1, 1, -1.0])):
    for k in range(4):
        c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]; R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]]) @ flip
        Q = P @ R.T; t = V.min(0) - Q.min(0); Q = Q + t
        if np.abs(Q.max(0) - V.max(0)).max() > 1e-3: continue
        qs = np.unique(np.round(Q, 3), axis=0); vs = np.unique(np.round(V, 3), axis=0)
        err = 0 if len(qs) == len(vs) and np.abs(qs - vs).max() < 2e-3 else 1
        if err == 0: best = (R, t)
assert best is not None, 'no rigid fit between old.stl and the project mesh'
R, t = best; print('fit R', R.round(0).tolist(), 't', t.round(4).tolist())
B = load(new_p).reshape(-1, 3) @ R.T + t
u, inv = np.unique(np.round(B, 5), axis=0, return_inverse=True); F = inv.reshape(-1, 3)
F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
print('old bbox', V.min(0).round(3), V.max(0).round(3), 'new bbox', u.min(0).round(3), u.max(0).round(3), 'tris', ntri_old, '->', len(F))
assert np.abs(u.min(0) - V.min(0)).max() < 1e-3 and np.abs(u.max(0) - V.max(0)).max() < 1e-3, 'bbox moved: placement would shift'
vx = '\n'.join('     <vertex x="%.7g" y="%.7g" z="%.7g"/>' % tuple(v) for v in u)
tx = '\n'.join('     <triangle v1="%d" v2="%d" v3="%d"/>' % tuple(f) for f in F)
lead_v = re.match(r'\s*', m.group(2)).group(0); model = model[:m.start(2)] + '\n' + vx + '\n    ' + model[m.end(2):m.start(4)] + '\n' + tx + '\n    ' + model[m.end(4):]
mc = re.search(r'(<object id="%s" instances_count="\d+">.*?<volume firstid="0" lastid=")(\d+)(")' % oid, cfg, re.S); assert mc and int(mc.group(2)) == ntri_old - 1
assert cfg[mc.start():].count('<volume ', 0, cfg[mc.start():].index('</object>')) == 1
cfg = cfg[:mc.start(2)] + str(len(F) - 1) + cfg[mc.end(2):]
files['3D/3dmodel.model'] = model.encode(); files['Metadata/Slic3r_PE_model.config'] = cfg.encode()
tmp = proj + '.tmp'
with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as o:
    for n, d in files.items(): o.writestr(infos[n], d, zipfile.ZIP_DEFLATED)
os.replace(tmp, proj); print('wrote', proj)
