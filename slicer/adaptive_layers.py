#!/usr/bin/env python3
"""Variable layer height for a PrusaSlicer project, computed from the mesh and written into the 3MF.

    python3 slicer/adaptive_layers.py part.3mf [-o out.3mf] [--check] [--replace]
                                               [--cusp C] [--min 0.10] [--max H]
    python3 slicer/adaptive_layers.py --self-test

Why not the built-in adaptive button: it is GUI-only (the CLI cannot run it), its one "quality"
slider has no stated limit, and the result is not repeatable from a script.

Rule (cusp height, Dolenc and Makela 1994): a surface whose normal makes |nz| with the vertical
shows stair-steps of depth  layer_height * |nz|  measured square to the surface. Keeping that
depth under `cusp` needs  layer_height <= cusp / |nz|.  Vertical walls (nz = 0) take the thickest
layer, shallow slopes the thinnest. Exactly horizontal faces are never cut by a layer plane, so
they do not count.

Per height z (sampled every STEP mm) and per object, printable volumes only:
  1. cut every facet that spans z; note the cut length and the layer height that facet wants;
  2. walk the facets from the thinnest wanted height up, adding their cut lengths; stop at the
     facet where the sum reaches both `--min-run` mm and `--min-share` of that layer's whole
     outline, and take its wanted height (so a sliver facet, or the tilted edges of a few
     perforations in a wall, cannot thin a whole layer);
  3. clamp to [--min, --max];
  4. limit how fast the height may change with z (`--rate`, mm of layer height per mm of z), by
     pulling thick regions down toward thin neighbours, never the other way.
The height is sampled, not integrated: a layer may overshoot a slope's wanted height by up to
rate x its own thickness.

Output: `Metadata/Slic3r_PE_layer_heights_profile.txt`, one line per object that needs one,
`object_id=<n>|z0;h0;z1;h1;...`. n is the 1-based position of the object among the 3MF's
mesh-carrying `<object>` resources (PrusaSlicer's ModelObject index; copies of an object are
alias resources and share its line). z is measured from the bed, piecewise linear. PrusaSlicer
2.9 keeps a profile only if it has an even count of more than 4 numbers and its last z is within
0.001 mm of the object's top; the first layer is always `first_layer_height` whatever the profile
says. An object with no slope to thin gets no line (any profile, even a flat one, blocks organic
supports and can block a wipe tower).

Safety: the result is written to a temporary file beside the target and moved into place only
after `--check` (if given) passes; an existing profile in the project is kept unless `--replace`;
an as-printed plate (`plates.AS_PRINTED`) is refused in place.

`--check` slices the temporary file with the CLI and requires at least 98 % of the layer
boundaries predicted for every profiled object to be present in the G-code. It cannot run on a
project with a raft.

--cusp defaults to --min. The thinnest layer already leaves a step of up to `min` on near-flat
slopes, so asking for less on steeper ones only buys smoothness the shallow areas cannot match.
With cusp = min, thinning starts where |nz| = min / max (60 degrees from horizontal when max is
twice min) and every shallower slope gets the same step depth. No perceptual threshold is
published; the literature treats cusp as a user tolerance (Dolenc and Makela 1994; Wasserfall et
al. 2017, the paper PrusaSlicer's own adaptive code follows). For scale at a 0.20 base:
PrusaSlicer's mid slider only starts thinning below ~26 degrees from horizontal, Cura's reported
0.2 mm topography default below 45.

--max defaults to the object's `layer_height`, so the tool only ever thins layers: the preset's
speeds and widths stay valid. Raise it (up to the printer's `max_layer_height`) to save time on
vertical stretches.
"""
from __future__ import annotations

import argparse
import math
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import threemf  # noqa: E402

PROFILE = "Metadata/Slic3r_PE_layer_heights_profile.txt"
STEP = 0.05          # z sampling, mm
MIN_SHARE = 0.15     # default share of a layer's outline a slope needs before it counts
_VOLUME_RE = re.compile(r'<volume firstid="(\d+)" lastid="(\d+)">(.*?)</volume>', re.S)
_VTYPE_RE = re.compile(r'key="volume_type" value="([^"]*)"')
_OBJ_META_RE = re.compile(r'<metadata type="object" key="([^"]+)" value="([^"]*)"/>')


# ---------------------------------------------------------------- geometry

def wanted_heights(verts: np.ndarray, tris: np.ndarray, zs: np.ndarray, cusp: float,
                   h_min: float, h_max: float, min_run: float,
                   min_share: float = MIN_SHARE) -> np.ndarray:
    """Layer height each z sample wants, before rate limiting. verts in mm with the bed at z = 0."""
    p = verts[tris]                                   # (n, 3, 3)
    n = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
    area2 = np.linalg.norm(n, axis=1)
    keep = area2 > 1e-12
    p, n, area2 = p[keep], n[keep], area2[keep]
    nz = np.abs(n[:, 2] / area2)
    want = np.clip(cusp / np.maximum(nz, 1e-9), h_min, h_max)
    order = np.argsort(p[:, :, 2], axis=1)            # each facet's vertices bottom to top
    p = np.take_along_axis(p, order[:, :, None], axis=1)
    a, b, c = p[:, 0], p[:, 1], p[:, 2]
    out = np.full(len(zs), h_max)
    for i, z in enumerate(zs):
        m = (a[:, 2] < z) & (c[:, 2] > z)             # strict: a horizontal facet is never cut
        if not m.any():
            continue
        A, B, C, w = a[m], b[m], c[m], want[m]
        t_ac = ((z - A[:, 2]) / (C[:, 2] - A[:, 2]))[:, None]
        p1 = A + t_ac * (C - A)                       # the long edge always crosses
        low = B[:, 2] > z                             # cut is below the middle vertex
        t_ab = ((z - A[:, 2]) / np.where(low, B[:, 2] - A[:, 2], 1.0))[:, None]
        t_bc = ((z - B[:, 2]) / np.where(low, 1.0, C[:, 2] - B[:, 2]))[:, None]
        p2 = np.where(low[:, None], A + t_ab * (B - A), B + t_bc * (C - B))
        run = np.linalg.norm((p2 - p1)[:, :2], axis=1)
        k = np.argsort(w)
        cum = np.cumsum(run[k])
        hit = np.searchsorted(cum, max(min_run, min_share * cum[-1]))
        if hit < len(k):
            out[i] = w[k][hit]
    return out


def rate_limit(zs: np.ndarray, h: np.ndarray, rate: float) -> np.ndarray:
    """Largest profile under h whose slope never exceeds `rate` (two sweeps)."""
    h = h.copy()
    dz = np.diff(zs)
    for i in range(1, len(h)):
        h[i] = min(h[i], h[i - 1] + rate * dz[i - 1])
    for i in range(len(h) - 2, -1, -1):
        h[i] = min(h[i], h[i + 1] + rate * dz[i])
    return h


def profile_for(verts, tris, first: float, cusp: float, h_min: float, h_max: float,
                min_run: float, rate: float, min_share: float = MIN_SHARE
                ) -> list[tuple[float, float]] | None:
    """(z, height) points for one object standing on the bed, or None if it needs no profile
    (too short, or nothing to thin). verts are world coordinates and are not modified."""
    v = np.array(verts, float)
    t = np.asarray(tris, int)
    if not len(v) or not len(t):
        return None
    top = float(v[t.ravel(), 2].max())
    zs = np.arange(first, top, STEP)
    if len(zs) < 3:
        return None
    h = rate_limit(zs, wanted_heights(v, t, zs + 1e-6, cusp, h_min, h_max, min_run, min_share), rate)
    if h_max - float(h.min()) < 1e-6:
        return None
    pts = [(0.0, first), (first, first)]
    for i in range(len(zs)):                          # keep only the points where the line bends
        if 0 < i < len(zs) - 1 and abs((h[i] - h[i - 1]) - (h[i + 1] - h[i])) < 1e-9:
            continue
        pts.append((float(zs[i]) if i else first + 1e-4, float(h[i])))
    pts.append((top, float(h[-1])))
    return pts


def simulate_layers(pts: list[tuple[float, float]], first: float, printer_min: float,
                    limit: int = 200_000) -> list[float]:
    """Layer top heights PrusaSlicer makes from a profile (port of Slicing.cpp
    generate_object_layers: the height is read half a minimum layer above the previous top)."""
    flat = [x for p in pts for x in p]
    top = flat[-2]
    out = [first]
    print_z, idx = first, 0
    slice_z = print_z + 0.5 * printer_min
    while print_z + 1e-4 < top:
        if len(out) > limit:
            raise SystemExit("layer simulation did not finish: check --min, --max and --rate")
        while idx + 2 < len(flat) and slice_z >= flat[idx + 2]:
            idx += 2
        height = flat[idx + 1]
        if idx + 2 < len(flat):
            z1, h1, z2, h2 = flat[idx], flat[idx + 1], flat[idx + 2], flat[idx + 3]
            height = h1 + (h2 - h1) * (slice_z - z1) / (z2 - z1) if z2 > z1 else h2
        slice_z = print_z + 0.5 * height
        if slice_z >= top:
            break
        print_z += height
        out.append(print_z)
        slice_z = print_z + 0.5 * printer_min
    return out


# ---------------------------------------------------------------- the 3MF

class Target:
    """One PrusaSlicer ModelObject: its profile index, printable mesh on the bed, settings."""
    def __init__(self, index: int, name: str, verts, tris, settings: dict[str, str]):
        self.index, self.name, self.verts, self.tris, self.settings = index, name, verts, tris, settings


def read_targets(model_xml: str, cfg_xml: str) -> list[Target]:
    meshes = threemf._read_meshes(model_xml)
    carriers = [oid for oid, m in meshes.items() if m.triangles]
    index = {oid: n for n, oid in enumerate(carriers, 1)}
    cfg = {int(oid): body for oid, body in threemf._CFG_OBJECT_RE.findall(cfg_xml)}
    build = model_xml.split("<build>", 1)[1] if "<build>" in model_xml else ""
    placed: dict[int, list[threemf.Matrix]] = {}
    for oid_s, t in threemf._ITEM_RE.findall(build):
        oid, m = int(oid_s), threemf.parse_transform(t)
        mesh = meshes.get(oid)
        if mesh is None:
            raise SystemExit(f"build item refers to missing object {oid}")
        if mesh.triangles and mesh.components:
            raise SystemExit(f"object {oid} has both a mesh and components: not supported")
        if not mesh.triangles:
            if len(mesh.components) != 1 or not meshes[mesh.components[0][0]].triangles:
                raise SystemExit(f"object {oid} is an assembly of several objects: not supported")
            cid, ct = mesh.components[0]
            oid, m = cid, threemf.compose(m, ct)
        placed.setdefault(oid, []).append(m)
    out = []
    for oid in carriers:
        if oid not in placed:
            continue
        mesh, body = meshes[oid], cfg.get(oid, "")
        tris = list(mesh.triangles)
        vols = _VOLUME_RE.findall(body)
        if vols:                                      # printable volumes only
            tris = []
            for a, b, vbody in vols:
                kind = _VTYPE_RE.search(vbody)
                if kind is None or kind.group(1) == "ModelPart":
                    tris.extend(mesh.triangles[int(a):int(b) + 1])
        meta = dict(_OBJ_META_RE.findall(body))
        name = meta.pop("name", f"object-{oid}")
        if not tris:
            print(f"{name}: no printable volume, skipped")
            continue
        used = sorted({i for t in tris for i in t})
        worlds = [np.array([threemf.apply(m, *mesh.vertices[i]) for i in used]) for m in placed[oid]]
        z0 = worlds[0][:, 2]
        for w in worlds[1:]:
            if np.abs(w[:, 2] - z0).max() > 1e-3:
                raise SystemExit(f"{name}: its copies are turned differently, so one profile "
                                 "cannot serve them all; make them separate objects")
        if abs(float(z0.min())) > 1e-3:
            raise SystemExit(f"{name}: bottom is at z = {z0.min():.3f}, not on the bed; "
                             "re-save it from PrusaSlicer first")
        remap = {old: new for new, old in enumerate(used)}
        out.append(Target(index[oid], name, worlds[0], [tuple(remap[i] for i in t) for t in tris], meta))
    return out


def rewrite(src: Path, tmp: Path, profile_text: str | None) -> None:
    """Copy the project to tmp with the profile entry replaced (None = left out). Member order,
    dates and attributes are kept, as slicer/sync_start_gcode.py does."""
    with zipfile.ZipFile(src) as zi:
        items = [(i, zi.read(i.filename)) for i in zi.infolist() if i.filename != PROFILE]
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zo:
        for info, data in items:
            new = zipfile.ZipInfo(info.filename, date_time=info.date_time)
            new.compress_type = zipfile.ZIP_DEFLATED
            new.external_attr = info.external_attr
            new._compresslevel = 9  # type: ignore[attr-defined]  # else ZipInfo ignores the level
            zo.writestr(new, data)
        if profile_text:
            zo.writestr(PROFILE, profile_text, zipfile.ZIP_DEFLATED, compresslevel=9)


def gcode_layer_tops(project: Path) -> list[float]:
    from build_plates import PRUSA
    with tempfile.TemporaryDirectory() as tmp:
        g = Path(tmp) / "check.gcode"
        r = subprocess.run([PRUSA, "--dont-arrange", "--binary-gcode=0", "--export-gcode", "-o", str(g),
                            str(project)], capture_output=True, text=True)
        if r.returncode or not g.exists():
            raise SystemExit("PrusaSlicer could not slice the result:\n" + (r.stderr or r.stdout)[-2000:])
        text = g.read_text(errors="replace")
    info = re.search(r"^; estimated printing time \(normal mode\) = (.*)$", text, re.M)
    print(f"  sliced: {info.group(1).strip() if info else '?'}")
    return [float(x) for x in re.findall(r"^;LAYER_CHANGE\n;Z:([0-9.]+)$", text, re.M)]


def first_value(cfg: dict[str, str], key: str) -> list[float]:
    raw = cfg.get(key)
    if raw is None:
        raise SystemExit(f"the project's settings have no `{key}`: save it from PrusaSlicer first")
    return [float(x) for x in raw.replace("%", "").split(",")]


# ---------------------------------------------------------------- self-test

def self_test() -> None:
    n, r, hgt = 90, 20.0, 20.0
    ring = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), 0.0) for i in range(n)]
    cone_v = np.array(ring + [(0, 0, hgt), (0, 0, 0)])
    cone_t = np.array([(i, (i + 1) % n, n) for i in range(n)] + [((i + 1) % n, i, n + 1) for i in range(n)])
    zs = np.arange(0.2, 19.0, 0.5)
    nz = math.cos(math.atan2(hgt, r * math.cos(math.pi / n)))      # 45 degree flank
    # a cone: one slope, one wanted height; cut above the middle vertex of every flank facet
    h = wanted_heights(cone_v, cone_t, zs, 0.08, 0.05, 0.3, 2.0, 0.0)
    assert np.allclose(h, 0.08 / nz, atol=2e-3), (h.min(), h.max())
    # the same cone on its tip: every cut is below the middle vertex (the other branch), and
    # the outline at height z has the radius z, so the run-length test sees the real outline
    inv_v = cone_v * [1, 1, -1] + [0, 0, hgt]
    inv_t = cone_t[:, ::-1]
    h = wanted_heights(inv_v, inv_t, zs, 0.08, 0.05, 0.3, 40.0, 0.0)
    want = np.where(2 * math.pi * zs * math.cos(math.pi / n) >= 40.0, 0.08 / nz, 0.3)
    edge = np.abs(2 * math.pi * zs - 40.0) < 1.0
    assert np.allclose(h[~edge], want[~edge], atol=2e-3), list(zip(zs, h, want))
    # a box: vertical walls only; its flat top and bottom never count
    box_v = np.array([(x, y, z) for x in (0, 10) for y in (0, 10) for z in (0, 10)], float)
    box_t = np.array([(0, 1, 3), (0, 3, 2), (4, 6, 7), (4, 7, 5), (0, 4, 5), (0, 5, 1),
                      (2, 3, 7), (2, 7, 6), (0, 2, 6), (0, 6, 4), (1, 5, 7), (1, 7, 3)])
    assert np.allclose(wanted_heights(box_v, box_t, np.arange(0.2, 9.9, 0.5), 0.08, 0.05, 0.3, 2.0), 0.3)
    assert profile_for(box_v, box_t, 0.2, 0.1, 0.1, 0.2, 2.0, 0.2) is None      # nothing to thin
    # a box whose top is tilted 2 degrees: a very shallow slope still thins
    wedge_v = box_v.copy()
    wedge_v[[5, 7], 2] += 10 * math.tan(math.radians(2))
    assert wanted_heights(wedge_v, box_t, np.array([10.1]), 0.1, 0.1, 0.2, 2.0, 0.0)[0] < 0.101
    # outline share: the cone beside a 100 mm box is 126 of 526 mm of outline at z = 0+
    both_v = np.vstack([cone_v, box_v * [10, 10, 2] + [50, 0, 0]])
    both_t = np.vstack([cone_t, box_t + len(cone_v)])
    z1 = np.array([1.0])
    assert wanted_heights(both_v, both_t, z1, 0.08, 0.05, 0.3, 2.0, 0.15)[0] < 0.12   # 23 % counts
    assert wanted_heights(both_v, both_t, z1, 0.08, 0.05, 0.3, 2.0, 0.30)[0] == 0.3   # under 30 %
    # rate limit: a step down is approached at the set rate, never exceeded, never raised
    z = np.arange(0, 5, 0.05)
    lim = rate_limit(z, np.where(z < 2.5, 0.3, 0.1), 0.2)
    assert lim.max() <= 0.3 and np.all(np.abs(np.diff(lim)) <= 0.2 * 0.05 + 1e-12) and lim[-1] == 0.1
    # profile shape, and the caller's array is left alone
    before = cone_v.copy()
    pts = profile_for(cone_v, cone_t, 0.2, 0.08, 0.1, 0.2, 2.0, 0.2, 0.0)
    assert pts and pts[0] == (0.0, 0.2) and abs(pts[-1][0] - hgt) < 1e-9 and len(pts) > 2
    assert all(b[0] > a[0] for a, b in zip(pts, pts[1:])) and np.array_equal(before, cone_v)
    # layer simulation, by hand: first 0.2, then 0.1 layers up to 1.0 -> 0.2, 0.3, ... 1.0
    tops = simulate_layers([(0.0, 0.2), (0.2, 0.2), (0.2001, 0.1), (1.0, 0.1)], 0.2, 0.07)
    assert len(tops) == 9 and abs(tops[-1] - 1.0) < 1e-9, tops
    tops = simulate_layers([(0.0, 0.2), (0.2, 0.2), (0.2001, 0.2), (1.0, 0.2)], 0.2, 0.07)
    assert np.allclose(tops, [0.2, 0.4, 0.6, 0.8, 1.0]), tops
    # object numbering: copies are alias resources and share the mesh object's index; a modifier
    # volume is left out of the mesh
    tri = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in box_t)
    vtx = "".join(f'<vertex x="{x}" y="{y}" z="{z}"/>' for x, y, z in box_v)
    tall = "".join(f'<vertex x="{x}" y="{y}" z="{z * 3}"/>' for x, y, z in box_v)
    model = (f'<object id="1" type="model"><mesh><vertices>{vtx}</vertices><triangles>{tri}</triangles></mesh></object>'
             '<object id="2" type="model"><components><component objectid="1"/></components></object>'
             f'<object id="3" type="model"><mesh><vertices>{tall}{vtx}</vertices><triangles>{tri}'
             + "".join(f'<triangle v1="{a + 8}" v2="{b + 8}" v3="{c + 8}"/>' for a, b, c in box_t)
             + '</triangles></mesh></object>'
             '<build><item objectid="3" transform="1 0 0 0 1 0 0 0 1 50 0 0"/>'
             '<item objectid="2" transform="1 0 0 0 1 0 0 0 1 20 0 0"/></build>')   # box placed only as a copy
    cfg = ('<object id="1" instances_count="2"><metadata type="object" key="name" value="box"/></object>'
           '<object id="3" instances_count="1"><metadata type="object" key="name" value="tall"/>'
           '<metadata type="object" key="layer_height" value="0.15"/>'
           '<volume firstid="0" lastid="11"><metadata type="volume" key="volume_type" value="ModelPart"/></volume>'
           '<volume firstid="12" lastid="23"><metadata type="volume" key="volume_type" value="ParameterModifier"/></volume>'
           '</object>')
    got = read_targets(model, cfg)
    assert [(t.index, t.name, len(t.tris)) for t in got] == [(1, "box", 12), (2, "tall", 12)], \
        [(t.index, t.name, len(t.tris)) for t in got]
    assert got[1].settings == {"layer_height": "0.15"} and abs(got[1].verts[:, 2].max() - 30) < 1e-9
    assert abs(got[0].verts[:, 0].min() - 20) < 1e-9          # the copy's own placement is used
    # 3MF rewrite: other members survive byte for byte with their dates, the profile is replaced
    with tempfile.TemporaryDirectory() as d:
        src, dst = Path(d) / "a.3mf", Path(d) / "b.3mf"
        with zipfile.ZipFile(src, "w") as zf:
            zf.writestr(zipfile.ZipInfo("3D/3dmodel.model", date_time=(2026, 1, 2, 3, 4, 6)), model)
            zf.writestr(PROFILE, "object_id=1|old\n")
        rewrite(src, dst, "object_id=2|0;0.2;1;0.1;2;0.1\n")
        with zipfile.ZipFile(dst) as zf:
            assert zf.read(PROFILE) == b"object_id=2|0;0.2;1;0.1;2;0.1\n" and zf.namelist().count(PROFILE) == 1
            assert zf.read("3D/3dmodel.model").decode() == model
            assert zf.getinfo("3D/3dmodel.model").date_time == (2026, 1, 2, 3, 4, 6)
        rewrite(src, dst, None)
        assert PROFILE not in zipfile.ZipFile(dst).namelist()
    print("self-test ok")


# ---------------------------------------------------------------- command line

def main() -> None:
    ap = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0], allow_abbrev=False)
    ap.add_argument("project", nargs="?", type=Path)
    ap.add_argument("-o", "--output", type=Path, help="default: update the project in place")
    ap.add_argument("--cusp", type=float, help="largest stair-step depth, mm (default: --min, see docstring)")
    ap.add_argument("--min", type=float, default=0.10, dest="h_min", help="thinnest layer, mm (default 0.10)")
    ap.add_argument("--max", type=float, dest="h_max", help="thickest layer, mm (default: the object's layer_height)")
    ap.add_argument("--min-run", type=float, default=2.0, help="outline length a slope needs before it counts, mm")
    ap.add_argument("--min-share", type=float, default=MIN_SHARE,
                    help=f"share of the layer's outline a slope needs before it counts (default {MIN_SHARE})")
    ap.add_argument("--rate", type=float, default=0.2, help="layer-height change per mm of z (default 0.2)")
    ap.add_argument("--replace", action="store_true", help="replace a layer profile the project already has")
    ap.add_argument("--check", action="store_true", help="slice the result and require the predicted layers")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if not a.project:
        ap.error("project is required")
    if a.cusp is None:
        a.cusp = a.h_min
    for name, val, ok in (("--cusp", a.cusp, a.cusp > 0), ("--min", a.h_min, a.h_min > 0),
                          ("--max", a.h_max, a.h_max is None or a.h_max > 0),
                          ("--min-run", a.min_run, a.min_run >= 0),
                          ("--min-share", a.min_share, 0 <= a.min_share <= 1),
                          ("--rate", a.rate, a.rate > 0)):
        if not ok:
            ap.error(f"{name} {val} is out of range")

    dst = a.output or a.project
    from plates import AS_PRINTED
    if dst.resolve() == a.project.resolve() and a.project.stem in AS_PRINTED:
        sys.exit(f"{a.project.stem} is an as-printed plate (plates.AS_PRINTED): give -o to write a copy")
    with zipfile.ZipFile(a.project) as zf:
        names = set(zf.namelist())
        if "Metadata/Slic3r_PE.config" not in names:
            sys.exit(f"{a.project.name} has no PrusaSlicer settings (Metadata/Slic3r_PE.config): "
                     "open and save it in PrusaSlicer, or inject a config, first")
        model_xml = zf.read("3D/3dmodel.model").decode("utf-8")
        cfg_xml = zf.read("Metadata/Slic3r_PE_model.config").decode("utf-8") \
            if "Metadata/Slic3r_PE_model.config" in names else ""
        pe = zf.read("Metadata/Slic3r_PE.config").decode("utf-8")
        old = zf.read(PROFILE).decode("utf-8").strip() if PROFILE in names else ""
    if old and not a.replace:
        sys.exit(f"{a.project.name} already has a layer profile ({len(old.splitlines())} object(s)): "
                 "pass --replace to overwrite it")
    cfg = dict(re.findall(r"^; ([A-Za-z_0-9]+) = (.*)$", pe, re.M))
    base = first_value(cfg, "layer_height")[0]
    first = first_value(cfg, "first_layer_height")[0]
    if "%" in cfg["first_layer_height"]:
        first = base * first / 100
    nozzle = min(first_value(cfg, "nozzle_diameter"))
    lo = max(v or 0.07 for v in first_value(cfg, "min_layer_height"))
    hi = min(v or 0.75 * nozzle for v in first_value(cfg, "max_layer_height"))
    raft = int(first_value(cfg, "raft_layers")[0]) if "raft_layers" in cfg else 0
    if a.check and raft:
        sys.exit("--check cannot verify a project with a raft")
    if cfg.get("support_material_style", "").strip() == "organic" and cfg.get("support_material", "0").strip() == "1":
        sys.exit("organic supports are on: PrusaSlicer refuses them with a variable layer height")

    lines, plans = [], []
    for t in read_targets(model_xml, cfg_xml):
        obj_base = float(t.settings.get("layer_height") or base)
        h_max = a.h_max if a.h_max is not None else obj_base
        if not lo <= a.h_min <= h_max <= hi:
            sys.exit(f"{t.name}: need printer min {lo:g} <= --min {a.h_min:g} <= max {h_max:g} "
                     f"<= printer max {hi:g}")
        pts = profile_for(t.verts, t.tris, first, a.cusp, a.h_min, h_max, a.min_run, a.rate, a.min_share)
        top = float(t.verts[:, 2].max())
        if pts is None:
            print(f"{t.name}: {top:.2f} mm tall, nothing to thin, no profile")
            continue
        tops = simulate_layers(pts, first, lo)
        n_old = len(simulate_layers([(0.0, first), (first, first), (first + 1e-4, obj_base), (top, obj_base)], first, lo))
        hs = [h for _, h in pts[2:]]
        lines.append(f"object_id={t.index}|" + ";".join(f"{z:.6g};{h:.6g}" for z, h in pts) + "\n")
        plans.append((t.name, tops))
        print(f"{t.name}: {top:.2f} mm tall, layers {n_old} -> {len(tops)}, height {min(hs):.3f}-{max(hs):.3f} mm")
    if not lines and not old:
        print("no object needs a profile: nothing written")
        return

    tmp = dst.with_name(dst.stem + ".alh-tmp.3mf")
    try:
        rewrite(a.project, tmp, "".join(lines) or None)
        if a.check and plans:
            # the G-code's ;Z: values carry the project's z_offset
            got = np.array(sorted(gcode_layer_tops(tmp))) - float(cfg.get("z_offset") or 0)
            print(f"  G-code: {len(got)} layers")
            for name, tops in plans:
                want = np.array(tops)
                at = np.searchsorted(got, want)
                near = np.abs(got[np.clip(at, 0, len(got) - 1)] - want) < 2e-3
                near |= np.abs(got[np.clip(at - 1, 0, len(got) - 1)] - want) < 2e-3
                print(f"  {name}: {int(near.sum())} of {len(want)} predicted layers found")
                if float(near.mean()) < 0.98:
                    sys.exit(f"{name}: the slicer did not follow the profile; {dst.name} left untouched")
        os.replace(tmp, dst)
    finally:
        if tmp.exists():
            tmp.unlink()
    print(f"wrote {dst}")


if __name__ == "__main__":
    main()
