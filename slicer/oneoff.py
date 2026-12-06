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
  title, material (see MATERIALS), layer_height (0.20; 0.15 for visible curves), perimeters,
  fill_density, brim_width, supports ("none" | "organic-bed"), version,
  overrides: {"key": {"value": "...", "why": "..."}}   every departure from the rules names its reason
  pieces: [{"name": "...", "file": "x.stl" | "scad": "x.scad", "defines": {"K": 1},
            "at": [x, y] (bed position of the piece's centre; default bed centre) | "origin": [x, y]
            (bed position of the model origin, for hand-nested layouts), "rotate": degrees about Z}]

usage: oneoff.py new SLUG [--material petg-sunlu-black] [--title "..."] [--scad]
       oneoff.py build SLUG [--bump]
       oneoff.py upload SLUG
       oneoff.py list | --self-test
"""
from __future__ import annotations

import argparse
import datetime
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_config import BASE_PRINTER, FLAPS_OFF, FLAPS_ON, _append_gcode, cold_start_gcode  # noqa: E402
from build_plates import PRUSA, inject_3mf, read_footer, run, write_transformed_stl  # noqa: E402
from geom import bbox, read_stl  # noqa: E402
from resolve_preset import load_bundle, resolve  # noqa: E402

PRINTS = ROOT / "prints"
BED = (250.0, 220.0)
EDGE_WARN = 10.0          # mm from a bed edge below which the build warns (parts over the edge fail)
PRINTER_CFG = PRINTS / "printer.json"   # git-ignored: {"host": ..., "keychain_service": ...}; never in this public repo
SLUG_RE = r"[a-z0-9][a-z0-9-]*"

# material -> filament preset, sheet, Z offset on that sheet with the cold-probe start, shrinkage
# (None = the preset's), AFS flap lines. Add a row only after a print on that sheet (ONEOFF.md § Materials).
MATERIALS = {
    "petg-sunlu-black": dict(filament="Sunlu PETG @COREONE HF0.4", sheet="textured", z_offset="0.05",
                             shrink="0%", flaps=True),          # shrink measured 0 on the 150 mm gauge, 12-03
    "petg-prusament-orange": dict(filament="Prusament PETG @COREONE HF0.4", sheet="textured", z_offset="0.05",
                                  shrink=None, flaps=True),     # shrinkage unmeasured: preset figure kept
    "pla-elegoo": dict(filament="Elegoo PLA @COREONE HF0.4", sheet="satin", z_offset="0.05", shrink=None, flaps=True),
}
# easy-release supports for PETG (12-05, the INBXX hinge rails): trees from the bed only, looser interface
SUPPORTS = {
    "none": {"support_material": "0", "support_material_auto": "0"},
    "organic-bed": {"support_material": "1", "support_material_auto": "1", "support_material_style": "organic",
                    "support_material_buildplate_only": "1", "support_material_contact_distance": "0.25",
                    "support_material_interface_layers": "2", "support_material_interface_spacing": "0.4",
                    "support_material_xy_spacing": "100%"},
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
        raise SystemExit(f"material {proj['material']!r}: not one of {', '.join(MATERIALS)} (ASA goes through the plate pipeline)")
    mat = MATERIALS[proj["material"]]
    sections = sections or load_bundle()
    pname = print_preset(float(proj.get("layer_height", 0.20)))
    try: stock = resolve(sections, "print", pname)
    except (KeyError, SystemExit, ValueError) as e: raise SystemExit(f"layer_height {proj.get('layer_height')}: no stock preset {pname!r} ({e})")
    fil = resolve(sections, "filament", mat["filament"])
    cfg: dict[str, str] = {}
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


def place(src: Path, dst: Path, piece: dict, single: bool) -> tuple[float, float, float, float]:
    """Write the piece at its bed position, resting on z = 0. Returns its XY extents."""
    rot = float(piece.get("rotate", 0))
    tmp = dst.with_suffix(".rot.stl")
    write_transformed_stl(src, tmp, rot, 0, 0, 0)
    x0, y0, z0, x1, y1, _z1 = bbox(read_stl(tmp))
    if "origin" in piece: tx, ty = piece["origin"]
    else:
        cx, cy = piece.get("at") or (BED[0] / 2, BED[1] / 2)
        if "at" not in piece and not single: raise SystemExit(f"piece {piece['name']}: several pieces need \"at\" or \"origin\" (the CLI cannot arrange)")
        tx, ty = cx - (x0 + x1) / 2, cy - (y0 + y1) / 2
    write_transformed_stl(tmp, dst, 0, tx, ty, -z0); tmp.unlink()
    return x0 + tx, x1 + tx, y0 + ty, y1 + ty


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
        inputs, names = [], {}
        for n, piece in enumerate(proj["pieces"], 1):
            if "scad" in piece:
                src = d / (Path(piece["scad"]).stem + re.sub(r"[^A-Za-z0-9.-]+", "_", "".join(f"-{k}{val}" for k, val in piece.get("defines", {}).items())) + ".stl")
                defs = [x for k, val in piece.get("defines", {}).items() for x in ("-D", f"{k}={json.dumps(val)}")]
                run([openscad(), "-o", str(src), *defs, str(d / piece["scad"])])
            else: src = d / piece["file"]
            out = tmp / f"{n:02d}_{re.sub(r'[^A-Za-z0-9]+', '_', piece['name'])}.stl"
            x0, x1, y0, y1 = place(src, out, piece, len(proj["pieces"]) == 1)
            print(f"  {piece['name']:28s} X {x0:6.1f}-{x1:6.1f}  Y {y0:6.1f}-{y1:6.1f}")
            inputs.append(str(out)); names[out.name] = piece["name"]
        dst = d / f"{a.slug}.3mf"
        run([PRUSA, "--load", str(ini), "--merge", "--dont-arrange", "--export-3mf", "-o", str(dst), *inputs])
        inject_3mf(dst, ini, {}, names)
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
        # everything the slicer says besides its progress lines is a warning (wording varies: floating, loose, conflict ...)
        warn = [l for l in (p.stdout + p.stderr).splitlines() if l.strip() and not re.match(r"\d+ => |Slicing result exported", l)]
        if bad: raise SystemExit("GATE FAILED\n  " + "\n  ".join(bad))
        tag = time_tag(raw); bg = d / f"{stem}_{tag}.bgcode"; new = tmp / "p.bgcode"
        run([PRUSA, "--dont-arrange", "--binary-gcode=1", "--export-gcode", "-o", str(new), str(dst)])
        for old in d.glob(f"{stem}_*.*gcode"): old.unlink()          # same version rebuilt: one current file
        shutil.move(str(new), bg)
    line = (f"{datetime.date.today().isoformat()} v{v}: {raw}, {grams:.1f} g, {proj['material']}, layer {foot.get('layer_height')}, "
            f"{foot.get('perimeters')} perimeters, {foot.get('fill_pattern')} {foot.get('fill_density')}, supports {proj.get('supports', 'none')}, "
            f"nearest edge {margin:.1f} mm, {len(warn)} slicer warning line(s)")
    readme = d / "README.md"
    if readme.exists(): readme.write_text(log_line(readme.read_text(), line))
    print(f"gate passed ({len(gate) + 3} rule checks). {line}")
    print(f"  sheet: {MATERIALS[proj['material']]['sheet']}")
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
    for m in MATERIALS:
        cfg, gate = build_config({**base, "material": m}, sections)
        assert all(cfg[k] == v for k, v in gate.items()), m
        assert cfg["skirts"] == "0" and cfg["fill_pattern"] == "gyroid" and cfg["seam_position"] == "nearest", m
        assert "M106 P3 S160" in cfg["start_filament_gcode"] and "M106 P3 R" in cfg["end_filament_gcode"], m
        assert cfg["inherits_cummulative"] == f';;"{BASE_PRINTER}"' and "inherits" not in cfg, m
        assert cfg["start_gcode"] == cold_start_gcode(), m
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
    with tempfile.TemporaryDirectory() as t:
        import struct
        src = Path(t) / "c.stl"; tris = [((0, 0, 1), (10, 0, 1), (0, 4, 3)), ((10, 0, 1), (10, 4, 3), (0, 4, 3))]
        src.write_bytes(b"\0" * 80 + struct.pack("<I", len(tris)) + b"".join(struct.pack("<12fH", 0, 0, 0, *[c for v in tr for c in v], 0) for tr in tris))
        x0, x1, y0, y1 = place(src, Path(t) / "o.stl", {"name": "c", "rotate": 90}, True)
        assert (round(x0, 3), round(x1, 3), round(y0, 3), round(y1, 3)) == (123.0, 127.0, 105.0, 115.0), (x0, x1, y0, y1)
        assert round(bbox(read_stl(Path(t) / "o.stl"))[2], 3) == 0
        x0, x1, y0, y1 = place(src, Path(t) / "o.stl", {"name": "c", "origin": [30, 40]}, False)
        assert (round(x0, 3), round(y1, 3)) == (30.0, 44.0)
        try: place(src, Path(t) / "o.stl", {"name": "c"}, False)
        except SystemExit: pass
        else: raise AssertionError("several pieces without a position accepted")
    assert extents(";LAYER_CHANGE\nG1 X10 Y20 E1\nG1 X5 Y30 F100\nG1 X40 Y25 E.5\n") == (10.0, 40.0, 20.0, 25.0)
    assert extents("G1 X999 Y999 E1\n;LAYER_CHANGE\nG1 X-1.5 Y20 E1\nG3 X60 Y-2 I1.2 J-.4 E.5\n") == (-1.5, 60.0, -2.0, 20.0)
    assert log_line("# t\n\n## Log\n- 2026-01-01 v1: a\n- 2026-01-02 v2: b\n", "2026-01-02 v2: c") == "# t\n\n## Log\n- 2026-01-01 v1: a\n- 2026-01-02 v2: c\n"
    for bad in ({"layer_height": 0.33},):
        try: build_config({**base, **bad}, sections)
        except SystemExit: pass
        else: raise AssertionError(f"accepted {bad}")
    print(f"self-test passed: {len(MATERIALS)} materials, rule keys, overrides, placement, naming")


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
