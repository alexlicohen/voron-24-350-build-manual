#!/usr/bin/env python3
"""One-off print projects (side projects, household parts, mods) for the Core One+.

A project is a folder `prints/<slug>/` (git-ignored: third-party and household files never ship with
this public repo) holding `print.json`, the models and everything built from them. This tool applies
the house rules from `slicer/ONEOFF.md` so they are not re-derived per project:

  new SLUG      scaffold prints/SLUG/ (print.json, README.md, optional OpenSCAD stub)
  build SLUG    models -> plate -> SLUG.3mf with the full config injected -> sliced .gcode/.bgcode,
                then the gate: every rule key in the sliced footer, extents on the bed, slicer warnings
  upload SLUG   PUT the current .bgcode to the printer's USB. Never starts a print, never deletes.
  list          projects and their last build

print.json:
  title, material (see MATERIALS), layer_height (0.20; 0.15 for visible curves) or preset (a full stock
  print-preset name, e.g. "0.28mm DRAFT @COREONE HF0.4"), perimeters, fill_density, brim_width,
  supports ("none" | "organic-bed" | "painted" = only where a 3MF's painted enforcers ask), version,
  runs (how many times the plate is printed), color_changes: [z, ...] (an M600 at each height),
  overrides: {"key": {"value": "...", "why": "..."}}   every departure from the rules names its reason
  pieces: [{"name": "...", "file": "x.stl" | "scad": "x.scad", "defines": {"K": 1}, "copies": N,
            "rotate_x": deg, "rotate_y": deg, "mirror": "x"|"y"|"z", "rotate": deg about Z (in that order),
            "settings": {"brim_type": "no_brim", ...} (per-object slicer keys),
            "at": [x, y] (bed position of the piece's centre) | "origin": [x, y] (bed position of the
            model origin, for hand-nested layouts); a list of positions when copies > 1}]
    No piece positioned: one piece goes to the bed centre, several are arranged (tools/platearrange,
    6 mm apart) and the set is centred. Positioned pieces are checked for the gap between them.
  source_3mf: "designer.3mf" instead of pieces: its objects, painted supports, modifiers and per-object
    settings are kept, its config is replaced by ours. source_shift: [dx, dy] moves everything (a
    multi-bed file's second bed), source_arrange: true re-arranges the objects.

usage: oneoff.py new SLUG [--material petg-sunlu-black] [--title "..."] [--scad]
       oneoff.py build SLUG [--bump]
       oneoff.py upload SLUG
       oneoff.py list | --self-test
"""
from __future__ import annotations

import argparse
import datetime
import functools
import glob
import json
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

try: import numpy as np
except ImportError: raise SystemExit("oneoff.py needs numpy (pip install -r requirements-arrange.txt)")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(ROOT / "tools" / "platearrange"))
import platearrange as pa  # noqa: E402
from platearrange.measure import min_gap as measure_gap, part_from_mesh  # noqa: E402
from build_config import BASE_PRINTER, FLAPS_OFF, FLAPS_ON, _append_gcode, asa_start_gcode, cold_start_gcode  # noqa: E402
from build_plates import PRUSA, config_lines, inject_3mf, read_footer, run  # noqa: E402
from geom import read_stl  # noqa: E402
from resolve_preset import load_bundle, resolve  # noqa: E402

PRINTS = Path(os.environ.get("ONEOFF_PRINTS") or ROOT / "prints")
BED = (250.0, 220.0)
EDGE_WARN = 10.0          # mm from a bed edge below which the build warns (parts over the edge fail)
GAP = 6.0                 # mm between pieces when the build arranges them (PrusaSlicer's default)
GAP_LADDER = (6.0, 5.0, 4.0)    # one-offs only (Alex 12-07); Voron plates stay at 6
EDGE_LAST = 10.0          # Alex 12-07: a 4 mm gap is preferred over sitting 10 mm from an edge (both are acceptable)
EDGE_LADDER = (25.0, 20.0, 15.0)   # arranged plates: the widest edge margin that fits (25 = the Voron plate rule)
GAP_NOTE, GAP_FAIL = 5.0, 1.0   # hand-placed pieces: note under 5 mm, refuse under 1 (1 mm gave a path conflict)
CHANGE_XML = "Metadata/Prusa_Slicer_custom_gcode_per_print_z.xml"
PRINTER_CFG = PRINTS / "printer.json"   # git-ignored: {"host": ..., "keychain_service": ...}; never in this public repo
SLUG_RE = r"[a-z0-9][a-z0-9-]*"

# material -> filament preset, sheet, Z offset on that sheet with the cold-probe start, shrinkage
# (None = the preset's), AFS flap lines. Add a row only after a print on that sheet (ONEOFF.md § Materials).
MATERIALS = {
    "petg-sunlu-black": dict(filament="Sunlu PETG @COREONE HF0.4", sheet="textured", z_offset="0.05",
                             shrink="0%", flaps=True),          # shrink measured 0 on the 150 mm gauge, 12-03
    "petg-prusament-orange": dict(filament="Prusament PETG @COREONE HF0.4", sheet="textured", z_offset="0.05",
                                  shrink=None, flaps=True),     # shrinkage unmeasured: preset figure kept
    # PETG V0: satin, not textured (index row 59); +0.06 from the B11 Z ladder at bed centre (11-23), 7 plates printed.
    # B11 also ran EM 1.00 and a 25 mm/s first layer: carry those as project overrides.
    "petg-v0-prusament": dict(filament="Prusament PETG V0 @COREONE HF0.4", sheet="satin", z_offset="0.06",
                              shrink=None, flaps=True),
    # Prusament PLA: sheet and Z offset carried from pla-elegoo, not tuned on a Prusament PLA print yet.
    "pla-prusament": dict(filament="Prusament PLA @COREONE HF0.4", sheet="satin", z_offset="0.05", shrink=None, flaps=True),
    "pla-elegoo": dict(filament="Elegoo PLA @COREONE HF0.4", sheet="satin", z_offset="0.05", shrink=None, flaps=True),
    # ASA: the Voron plate profile as it printed (build_config.build: 0.20 STRUCTURAL, 4 perimeters, 40 %, 0.4 widths,
    # first layer at 95 % flow, chamber gate 48), not the PETG/PLA rule set. No flap lines: ASA runs Adv. Filtration.
    "asa-prusament": dict(filament="Prusament ASA @COREONE HF0.4", sheet="satin", z_offset="0.08", shrink="0%", flaps=False,
                          base="asa", note="ASA plate profile: brim 3 mm on parts of 30 mm and over, cover the printer, Adv. Filtration"),
    "tpu-generic": dict(filament="Generic FLEX @COREONE", sheet="textured", z_offset="0.05", shrink=None, flaps=True,
                        note="UNTESTED material: sliced once (INBXX grommets), never printed; sheet and Z offset are guesses"),
}
RULE_KEYS = ("skirts", "fill_pattern", "seam_position", "scarf_seam_placement", "scarf_seam_only_on_smooth",
             "avoid_crossing_perimeters", "top_one_perimeter_type", "external_perimeter_speed", "z_offset",
             "filament_shrinkage_compensation_xy", "filament_shrinkage_compensation_z")
# easy-release supports for PETG (12-05, the INBXX hinge rails): trees from the bed only, looser interface
SUPPORTS = {
    "none": {"support_material": "0", "support_material_auto": "0"},
    "organic-bed": {"support_material": "1", "support_material_auto": "1", "support_material_style": "organic",
                    "support_material_buildplate_only": "1", "support_material_contact_distance": "0.25",
                    "support_material_interface_layers": "2", "support_material_interface_spacing": "0.4",
                    "support_material_xy_spacing": "100%"},
    # a designer's 3MF with painted enforcers: supports only where painted (their orientation, their supports)
    "painted": {"support_material": "1", "support_material_auto": "0"},
}
JUNK = ("renamed_from", "compatible_prints", "compatible_printers", "compatible_printers_condition",
        "compatible_prints_condition", "inherits")


def print_preset(layer_height: float) -> str:
    return f"{layer_height:.2f}mm BALANCED @COREONE HF0.4"


def rules(stock: dict[str, str], mat: dict) -> dict[str, str]:
    """The house rules as config keys. `build` refuses a slice whose footer disagrees with any of them."""
    r = {
        "skirts": "0",                                   # no skirts (Alex 10-28)
        "fill_pattern": "gyroid",                        # default infill (Alex 10-31)
        "seam_position": "nearest",                      # aesthetic set (Alex 11-30) ...
        "scarf_seam_placement": "contours",
        "scarf_seam_only_on_smooth": "1",
        "avoid_crossing_perimeters": "1",
        "top_one_perimeter_type": "top",
        "external_perimeter_speed": str(int(float(stock["external_perimeter_speed"]) / 2)),   # ... 50 % of the preset
        "z_offset": mat["z_offset"],                     # cold-probe start costs Live-Z; per sheet
    }
    if mat["shrink"] is not None:
        r["filament_shrinkage_compensation_xy"] = r["filament_shrinkage_compensation_z"] = mat["shrink"]
    return r


def build_config(proj: dict, sections: dict | None = None) -> tuple[dict[str, str], dict[str, str]]:
    """Full config for a project and the subset the gate checks. Stock preset first, never a copied file."""
    if proj["material"] not in MATERIALS:
        raise SystemExit(f"material {proj['material']!r}: not one of {', '.join(MATERIALS)}")
    mat = MATERIALS[proj["material"]]
    sections = sections or load_bundle()
    if mat.get("base") == "asa":
        import build_config as plate
        if "preset" in proj or float(proj.get("layer_height", 0.20)) != 0.20:
            raise SystemExit("ASA uses the plate profile (0.20 STRUCTURAL); change single keys as overrides")
        pname = plate.BASE_PRINT
        cfg = plate.build("black", "oneoff", "#1D1D1F", "one-off print on the Voron ASA plate profile")   # an empty note stops the slice
        gate = {k: cfg[k] for k in RULE_KEYS if k in cfg}
        want = {"skirts": "0", "fill_pattern": "gyroid", "seam_position": "nearest", "z_offset": mat["z_offset"],
                "filament_shrinkage_compensation_xy": mat["shrink"]}
        if any(gate.get(k) != v for k, v in want.items()): raise SystemExit(f"ASA plate profile no longer matches the house rules: {want}")
    else:
        pname = proj.get("preset") or print_preset(float(proj.get("layer_height", 0.20)))
        try: stock = resolve(sections, "print", pname)
        except (KeyError, SystemExit, ValueError) as e: raise SystemExit(f"no stock print preset {pname!r} ({e})")
        fil = resolve(sections, "filament", mat["filament"])
        cfg = {}
        cfg.update(stock); cfg.update(fil); cfg.update(resolve(sections, "printer", BASE_PRINTER))
        cfg["start_gcode"] = cold_start_gcode()              # cold-probe start (loadcell noise workaround)
        if mat["flaps"]:                                     # AFS bypass flaps for PLA/PETG
            cfg["start_filament_gcode"] = _append_gcode(fil["start_filament_gcode"], FLAPS_ON)
            cfg["end_filament_gcode"] = _append_gcode(fil["end_filament_gcode"], FLAPS_OFF)
        gate = rules(stock, mat)
        cfg.update(gate)
    for k in ("perimeters", "fill_density", "brim_width"):
        if k in proj: cfg[k] = gate[k] = str(proj[k])
    sup = proj.get("supports", "none")
    if sup not in SUPPORTS: raise SystemExit(f"supports {sup!r}: not one of {', '.join(SUPPORTS)}")
    cfg.update(SUPPORTS[sup]); gate["support_material"] = SUPPORTS[sup]["support_material"]
    for k, o in proj.get("overrides", {}).items():
        if not isinstance(o, dict) or not str(o.get("why", "")).strip():
            raise SystemExit(f"override {k}: needs {{\"value\": ..., \"why\": ...}} (a departure from the rules names its reason)")
        if k not in cfg: raise SystemExit(f"override {k}: not a PrusaSlicer key in this config")
        cfg[k] = str(o["value"])
        if k in gate: gate[k] = str(o["value"])
    cfg["print_settings_id"], cfg["filament_settings_id"], cfg["printer_settings_id"] = pname, mat["filament"], BASE_PRINTER
    # without this PrusaSlicer loads the printer as a detached preset and shows no send button (Alex 12-02)
    cfg["inherits_cummulative"] = f';;"{BASE_PRINTER}"'
    for j in JUNK: cfg.pop(j, None)
    return cfg, gate


def openscad() -> str:
    hits = sorted(glob.glob("/Applications/OpenSCAD*.app/Contents/MacOS/OpenSCAD"))
    if not hits: raise SystemExit("OpenSCAD not found in /Applications")
    return hits[-1]


@functools.lru_cache(maxsize=None)
def slicer_keys() -> frozenset[str]:
    """Every option name this PrusaSlicer knows (the resolved presets leave some out, e.g. brim_type)."""
    out = subprocess.run([PRUSA, "--help-fff"], capture_output=True, text=True).stdout
    return frozenset(m.replace("-", "_") for m in re.findall(r"^ --([a-z0-9-]+)", out, re.M))


STL_REC = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])


def load_stl(path: Path) -> np.ndarray:
    """Triangles as an (n, 3, 3) float array. Binary STLs straight from the file; ASCII through geom.read_stl."""
    size = path.stat().st_size
    if size >= 84:
        n = int(np.fromfile(path, dtype="<u4", count=1, offset=80)[0])
        if size == 84 + 50 * n: return np.fromfile(path, dtype=STL_REC, offset=84)["v"].astype(np.float64)
    return np.asarray(read_stl(path), dtype=np.float64).reshape(-1, 3, 3)


def write_stl(tris: np.ndarray, dst: Path) -> None:
    rec = np.zeros(len(tris), dtype=STL_REC); rec["v"] = tris
    dst.write_bytes(b"\0" * 80 + struct.pack("<I", len(tris)) + rec.tobytes())


def orient(tris: np.ndarray, piece: dict) -> np.ndarray:
    """rotate_x, rotate_y, mirror, rotate (about Z), in that order, about the model origin; then down onto z = 0."""
    def rot(axis: int, deg: float) -> np.ndarray:
        i, j = (axis + 1) % 3, (axis + 2) % 3
        c, s = round(math.cos(math.radians(deg)), 12), round(math.sin(math.radians(deg)), 12)
        r = np.eye(3); r[i, i], r[i, j], r[j, i], r[j, j] = c, -s, s, c
        return r
    m = np.eye(3)
    for key, axis in (("rotate_x", 0), ("rotate_y", 1)):
        if piece.get(key): m = rot(axis, float(piece[key])) @ m
    flip = "mirror" in piece
    if flip:
        if piece["mirror"] not in ("x", "y", "z"): raise SystemExit(f"piece {piece['name']}: mirror is x, y or z")
        d = np.eye(3); a = "xyz".index(piece["mirror"]); d[a, a] = -1.0
        m = d @ m
    if piece.get("rotate"): m = rot(2, float(piece["rotate"])) @ m
    out = np.asarray(tris, dtype=np.float64) @ m.T
    if flip: out = out[:, ::-1]                              # a mirror turns the triangles inside out: reverse the winding
    out = out.copy(); out[..., 2] -= out[..., 2].min()
    return out


def moved(tris: np.ndarray, deg: float, tx: float, ty: float) -> np.ndarray:
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return tris @ np.array([[c, s, 0], [-s, c, 0], [0, 0, 1.0]]) + (tx, ty, 0.0)


def xy_box(meshes: list) -> tuple[float, float, float, float]:
    lo = np.min([m[..., :2].reshape(-1, 2).min(axis=0) for m in meshes], axis=0)
    hi = np.max([m[..., :2].reshape(-1, 2).max(axis=0) for m in meshes], axis=0)
    return float(lo[0]), float(hi[0]), float(lo[1]), float(hi[1])


def as_part(name: str, mesh: np.ndarray) -> tuple:
    """(name, vertices, triangle indices) as tools/platearrange takes a mesh."""
    return name, mesh.reshape(-1, 3), np.arange(len(mesh) * 3).reshape(-1, 3)


def pack(items: list):
    """platearrange on one bed. Tried in order: each gap of GAP_LADDER (6, 5, 4) at the widest edge margin of
    EDGE_LADDER that fits; then, as the last resort, the same gaps at EDGE_LAST. Returns placements."""
    why = "nothing tried"
    for gap, edge in [(g, e) for g in GAP_LADDER for e in EDGE_LADDER] + [(g, EDGE_LAST) for g in GAP_LADDER]:
        try: res = pa.arrange_detailed(items, bed=BED, gap=gap, edge_margin=edge, max_beds=1, large_centre=1.0)
        except pa.NoFit as e: why = str(e); continue
        if res.beds == 1:
            print(f"  arranged {gap:g} mm apart, {edge:g} mm or more from every edge")
            return res.placements
        why = f"{res.beds} plates needed"
    raise SystemExit(f"the pieces do not fit on one plate {GAP_LADDER[-1]:g} mm apart and {EDGE_LAST:g} mm from the edges ({why}): split the project or place them by hand")


def arrange(meshes: list, brim: float, sep: float) -> list:
    """Several unpositioned pieces: platearrange (see pack), then the set centred on the bed."""
    items = [pa.Item(i, *as_part("", m)[1:], brim=brim + sep if brim > 0 else 0.0) for i, m in enumerate(meshes)]
    out = [moved(m, pl.rot_deg, pl.x, pl.y) for m, pl in zip(meshes, pack(items))]
    x0, x1, y0, y1 = xy_box(out)
    return [moved(m, 0, BED[0] / 2 - (x0 + x1) / 2, BED[1] / 2 - (y0 + y1) / 2) for m in out]


def positions(piece: dict, n: int) -> list | None:
    for key in ("origin", "at"):
        if key in piece:
            pts = piece[key] if piece[key] and isinstance(piece[key][0], (list, tuple)) else [piece[key]]
            if len(pts) != n: raise SystemExit(f"piece {piece['name']}: {n} copies need {n} \"{key}\" positions, got {len(pts)}")
            return [(key, float(x), float(y)) for x, y in pts]
    return None


def layout(pieces: list[dict], sources: list[list], brim: float = 0.0, sep: float = 0.0) -> list[tuple[dict, str, list]]:
    """(piece, instance name, mesh on the bed) for every copy of every piece."""
    inst = []
    for piece, tris in zip(pieces, sources):
        n = int(piece.get("copies", 1)); pos = positions(piece, n); mesh = orient(tris, piece)
        for c in range(n):
            inst.append((piece, piece["name"] + (f" {c + 1}" if n > 1 else ""), mesh, pos[c] if pos else None))
    placed = [i for i in inst if i[3]]
    if placed and len(placed) != len(inst): raise SystemExit("position every piece (\"at\" / \"origin\") or none of them")
    if placed:
        out = []
        for piece, name, mesh, (key, x, y) in inst:
            if key == "at": x0, x1, y0, y1 = xy_box([mesh]); x, y = x - (x0 + x1) / 2, y - (y0 + y1) / 2
            out.append((piece, name, moved(mesh, 0, x, y)))
        return out
    if len(inst) == 1:
        x0, x1, y0, y1 = xy_box([inst[0][2]])
        return [(inst[0][0], inst[0][1], moved(inst[0][2], 0, BED[0] / 2 - (x0 + x1) / 2, BED[1] / 2 - (y0 + y1) / 2))]
    return [(i[0], i[1], m) for i, m in zip(inst, arrange([i[2] for i in inst], brim, sep))]


def min_gap(parts: list[tuple], brim: float = 0.0) -> tuple[float, str] | None:
    """Smallest distance between two pieces' outlines (brims included) and the pair. parts: (name, vertices, triangles)."""
    if len(parts) < 2: return None
    d, who = measure_gap([part_from_mesh(np.asarray(v, dtype=np.float64), np.asarray(t), brim) for _n, v, t in parts])
    return (d, f"{parts[who[0]][0]} / {parts[who[1]][0]}") if who else None


def stage_3mf(src: Path, dst: Path, ini: Path, tmp: Path, proj: dict) -> tuple[list[tuple], int]:
    """A designer's project as the plate: geometry, paint, modifiers and per-object settings kept, config replaced."""
    cur = src
    if proj.get("source_arrange") or proj.get("source_shift"):
        pr = pa.read_3mf(src)
        if proj.get("source_arrange"):
            pl = pack(pr.to_items())
        else:
            dx, dy = proj["source_shift"]; pl = [pa.Placement(it.index, 0, 0.0, float(dx), float(dy)) for it in pr.items]
        cur = tmp / "positioned.3mf"; pa.write_3mf(src, cur, pl)
    head = f"; generated by slicer/oneoff.py: stock presets + the house rules, over {src.name}"
    paint = 0
    with zipfile.ZipFile(cur) as zi, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zo:
        for n in zi.namelist():
            if "wipe_tower" in n or n in ("Metadata/Slic3r_PE.config", CHANGE_XML): continue      # designer's tower, config, colour changes
            data = zi.read(n)
            if n.endswith(".model"): paint += data.count(b"slic3rpe:custom_supports")
            zo.writestr(n, data)
        zo.writestr("Metadata/Slic3r_PE.config", "\n".join([head] + config_lines(ini)) + "\n")
    return [(it.name, it.vertices, it.triangles) for it in pa.read_3mf(dst).items], paint


def change_xml(zs: list) -> str:
    """Colour changes as the GUI's layer slider saves them: the printer stops with M600 at each height."""
    codes = "".join(f'<code print_z="{float(z):.2f}" type="0" extruder="1" color="#FF8000" extra="" gcode="M600"/>\n' for z in sorted(zs))
    return f'<?xml version="1.0" encoding="utf-8"?>\n<custom_gcodes_per_print_z>\n{codes}<mode value="SingleExtruder"/>\n</custom_gcodes_per_print_z>\n'


def extents(gcode_text: str) -> tuple[float, float, float, float]:
    xs, ys, on = [], [], False
    for l in gcode_text.splitlines():
        if l.startswith(";LAYER_CHANGE"): on = True
        elif on:
            m = re.match(r"G[123] X(-?[\d.]+) Y(-?[\d.]+) (?:[IJ]-?[\d.]+ )*E[\d.]", l)   # arc bulge past its end points is ignored
            if m: xs.append(float(m[1])); ys.append(float(m[2]))
    if not xs: raise SystemExit("GATE FAILED\n  no extrusion moves in the sliced file")
    return min(xs), max(xs), min(ys), max(ys)


def time_tag(raw: str) -> str:
    d, h, m = (int(x.group(1)) if (x := re.search(rf"(\d+){u}", raw)) else 0 for u in "dhm")
    h += 24 * d
    return f"{h}h{m:02d}m" if h else f"{m}m"


def norm(v: str) -> str:
    return v.strip().strip('"')


def log_line(readme: str, line: str) -> str:
    """Append a build-log line; a rebuild of the same version on the same day replaces its line."""
    head = line.split(":")[0] + ":"
    kept = [l for l in readme.rstrip("\n").split("\n") if not l.startswith(f"- {head}")]
    return "\n".join(kept) + f"\n- {line}\n"


def load(slug: str) -> tuple[Path, dict]:
    if not re.fullmatch(SLUG_RE, slug): raise SystemExit("slug: lower-case letters, digits and hyphens")
    d = PRINTS / slug
    if not (d / "print.json").exists(): raise SystemExit(f"{d}/print.json: no such project (oneoff.py new {slug})")
    return d, json.loads((d / "print.json").read_text())


def cmd_new(a) -> None:
    if not re.fullmatch(SLUG_RE, a.slug): raise SystemExit("slug: lower-case letters, digits and hyphens")
    d = PRINTS / a.slug
    if d.exists(): raise SystemExit(f"{d} exists")
    if a.material not in MATERIALS: raise SystemExit(f"material: one of {', '.join(MATERIALS)}")
    d.mkdir(parents=True)
    title = a.title or a.slug.replace("-", " ")
    piece = {"name": title, "scad": f"{a.slug}.scad"} if a.scad else {"name": title, "file": f"{a.slug}.stl"}
    proj = {"title": title, "material": a.material, "layer_height": 0.20, "perimeters": 3, "fill_density": "15%",
            "brim_width": 0, "supports": "none", "version": 1, "overrides": {}, "pieces": [piece]}
    if MATERIALS[a.material].get("base") == "asa":          # the plate profile's own walls and infill; ASA takes a brim
        del proj["perimeters"], proj["fill_density"]; proj["brim_width"] = 3
    (d / "print.json").write_text(json.dumps(proj, indent=2) + "\n")
    if a.scad:
        (d / f"{a.slug}.scad").write_text(f"// {title}. Units mm. Model it in the orientation it prints in, resting on z = 0.\n"
                                           "// Name every measured dimension as a variable with where it was measured.\n\ncube([20, 20, 5]);\n")
    mat = MATERIALS[a.material]
    (d / "README.md").write_text(
        f"# {title}\n\nMaterial: {a.material} ({mat['filament']}, {mat['sheet']} sheet). Rules: `slicer/ONEOFF.md`.\n\n"
        "## What it is for\n\n## Measurements (what, where measured, by whom)\n\n## Decisions\n\n"
        "## Sources and licences (third-party models: Printables id, licence; keep them out of git)\n\n## Log\n")
    print(f"{d} (project) : edit print.json, add the model, then `oneoff.py build {a.slug}`")


def cmd_build(a) -> None:
    d, proj = load(a.slug)
    if a.bump:
        proj["version"] = int(proj.get("version", 1)) + 1
        (d / "print.json").write_text(json.dumps(proj, indent=2) + "\n")
    v = int(proj.get("version", 1)); stem = f"{a.slug}-v{v}"
    cfg, gate = build_config(proj)
    with tempfile.TemporaryDirectory(prefix="oneoff-") as t:
        tmp = Path(t); ini = tmp / "p.ini"
        ini.write_text("\n".join(f"{k} = {val}" for k, val in sorted(cfg.items())) + "\n")
        dst = d / f"{a.slug}.3mf"; brim = float(cfg.get("brim_width", 0) or 0); painted = 0
        if "source_3mf" in proj:
            if proj.get("pieces"): raise SystemExit("source_3mf or pieces, not both")
            parts, painted = stage_3mf(d / proj["source_3mf"], dst, ini, tmp, proj)
            print(f"  {proj['source_3mf']}: {len(parts)} object(s), {painted} painted-support facet(s)")
        else:
            sources = []
            for piece in proj["pieces"]:
                if "scad" in piece:
                    defs = piece.get("defines", {})
                    src = d / (Path(piece["scad"]).stem + re.sub(r"[^A-Za-z0-9.-]+", "_", "".join(f"-{k}{val}" for k, val in defs.items())) + ".stl")
                    run([openscad(), "-o", str(src), *[x for k, val in defs.items() for x in ("-D", f"{k}={json.dumps(val)}")], str(d / piece["scad"])])
                else: src = d / piece["file"]
                sources.append(load_stl(src))
            inputs, names, per_object, parts = [], {}, {}, []
            for n, (piece, name, mesh) in enumerate(layout(proj["pieces"], sources, brim, float(cfg.get("brim_separation", 0) or 0)), 1):
                out = tmp / f"{n:02d}_{re.sub(r'[^A-Za-z0-9]+', '_', name)}.stl"; write_stl(mesh, out)
                x0, x1, y0, y1 = xy_box([mesh])
                print(f"  {name:28s} X {x0:6.1f}-{x1:6.1f}  Y {y0:6.1f}-{y1:6.1f}")
                inputs.append(str(out)); names[out.name] = name
                if piece.get("settings"):
                    unknown = [k for k in piece["settings"] if k not in slicer_keys()]
                    if unknown: raise SystemExit(f"piece {piece['name']}: settings {unknown} are not PrusaSlicer keys in this config")
                    per_object[out.name] = {k: str(v) for k, v in piece["settings"].items()}
                parts.append(as_part(name, mesh))
            run([PRUSA, "--load", str(ini), "--merge", "--dont-arrange", "--export-3mf", "-o", str(dst), *inputs])
            inject_3mf(dst, ini, per_object, names)
        changes = proj.get("color_changes") or []
        if changes:
            with zipfile.ZipFile(dst, "a") as z: z.writestr(CHANGE_XML, change_xml(changes))
        gap = min_gap(parts, brim)
        g = tmp / "p.gcode"
        p = run([PRUSA, "--dont-arrange", "--binary-gcode=0", "--export-gcode", "-o", str(g), str(dst)])
        _h, grams, raw, foot = read_footer(g)
        text = g.read_text(errors="replace")
        # ---- the gate
        bad = [f"{k}: sliced {norm(foot.get(k, '<missing>'))!r}, rule {val!r}" for k, val in gate.items() if norm(foot.get(k, "")) != norm(val)]
        if norm(foot.get("start_gcode", "")) != norm(cfg["start_gcode"]): bad.append("start_gcode is not the cold-probe start")
        if MATERIALS[proj["material"]]["flaps"] and "M106 P3 S160" not in text: bad.append("AFS flap line M106 P3 S160 missing")
        with zipfile.ZipFile(dst) as z:
            if "; inherits_cummulative = " not in z.read("Metadata/Slic3r_PE.config").decode(): bad.append("3MF lacks inherits_cummulative (no send button)")
        x0, x1, y0, y1 = extents(text)
        margin = min(x0, BED[0] - x1, y0, BED[1] - y1)
        if margin < 0: bad.append(f"print leaves the bed: X {x0:.1f}-{x1:.1f} Y {y0:.1f}-{y1:.1f}")
        sup = len(re.findall(r"^;TYPE:Support material$", text, re.M))
        if proj.get("supports", "none") == "none" and sup: bad.append("support material in a supports: none project")
        if proj.get("supports") == "painted" and not painted: bad.append("supports: painted, but the source has no painted supports")
        if proj.get("supports", "none") != "none" and not sup: bad.append(f"supports: {proj['supports']}, but the slice has no support material")
        m600 = len(re.findall(r"^M600", text[text.find(";LAYER_CHANGE"):], re.M))
        if m600 != len(changes): bad.append(f"{len(changes)} colour change(s) asked, {m600} M600 in the sliced file")
        if gap and gap[0] < GAP_FAIL: bad.append(f"pieces {gap[1]} are {gap[0]:.1f} mm apart (under {GAP_FAIL:g}: path conflicts)")
        # everything the slicer says besides its progress lines is a warning (wording varies: floating, loose, conflict ...)
        warn = [l for l in (p.stdout + p.stderr).splitlines() if l.strip() and not re.match(r"\d+ => |Slicing result exported", l)]
        if bad: raise SystemExit("GATE FAILED\n  " + "\n  ".join(bad))
        tag = time_tag(raw); bg = d / f"{stem}_{tag}.bgcode"; new = tmp / "p.bgcode"
        run([PRUSA, "--dont-arrange", "--binary-gcode=1", "--export-gcode", "-o", str(new), str(dst)])
        for old in d.glob(f"{stem}_*.*gcode"): old.unlink()          # same version rebuilt: one current file
        shutil.move(str(new), bg)
    line = (f"{datetime.date.today().isoformat()} v{v}: {raw}, {grams:.1f} g, {proj['material']}, layer {foot.get('layer_height')}, "
            f"{foot.get('perimeters')} perimeters, {foot.get('fill_pattern')} {foot.get('fill_density')}, supports {proj.get('supports', 'none')}, "
            f"nearest edge {margin:.1f} mm, {len(warn)} slicer warning line(s)"
            + (f", colour change at Z {', '.join(f'{float(z):g}' for z in sorted(changes))}" if changes else "")
            + (f", print x{runs}: {grams * runs:.0f} g in all" if (runs := int(proj.get("runs", 1))) > 1 else ""))
    readme = d / "README.md"
    if readme.exists(): readme.write_text(log_line(readme.read_text(), line))
    print(f"gate passed ({len(gate) + 6} rule checks). {line}")
    mat = MATERIALS[proj["material"]]
    print(f"  sheet: {mat['sheet']}" + (f"\n  note: {mat['note']}" if mat.get("note") else ""))
    if gap and gap[0] < GAP_NOTE: print(f"  note: {gap[1]} are {gap[0]:.1f} mm apart (under {GAP_NOTE:g})")
    if painted and proj.get("supports", "none") == "none": print(f"  note: the source has {painted} painted-support facet(s); supports are off")
    if margin < EDGE_WARN: print(f"  note: {margin:.1f} mm from a bed edge (under {EDGE_WARN:.0f})")
    for l in warn[:8]: print(f"  slicer: {l.strip()}")
    print(f"  {dst} (project file, opens in PrusaSlicer with the send button)\n  {bg} (sliced; `oneoff.py upload {a.slug}`)")


def printer() -> tuple[str, str]:
    """Printer host and the Keychain item holding its PrusaLink key, from the environment or prints/printer.json."""
    c = json.loads(PRINTER_CFG.read_text()) if PRINTER_CFG.exists() else {}
    host = os.environ.get("ONEOFF_PRINTER") or c.get("host")
    service = os.environ.get("ONEOFF_KEYCHAIN") or c.get("keychain_service")
    if not host or not service:
        raise SystemExit(f'{PRINTER_CFG}: needs {{"host": "...", "keychain_service": "..."}} (or ONEOFF_PRINTER / ONEOFF_KEYCHAIN)')
    return host, service


def prusalink(method: str, path: str, data: Path | None = None) -> tuple[int, str]:
    host, service = printer()
    k = subprocess.run(["security", "find-generic-password", "-s", service, "-w"], capture_output=True, text=True)
    if k.returncode != 0: raise SystemExit(f"Keychain item {service!r} not readable")
    key = k.stdout.strip()
    cmd = ["curl", "-s", "-m", "3600", "-w", "\n%{http_code}", "-H", "@-", "-X", method]
    if data: cmd += ["-H", "Content-Type: application/octet-stream", "-H", "Overwrite: ?1", "--data-binary", f"@{data}"]
    p = subprocess.run(cmd + [f"http://{host}{path}"], input=f"X-Api-Key: {key}\n", capture_output=True, text=True)   # key on stdin only
    body, _, code = p.stdout.rpartition("\n")
    return int(code or 0), body


def cmd_upload(a) -> None:
    d, proj = load(a.slug)
    stem = f"{a.slug}-v{int(proj.get('version', 1))}"
    files = sorted(d.glob(f"{stem}_*.bgcode"))
    if len(files) != 1: raise SystemExit(f"{d}: expected one {stem}_*.bgcode, found {len(files)} (run build)")
    code, _ = prusalink("PUT", f"/api/v1/files/usb/{files[0].name}", files[0])
    if code not in (201, 204): raise SystemExit(f"PUT {files[0].name}: HTTP {code or 'no answer'} (not stored)")
    print(f"PUT {files[0].name}: {code} (stored; not started)")
    code, body = prusalink("GET", "/api/v1/files/usb")
    if code == 200:
        older = [c["display_name"] for c in json.loads(body).get("children", [])
                 if c.get("display_name", "").startswith(a.slug) and c["display_name"] != files[0].name]
        if older: print("older files for this project still on the printer (delete only on Alex's word):\n  " + "\n  ".join(older))


def cmd_list(_a) -> None:
    for pj in sorted(PRINTS.glob("*/print.json")):
        proj = json.loads(pj.read_text()); bg = sorted(pj.parent.glob(f"{pj.parent.name}-v{proj.get('version', 1)}_*.bgcode"))
        print(f"{pj.parent.name:28s} v{proj.get('version', 1)}  {proj['material']:22s} {bg[-1].name if bg else '(not built)'}")
    other = sorted(q.name for q in PRINTS.iterdir() if q.is_dir() and not (q / "print.json").exists())
    if other: print("folders from before the generator (own build scripts): " + ", ".join(other))


def self_test() -> None:
    sections = load_bundle()
    base = {"material": "petg-sunlu-black", "pieces": []}
    for m, mat in MATERIALS.items():
        cfg, gate = build_config({**base, "material": m}, sections)
        assert all(cfg[k] == v for k, v in gate.items()), m
        assert cfg["skirts"] == "0" and cfg["fill_pattern"] == "gyroid" and cfg["seam_position"] == "nearest", m
        assert cfg["scarf_seam_placement"] == "contours" and cfg["z_offset"] == mat["z_offset"] and cfg["filament_settings_id"] == mat["filament"], m
        assert ("M106 P3 S160" in cfg["start_filament_gcode"]) == mat["flaps"], m
        assert cfg["inherits_cummulative"] == f';;"{BASE_PRINTER}"' and "inherits" not in cfg, m
        assert cfg["start_gcode"] == (asa_start_gcode() if mat.get("base") == "asa" else cold_start_gcode()), m
    asa = build_config({**base, "material": "asa-prusament", "perimeters": 3}, sections)[0]
    assert asa["perimeters"] == "3" and asa["fill_density"] == "40%" and asa["chamber_minimal_temperature"] == "48" and "M221 S95" in asa["start_gcode"]
    draft = build_config({**base, "preset": "0.28mm DRAFT @COREONE HF0.4"}, sections)[0]
    assert draft["layer_height"] == "0.28" and draft["print_settings_id"] == "0.28mm DRAFT @COREONE HF0.4" and draft["fill_pattern"] == "gyroid"
    cfg, gate = build_config({**base, "supports": "painted"}, sections)
    assert (cfg["support_material"], cfg["support_material_auto"], gate["support_material"]) == ("1", "0", "1")
    for bad in ({"material": "asa-prusament", "layer_height": 0.15}, {"preset": "0.20mm NOPE"}):
        try: build_config({**base, **bad}, sections)
        except SystemExit: pass
        else: raise AssertionError(f"accepted {bad}")
    cfg, gate = build_config(base, sections)
    assert cfg["external_perimeter_speed"] == "100" and cfg["filament_shrinkage_compensation_xy"] == "0%", cfg["external_perimeter_speed"]
    cfg, gate = build_config({**base, "supports": "organic-bed", "perimeters": 4,
                              "overrides": {"fill_pattern": {"value": "grid", "why": "test"}}}, sections)
    assert cfg["support_material_style"] == "organic" and gate["support_material"] == "1" and gate["fill_pattern"] == "grid" and cfg["perimeters"] == "4"
    for bad in ({"overrides": {"fill_pattern": {"value": "grid"}}}, {"overrides": {"no_such_key": {"value": "1", "why": "x"}}},
                {"material": "asa"}, {"supports": "snug"}):
        try: build_config({**base, **bad}, sections)
        except SystemExit: pass
        else: raise AssertionError(f"accepted {bad}")
    assert build_config({**base, "layer_height": 0.15}, sections)[0]["layer_height"] == "0.15"
    assert time_tag("5h 5m 28s") == "5h05m" and time_tag("23m 4s") == "23m" and time_tag("1d 2h 3m 4s") == "26h03m"
    tris = np.array([((0, 0, 1), (10, 0, 1), (0, 4, 3)), ((10, 0, 1), (10, 4, 3), (0, 4, 3))], dtype=float)      # a 10 x 4 ramp, z 1 to 3
    r3 = lambda box: tuple(round(float(v), 3) for v in box)
    with tempfile.TemporaryDirectory() as t:
        write_stl(tris, Path(t) / "c.stl")
        assert np.allclose(load_stl(Path(t) / "c.stl"), tris) and np.allclose(np.asarray(read_stl(Path(t) / "c.stl")).reshape(-1, 3, 3), tris)
        (Path(t) / "a.stl").write_text("solid a\nfacet normal 0 0 1\nouter loop\nvertex 0 0 1\nvertex 10 0 1\nvertex 0 4 3\nendloop\nendfacet\nendsolid a\n")
        assert np.allclose(load_stl(Path(t) / "a.stl"), tris[:1])
    one = layout([{"name": "c", "rotate": 90}], [tris])
    assert len(one) == 1 and r3(xy_box([one[0][2]])) == (123.0, 127.0, 105.0, 115.0) and round(float(one[0][2][..., 2].min()), 3) == 0
    assert r3(xy_box([layout([{"name": "c", "origin": [30, 40]}], [tris])[0][2]])) == (30.0, 40.0, 40.0, 44.0)
    up = orient(tris, {"name": "c", "rotate_x": 90})                 # y -> z: stands 4 tall on its long edge
    assert r3(xy_box([up])) == (0.0, 10.0, -3.0, -1.0) and round(float(up[..., 2].max()), 3) == 4.0
    mi = orient(tris, {"name": "c", "mirror": "x"})
    assert r3(xy_box([mi])) == (-10.0, 0.0, 0.0, 4.0) and r3(mi[0][0]) == (0.0, 4.0, 2.0)     # mirrored, winding reversed
    two = layout([{"name": "c", "copies": 2, "at": [[50, 50], [100, 60]]}], [tris])
    assert [n for _p, n, _m in two] == ["c 1", "c 2"] and r3(xy_box([two[1][2]])) == (95.0, 105.0, 58.0, 62.0)
    for bad in ([{"name": "a", "at": [5, 5]}, {"name": "b"}], [{"name": "a", "copies": 2, "at": [5, 5]}], [{"name": "a", "mirror": "q"}]):
        try: layout(bad, [tris] * len(bad))
        except SystemExit: pass
        else: raise AssertionError(f"accepted {bad}")
    assert change_xml([1.6, 1.2]).count('gcode="M600"') == 2 and change_xml([1.6, 1.2]).index("1.20") < change_xml([1.6, 1.2]).index("1.60")
    box = lambda w, h: np.array([((0, 0, 0), (w, 0, 0), (w, h, 0)), ((0, 0, 0), (w, h, 0), (0, h, 0)),
                                 ((0, 0, 5), (w, h, 5), (w, 0, 5)), ((0, 0, 5), (0, h, 5), (w, h, 5))], dtype=float)
    arr = layout([{"name": "big", "copies": 3}, {"name": "small", "copies": 2}], [box(60, 40), box(20, 20)])
    x0, x1, y0, y1 = xy_box([m for _p, _n, m in arr]); g = min_gap([as_part(n, m) for _p, n, m in arr])
    assert len(arr) == 5 and g and g[0] >= GAP - 0.6, g
    assert x0 >= EDGE_LADDER[0] - 0.6 and y0 >= EDGE_LADDER[0] - 0.6 and abs((x0 + x1) / 2 - BED[0] / 2) < 0.01 and abs((y0 + y1) / 2 - BED[1] / 2) < 0.01
    tight = layout([{"name": "wide", "copies": 2}], [box(215, 92.2)])         # 2 x 92.2 + 6 = 190.4: over the 190 mm left at 15 mm a side
    tg = min_gap([as_part(n, m) for _p, n, m in tight]); tx0, _tx1, ty0, _ty1 = xy_box([m for _p, _n, m in tight])
    assert tg and GAP_LADDER[-1] - 0.6 <= tg[0] < GAP - 0.1 and min(tx0, ty0) >= EDGE_LADDER[-1] - 0.6, (tg, tx0, ty0)
    near = min_gap([as_part("a", box(60, 40)), as_part("b", box(60, 40) + (62.5, 0, 0))])
    assert near and abs(near[0] - 2.5) < 0.01, near
    assert extents(";LAYER_CHANGE\nG1 X10 Y20 E1\nG1 X5 Y30 F100\nG1 X40 Y25 E.5\n") == (10.0, 40.0, 20.0, 25.0)
    assert extents("G1 X999 Y999 E1\n;LAYER_CHANGE\nG1 X-1.5 Y20 E1\nG3 X60 Y-2 I1.2 J-.4 E.5\n") == (-1.5, 60.0, -2.0, 20.0)
    assert log_line("# t\n\n## Log\n- 2026-01-01 v1: a\n- 2026-01-02 v2: b\n", "2026-01-02 v2: c") == "# t\n\n## Log\n- 2026-01-01 v1: a\n- 2026-01-02 v2: c\n"
    for bad in ({"layer_height": 0.33},):
        try: build_config({**base, **bad}, sections)
        except SystemExit: pass
        else: raise AssertionError(f"accepted {bad}")
    print(f"self-test passed: {len(MATERIALS)} materials, rule keys, overrides, presets, orientation, copies, arranging, gaps, naming")


def main() -> None:
    ap = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    n = sub.add_parser("new"); n.add_argument("slug"); n.add_argument("--material", default="petg-sunlu-black")
    n.add_argument("--title"); n.add_argument("--scad", action="store_true")
    b = sub.add_parser("build"); b.add_argument("slug"); b.add_argument("--bump", action="store_true", help="next version number first")
    u = sub.add_parser("upload"); u.add_argument("slug")
    sub.add_parser("list")
    a = ap.parse_args()
    if a.self_test: return self_test()
    if not a.cmd: ap.error("need a command")
    {"new": cmd_new, "build": cmd_build, "upload": cmd_upload, "list": cmd_list}[a.cmd](a)


if __name__ == "__main__":
    main()
