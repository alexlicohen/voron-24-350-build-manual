#!/usr/bin/env python3
"""Build one PrusaSlicer project per plate, slice it, and record the numbers.

For each plate in `plates.py` (the ASA run's and B11's bay-ducting plates):
  1. arrange the parts on the 250 x 220 bed (see geom.py - the CLI cannot),
  2. write the arranged meshes and merge them into `slicer/plates/<id>.3mf`,
  3. inject the print/filament/printer config and the per-object brim widths
     into that 3MF, so the committed file is self-sufficient,
  4. slice it with **no** `--load`, proving the 3MF carries its own config,
  5. read the time and grams out of the G-code footer,
  6. draw the plate preview into docs/manual/assets/plates/<id>.png,
  7. write slicer/estimates.csv.

    python3 slicer/build_plates.py --from-3mf B07-P2 B10-P1
                                                  # NO packing: re-slice the committed 3MFs as
                                                  # they are (edited in the GUI or not), refresh
                                                  # their estimates.csv rows (every other row is
                                                  # kept), redraw the diagrams, audit the layout
    python3 slicer/build_plates.py --from-3mf     # the same for every plate (slow, safe)
    python3 slicer/build_plates.py --repack B07-P2
                                                  # pack the plate again from plates.py and
                                                  # REWRITE its 3MF: any hand arrangement is lost
    python3 slicer/build_plates.py --repack --all # every plate except plates.AS_PRINTED
    python3 slicer/build_plates.py --repack --nest B11-P4
                                                  # pack with slicer/nest.py instead
    python3 slicer/build_plates.py --repack --packer=geom --out /tmp/x B01-P1
                                                  # bounding-box packer; 3MF, PNG and CSV under
                                                  # /tmp/x instead of the committed trees

A mode is required: `--from-3mf` or `--repack`. An unknown flag, an unknown plate id, no
mode, or `--repack` with neither plate ids nor `--all` is an error and touches nothing
(until 2026-11-09 a bare run, or `--help`, re-packed every plate).

`--from-3mf` is the normal mode once the plates exist: the committed 3MF is the source of
truth for the arrangement, so a plate re-arranged in PrusaSlicer and saved keeps its numbers
honest by running this, never by re-packing. It ends with slicer/audit_plates.py on the same
plates and exits 1 if one breaks the edge, gap or brim rule. `--repack` rewrites the 3MFs
from `plates.py`; it refuses a plate in plates.AS_PRINTED (already printed from the committed
file) unless `--out` sends the result elsewhere. The default packer is tools/platearrange
(outlines, any Z rotation, centred, 6 mm gaps; needs numpy).

Step 6, the diagram, is scripts/render_plate_bins.py (outlines read back from the 3MF, every
part numbered and coloured by its sorting bin); it runs after the CSV is written.
Needs Pillow for the diagrams (`pip install -r slicer/requirements.txt`).
"""
from __future__ import annotations

import argparse
import csv
import math
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from geom import BED_X, BED_Y, Piece, bbox, convex_hull, pack, read_stl
from plates import (AS_PRINTED, EDGE_EXEMPT, INI as INI_FILE, MODEL_ESTIMATE, OBJECT_SETTINGS,
                    PETG_COLOURS, PLATE_CONFIG, PLATES, brim_for, check_orient, footprint_of,
                    local_path, orient_of, run_of)
from threemf import read_plate

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
STL = ROOT / "stl"
OUT_3MF = ROOT / "plates"
OUT_PNG = REPO / "docs" / "manual" / "assets" / "plates"
ESTIMATES = ROOT / "estimates.csv"
RENDERER = REPO / "scripts" / "render_plate_bins.py"
PRUSA = "/Applications/PrusaSlicer.app/Contents/MacOS/PrusaSlicer"  # 2.9.8 (Alex 2026-12-23; the committed plates were sliced on 2.9.7)
INI = {colour: ROOT / name for colour, name in INI_FILE.items()}   # plates.INI owns the mapping

# "geom" packs bounding boxes (geom.py), "nest" packs the real outlines (nest.py) and
# fits appreciably more on a plate, "platearrange" packs outlines at any Z rotation toward
# the bed centre (tools/platearrange, needs numpy). `--nest` / `--packer=NAME` set it for one
# run; this one line is the permanent switch. The outline packers replace build()'s
# bounding-box overlap assertion with a stricter outline check of their own, so that
# assertion runs for "geom" only.
PACKER = "platearrange"   # every committed plate since 2026-10-24; was "geom" (3 mm gaps) until 2026-11-09
PACKERS = ("geom", "nest", "platearrange")
PA_LARGE_CENTRE = 1.0         # platearrange: the largest parts go in the middle of the bed
PA_GAP = 6.0                  # platearrange: mm between brims (PrusaSlicer's default) ...
PA_GAP_LADDER = ()             # no relaxation (Alex 2026-11-06): a plate that does not fit at PA_GAP splits; was (5.0, 4.0, 3.0)

_hull_cache: dict[str, tuple[list[tuple[float, float]], tuple]] = {}


def hull_and_bbox(rel: str):
    if rel not in _hull_cache:
        tris = read_stl(STL / rel)
        _hull_cache[rel] = (convex_hull([(v[0], v[1]) for t in tris for v in t]),
                            bbox(tris))
    return _hull_cache[rel]


# plates.ORIENT modes -> the rotation taking a vertex from the source frame to the print frame.
# All proper rotations (det +1), so triangle winding and outward normals survive.
_ORIENT = {
    "flip": lambda x, y, z: (x, -y, -z),     # 180 deg about X
    "ec": lambda x, y, z: (z, y, -x),        # +90 deg about Y
    "side": lambda x, y, z: (x, z, -y),      # -90 deg about X
}
ORIENTED = ".oriented"   # under slicer/stl/, gitignored; derived, never hand-edited


def _write_oriented(src: Path, dst: Path, mode: str) -> None:
    f = _ORIENT[mode]
    tris = [tuple(f(*v) for v in t) for t in read_stl(src)]
    out = bytearray(b"\0" * 80)
    out += struct.pack("<I", len(tris))
    pack_tri = struct.Struct("<12fH").pack
    for t in tris:
        out += pack_tri(0.0, 0.0, 0.0, *t[0], *t[1], *t[2], 0)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(bytes(out))


def source_stl(repo: str, path: str) -> str:
    """Local path for one source. The two Nevermore cartridges ship as 3MF;
    fetch_stls.py leaves them as-is and we slice from a converted STL. A file named in
    plates.ORIENT (B11's MSS pieces, drawn base-up; a 3MF by its own name, applied to the
    converted STL; B12's camera body and tube holder by path) is sliced from a rotated copy
    under slicer/stl/.oriented/, rewritten whenever the source is newer."""
    rel = local_path(repo, path)
    if rel.endswith(".3mf"):
        stl = rel[:-4] + ".stl"
        if not (STL / stl).exists():
            run([PRUSA, "--export-stl", "-o", str(STL / stl), str(STL / rel)])
        rel = stl
    mode = orient_of(path)
    if mode:
        out = f"{ORIENTED}/{rel}"
        src, dst = STL / rel, STL / out
        if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
            _write_oriented(src, dst, mode)
        return out
    return rel


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"command failed ({p.returncode}): {' '.join(cmd)}\n"
                           f"{p.stdout[-2000:]}\n{p.stderr[-2000:]}")
    return p


def _ini_value(ini: Path, key: str, default: float) -> float:
    for raw in ini.read_text().splitlines():
        k, _, v = raw.partition("=")
        if k.strip() == key:
            try:
                return float(v.strip().rstrip("%"))
            except ValueError:
                break
    return default


def platearrange_pack(pieces: list[Piece], ini: Path,
                      bed: tuple[float, float] = (BED_X, BED_Y),
                      edge_exempt: bool = False) -> tuple[bool, list[str]]:
    """geom.pack's contract on tools/platearrange: set each piece's `rot` and `x`, `y` (its
    rotated mesh bbox corner, brim excluded) or return (False, [what did not fit]).

    Brim reach = brim width + the ini's brim_separation (what PrusaSlicer prints); the bed
    edge margin is geom.EDGE_MARGIN, geom.BIG_EDGE_MARGIN for a part whose footprint's
    longest side is at least geom.BIG_PART_MM; the gap is PA_GAP, relaxed down
    PA_GAP_LADDER only if the plate does not fit, and the relaxation is reported on stderr.
    `edge_exempt` (a plate in plates.EDGE_EXEMPT) drops the edge margin to 0, so the part and
    its brim only have to stay on the bed; large_centre still puts the biggest part mid-bed.
    """
    import numpy as np
    sys.path.insert(0, str(REPO / "tools" / "platearrange"))
    from geom import BIG_EDGE_MARGIN, BIG_PART_MM, EDGE_MARGIN
    from platearrange import Item, NoFit, arrange_detailed

    sep = _ini_value(ini, "brim_separation", 0.0)
    first_layer = _ini_value(ini, "first_layer_height", 0.2)
    meshes: dict[str, np.ndarray] = {}
    items = []
    for i, p in enumerate(pieces):
        if p.key not in meshes:
            meshes[p.key] = np.asarray(read_stl(STL / p.key), dtype=np.float64).reshape(-1, 3)
        v = meshes[p.key]
        big = float(np.ptp(v[:, :2], axis=0).max()) >= BIG_PART_MM
        items.append(Item(i, v, np.arange(len(v)).reshape(-1, 3),
                          brim=(p.brim + sep) if p.brim > 0 else 0.0, key=p.key,
                          edge_margin=BIG_EDGE_MARGIN if big and not edge_exempt else None))
    edge_margin = 0.0 if edge_exempt else EDGE_MARGIN
    res = None
    for gap in (PA_GAP,) + tuple(g for g in PA_GAP_LADDER if g < PA_GAP):
        try:
            res = arrange_detailed(items, bed=bed, gap=gap, edge_margin=edge_margin,
                                   first_layer=first_layer, large_centre=PA_LARGE_CENTRE)
        except NoFit as e:
            return False, [f"{pieces[e.item_id].name}: {e}"]
        if res.beds == 1:
            if gap != PA_GAP:
                print(f"platearrange: relaxed the gap to {gap:g} mm - the plate does not fit "
                      f"at {PA_GAP:g} mm", file=sys.stderr)
            break
    if res is None or res.beds != 1:
        return False, [p.name for p, pl in zip(pieces, res.placements) if pl.bed != 0]
    for p, pl in zip(pieces, res.placements):
        xy = pl.apply(meshes[p.key][:, :2])
        p.rot = pl.rot_deg
        p.x, p.y = float(xy[:, 0].min()), float(xy[:, 1].min())
    return True, []


# ------------------------------------------------------------- mesh writing

def write_transformed_stl(src: Path, dst: Path, rot_deg: float,
                          tx: float, ty: float, tz: float) -> None:
    """Rotate about Z, translate, write a binary STL."""
    tris = read_stl(src)
    r = math.radians(rot_deg)
    c, s = math.cos(r), math.sin(r)
    out = bytearray(b"\0" * 80)
    out += struct.pack("<I", len(tris))
    pack_tri = struct.Struct("<12fH").pack
    for t in tris:
        v = []
        for x, y, z in t:
            v += [x * c - y * s + tx, x * s + y * c + ty, z + tz]
        out += pack_tri(0.0, 0.0, 0.0, *v, 0)
    dst.write_bytes(bytes(out))


# ------------------------------------------------------------ 3MF surgery

def config_lines(ini: Path) -> list[str]:
    """The `--load` ini as the `; key = value` lines a 3MF config member holds."""
    lines = []
    for raw in ini.read_text().splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#") or "=" not in raw:
            continue
        lines.append("; " + raw)
    return lines


def inject_3mf(path: Path, ini: Path, per_object: dict[str, dict[str, str]],
               names: dict[str, str]) -> None:
    """Add Metadata/Slic3r_PE.config, per-object settings and clean object
    names to a 3MF exported by the CLI.

    The CLI's `--export-3mf` writes model geometry only - no
    `Metadata/Slic3r_PE.config` - so a project file straight from the CLI opens
    with whatever presets the reader happens to have selected. Injecting the
    config is what makes the committed 3MF the artefact R6 P1 asks for.

    `per_object` / `names` are keyed by the temp STL basename, which PrusaSlicer
    records as each object's `source_file`.
    """
    with zipfile.ZipFile(path) as z:
        members = {n: z.read(n) for n in z.namelist()}

    cfg = members.get("Metadata/Slic3r_PE_model.config", b"").decode("utf-8")
    blocks = cfg.split("<object ")
    rebuilt = [blocks[0]]
    for blk in blocks[1:]:
        m = re.search(r'key="source_file" value="([^"]+)"', blk)
        src = Path(m.group(1)).name if m else ""
        extra = ""
        if src in names:
            blk = re.sub(r'(<metadata type="object" key="name" value=")[^"]*(")',
                         lambda mo: mo.group(1) + names[src] + mo.group(2), blk, count=1)
        for k, v in per_object.get(src, {}).items():
            extra += f'  <metadata type="object" key="{k}" value="{v}"/>\n'
        if extra:
            blk = blk.replace("\n", "\n" + extra, 1)
        rebuilt.append(blk)
    members["Metadata/Slic3r_PE_model.config"] = "<object ".join(rebuilt).encode("utf-8")

    header = ("; generated by slicer/build_plates.py from "
              f"{ini.name} (PrusaSlicer 2.9.7 system presets + this build's overrides)")
    members["Metadata/Slic3r_PE.config"] = (
        "\n".join([header] + config_lines(ini)) + "\n").encode("utf-8")

    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, data in members.items():
            z.writestr(name, data)


# ---------------------------------------------------------------- G-code

FOOTER = {
    "time": re.compile(r"^; estimated printing time \(normal mode\) = (.+)$", re.M),
    "used_g": re.compile(r"^; filament used \[g\] = ([\d.]+)$", re.M),
    "total_g": re.compile(r"^; total filament used \[g\] = ([\d.]+)$", re.M),
}


def parse_time(text: str) -> float:
    h = re.search(r"(\d+)h", text)
    m = re.search(r"(\d+)m", text)
    s = re.search(r"(\d+)s", text)
    d = re.search(r"(\d+)d", text)
    total = 0.0
    if d:
        total += int(d.group(1)) * 24
    if h:
        total += int(h.group(1))
    if m:
        total += int(m.group(1)) / 60
    if s:
        total += int(s.group(1)) / 3600
    return total


def read_footer(gcode: Path) -> tuple[float, float, str, dict[str, str]]:
    text = gcode.read_text(errors="replace")
    t = FOOTER["time"].search(text)
    g = FOOTER["total_g"].search(text) or FOOTER["used_g"].search(text)
    if not t or not g:
        raise RuntimeError(f"no time/filament footer in {gcode}")
    cfg = dict(re.findall(r"^; ([a-z_0-9]+) = (.*)$", text, re.M))
    return parse_time(t.group(1)), float(g.group(1)), t.group(1), cfg


REQUIRED_CFG = (("perimeters", "4"), ("bottom_solid_layers", "5"),
                ("fill_density", "40%"), ("xy_size_compensation", "0"),
                ("filament_shrinkage_compensation_xy", "0%"),
                ("filament_shrinkage_compensation_z", "0%"),
                ("seam_position", "nearest"), ("scarf_seam_placement", "contours"),
                ("brim_separation", "0.3"), ("support_material", "0"))
# B11 (bay-ducts-petg.ini): the brief's duct settings, and the AFS flap lift in the filament G-code.
REQUIRED_CFG_PETG = (("perimeters", "3"), ("top_solid_layers", "4"),
                     ("bottom_solid_layers", "4"), ("fill_density", "20%"),
                     ("fill_pattern", "gyroid"), ("layer_height", "0.2"),
                     ("seam_position", "nearest"), ("scarf_seam_placement", "contours"),
                     ("first_layer_speed", "25"), ("extrusion_multiplier", "1"),
                     ("avoid_crossing_perimeters", "1"),
                     ("support_material", "0"), ("filament_type", "PETG"))
# voron-petg-black.ini (B12-P1 2026-11-21/22, no plate since): ordinary PETG with the ASA plates'
# walls, shells and infill.
REQUIRED_CFG_PETG_BLACK = (("perimeters", "4"), ("top_solid_layers", "5"),
                           ("bottom_solid_layers", "5"), ("fill_density", "40%"),
                           ("fill_pattern", "gyroid"), ("layer_height", "0.2"),
                           ("support_material", "0"), ("filament_type", "PETG"),
                           ("temperature", "255"))
REQUIRED = {"petg": REQUIRED_CFG_PETG, "petgblack": REQUIRED_CFG_PETG_BLACK}


def slice_project(plate_id: str, project: Path, tmp: Path) -> tuple[float, float, str]:
    """Slice a 3MF with **no** `--load` (proving it carries its own config), check the
    overrides took, return (hours, grams, raw time string)."""
    gcode = tmp / f"{plate_id}.gcode"
    run([PRUSA, "--dont-arrange", "--binary-gcode=0",
         "--export-gcode", "-o", str(gcode), str(project)])
    hours, grams, raw_time, cfg = read_footer(gcode)
    colour = PLATES[plate_id]["colour"]
    if colour in PETG_COLOURS:
        text = gcode.read_text(errors="replace")
        for code in ("M106 P3 S160", "M106 P3 R"):
            if code not in text:
                raise SystemExit(f"{plate_id}: `{code}` is not in the G-code - the filament "
                                 f"start/end G-code of {INI[colour].name} did not take")
    for key, want in REQUIRED.get(colour, REQUIRED_CFG):
        if cfg.get(key) != want:
            raise SystemExit(f"{plate_id}: sliced with {key} = {cfg.get(key)!r}, "
                             f"expected {want!r} - the 3MF config did not take")
    for key, want in PLATE_CONFIG.get(plate_id, {}).items():
        if cfg.get(key) != want:
            raise SystemExit(f"{plate_id}: sliced with {key} = {cfg.get(key)!r}, plates.PLATE_CONFIG "
                             f"says {want!r} - run `python3 slicer/sync_start_gcode.py --key {key} "
                             f"{plate_id}` (a GUI re-save keeps the key; a 3MF from before the "
                             "ruling does not have it)")
    return hours, grams, raw_time


def build_from_3mf(plate_id: str) -> dict:
    """Re-slice the committed project as it is: no packing, no rewriting."""
    spec = PLATES[plate_id]
    dst = OUT_3MF / f"{plate_id}.3mf"
    if not dst.exists():
        raise SystemExit(f"{plate_id}: {dst} does not exist - run without --from-3mf to create it")
    plate = read_plate(dst)
    tmp = Path(tempfile.mkdtemp(prefix=f"plate-{plate_id}-"))
    try:
        hours, grams, raw_time = slice_project(plate_id, dst, tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    brims = sorted({o.brim for o in plate.objects if o.brim > 0})
    prev_h, prev_g = MODEL_ESTIMATE.get(plate_id, (None, None))
    return dict(plate=plate_id, batch=spec["batch"], colour=spec["colour"],
                parts=len(plate.objects), hours=hours, grams=grams,
                raw_time=raw_time, prev_hours=prev_h, prev_grams=prev_g,
                d_hours=_delta(hours, prev_h), d_grams=_delta(grams, prev_g),
                brim=(max(brims) if brims else 0.0),
                size_kb=round(dst.stat().st_size / 1024))


def _delta(now: float, prev: float | None) -> float | None:
    return None if prev is None else now - prev


# ----------------------------------------------------------------- driver

def expected_brims(plate_id: str) -> dict[str, float]:
    """STL basename -> the brim width build() gives that part on this plate."""
    spec = PLATES[plate_id]
    out: dict[str, float] = {}
    for repo, path, _qty in spec["parts"]:
        _hull, bb = hull_and_bbox(source_stl(repo, path))
        out[Path(path).name] = brim_for(path, footprint_of(bb), spec["colour"])
    return out


def build(plate_id: str) -> dict:
    spec = PLATES[plate_id]
    colour = spec["colour"]
    ini = INI[colour]

    pieces: list[Piece] = []
    for repo, path, qty in spec["parts"]:
        rel = source_stl(repo, path)
        hull, bb = hull_and_bbox(rel)
        base = Path(path).name
        for i in range(qty):
            nm = base if qty == 1 else f"{base}#{i + 1}"
            pieces.append(Piece(rel, nm, hull, brim_for(path, footprint_of(bb), colour), bb[2]))
            pieces[-1].settings = OBJECT_SETTINGS.get((repo, path), {})

    packer = pack
    if PACKER == "nest":
        from nest import pack as packer  # noqa: F811
    elif PACKER == "platearrange":
        packer = lambda ps: platearrange_pack(ps, ini, edge_exempt=plate_id in EDGE_EXEMPT)  # noqa: E731
    fits, overflow = packer(pieces)
    if not fits:
        raise SystemExit(
            f"PLATE {plate_id} DOES NOT FIT on {BED_X:.0f} x {BED_Y:.0f} mm.\n"
            "  overflowing parts:\n    " + "\n    ".join(overflow) +
            "\n  Nothing was written for this plate. Re-pack the plate in the plan "
            "(docs/voron-print-plan.md §3) rather than scaling anything down.")

    # belt-and-braces: geom.pack works on bounding boxes, so an overlap is a bug there.
    # nest.pack and platearrange interleave them deliberately and check the outlines.
    if PACKER == "geom":
        for i, a in enumerate(pieces):
            ax0, ay0 = a.x, a.y
            aw, ah = a.size()
            for b in pieces[i + 1:]:
                bw, bh = b.size()
                if (ax0 < b.x + bw and b.x < ax0 + aw
                        and ay0 < b.y + bh and b.y < ay0 + ah):
                    raise SystemExit(f"{plate_id}: {a.name} overlaps {b.name}")

    tmp = Path(tempfile.mkdtemp(prefix=f"plate-{plate_id}-"))
    try:
        inputs: list[str] = []
        per_object: dict[str, dict[str, str]] = {}
        names: dict[str, str] = {}
        for n, p in enumerate(pieces, 1):
            stem = f"{n:02d}_{Path(p.name.split('#')[0]).stem}"
            fn = f"{stem}.stl"
            x0, y0, _, _ = p.extent()
            _, _, zmin, _, _, _ = hull_and_bbox(p.key)[1]
            write_transformed_stl(STL / p.key, tmp / fn, p.rot,
                                  p.x - x0, p.y - y0, -zmin)
            inputs.append(str(tmp / fn))
            names[fn] = p.name
            if p.settings:
                per_object[fn] = dict(p.settings)
            if p.brim:
                per_object.setdefault(fn, {}).update(brim_width=f"{p.brim:g}",
                                                     brim_type="outer_only")

        OUT_3MF.mkdir(parents=True, exist_ok=True)
        dst = OUT_3MF / f"{plate_id}.3mf"
        run([PRUSA, "--load", str(ini), "--merge", "--dont-arrange",
             "--export-3mf", "-o", str(dst), *inputs])
        inject_3mf(dst, ini, per_object, names)
        for key, value in PLATE_CONFIG.get(plate_id, {}).items():
            from sync_start_gcode import patch
            patch(dst, key, value, check=False)

        # deliberately no --load: this proves the committed 3MF is self-sufficient
        hours, grams, raw_time = slice_project(plate_id, dst, tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    brims = sorted({p.brim for p in pieces if p.brim})
    prev_h, prev_g = MODEL_ESTIMATE.get(plate_id, (None, None))
    return dict(plate=plate_id, batch=spec["batch"], colour=colour,
                parts=len(pieces), hours=hours, grams=grams,
                raw_time=raw_time, prev_hours=prev_h, prev_grams=prev_g,
                d_hours=_delta(hours, prev_h), d_grams=_delta(grams, prev_g),
                brim=(max(brims) if brims else 0.0),
                size_kb=round(dst.stat().st_size / 1024))


CSV_HEADER = ["plate", "batch", "colour", "parts", "raw_time", "hours", "grams",
              "prev_model_hours", "prev_model_grams",
              "delta_hours", "delta_grams", "brim_mm", "size_kb"]
# One total row per run, after the plate rows. Consumers skip every row whose plate cell
# starts with "TOTAL". "TOTAL" keeps its old meaning: the 20-plate ASA run only.
TOTAL_LABEL = {"asa": "TOTAL", "bay": "TOTAL B11", "petg": "TOTAL PETG"}


def _csv_row(r: dict) -> dict[str, str]:
    none = r["prev_hours"] is None
    return {"plate": r["plate"], "batch": r["batch"], "colour": r["colour"],
            "parts": str(r["parts"]), "raw_time": r["raw_time"],
            "hours": f"{r['hours']:.4f}", "grams": f"{r['grams']:.2f}",
            "prev_model_hours": "" if none else f"{r['prev_hours']:.1f}",
            "prev_model_grams": "" if none else str(r["prev_grams"]),
            "delta_hours": "" if none else f"{r['d_hours']:+.2f}",
            "delta_grams": "" if none else f"{r['d_grams']:+.1f}",
            "brim_mm": f"{r['brim']:g}", "size_kb": str(r["size_kb"])}


def write_estimates(path: Path, built: list[dict]) -> None:
    """Merge the plates just built into estimates.csv: their rows are replaced, every other
    plate's row is kept byte for byte, rows follow plates.py order. A run's total row is
    recomputed only if one of its plates was rebuilt or a plate joined or left it (its parts
    count no longer matches); otherwise the old one is kept, so slicing B11 cannot move a digit
    of the ASA run's TOTAL."""
    old: dict[str, dict[str, str]] = {}
    old_tot: dict[str, dict[str, str]] = {}
    if path.exists():
        for r in csv.DictReader(path.open()):
            (old_tot if r["plate"].startswith("TOTAL") else old)[r["plate"]] = r
    new = {r["plate"]: _csv_row(r) for r in built}
    merged = {pid: new.get(pid) or old.get(pid) for pid in PLATES}
    missing = [pid for pid, r in merged.items() if r is None]
    if missing:
        print(f"estimates.csv not written: no row yet for {', '.join(missing)} "
              f"(build those plates first)")
        return
    touched = {run_of(r["plate"]) for r in built}
    totals = []
    for run_key, label in TOTAL_LABEL.items():
        rs = [r for pid, r in merged.items() if run_of(pid) == run_key]
        if not rs:
            continue
        if (run_key not in touched and label in old_tot
                and old_tot[label]["parts"] == str(sum(int(r["parts"]) for r in rs))):
            totals.append(old_tot[label])
            continue
        th = sum(float(r["hours"]) for r in rs)
        tg = sum(float(r["grams"]) for r in rs)
        tot = {k: "" for k in CSV_HEADER}
        tot.update(plate=label, parts=str(sum(int(r["parts"]) for r in rs)),
                   hours=f"{th:.4f}", grams=f"{tg:.2f}")
        if all(r["prev_model_hours"] for r in rs):
            ph = sum(float(r["prev_model_hours"]) for r in rs)
            pg = sum(int(r["prev_model_grams"]) for r in rs)
            tot.update(prev_model_hours=f"{ph:.1f}", prev_model_grams=str(pg),
                       delta_hours=f"{th - ph:+.2f}", delta_grams=f"{tg - pg:+.1f}")
        totals.append(tot)
        print(f"{label}: {th:.1f} h / {tg:.0f} g over {len(rs)} plates")
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CSV_HEADER)
        w.writeheader()
        w.writerows(merged.values())
        w.writerows(totals)
    print(f"wrote {path}")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        allow_abbrev=False,
        description="Re-slice the committed plate 3MFs (--from-3mf) or pack plates again "
                    "from plates.py (--repack). A mode is required.",
        epilog="After a GUI save: build_plates.py --from-3mf <plate ids>. --repack rewrites "
               "the 3MF and loses any hand arrangement.")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--from-3mf", action="store_true",
                      help="no packing: re-slice the 3MFs as they are, refresh estimates.csv, "
                           "redraw the diagrams, audit the layout (no ids = every plate)")
    mode.add_argument("--repack", action="store_true",
                      help="pack from plates.py and REWRITE the 3MFs (needs plate ids or --all)")
    ap.add_argument("plates", nargs="*", metavar="PLATE", help="plate ids, e.g. B07-P2")
    ap.add_argument("--all", action="store_true",
                    help="with --repack: every plate except plates.AS_PRINTED")
    ap.add_argument("--packer", choices=PACKERS, default=None,
                    help=f"with --repack (default {PACKER})")
    ap.add_argument("--nest", action="store_true", help="with --repack: same as --packer=nest")
    ap.add_argument("--out", type=Path, metavar="DIR",
                    help="write the 3MF, PNG and CSV under DIR instead of the committed trees")
    a = ap.parse_args(argv)
    unknown = [p for p in a.plates if p not in PLATES]
    if unknown:
        ap.error(f"unknown plate id(s): {', '.join(unknown)}")
    if a.all and a.plates:
        ap.error("--all takes no plate ids")
    if a.from_3mf and (a.packer or a.nest or a.all):
        ap.error("--packer, --nest and --all go with --repack; --from-3mf never packs")
    if a.nest and a.packer not in (None, "nest"):
        ap.error("--nest and --packer disagree")
    if a.repack:
        if not a.plates and not a.all:
            ap.error("--repack needs plate ids or --all (it rewrites the 3MFs)")
        printed = sorted(set(a.plates) & AS_PRINTED)
        if printed and not a.out:
            ap.error(f"{', '.join(printed)}: already printed from the committed 3MF "
                     "(plates.AS_PRINTED), not re-packed. Use --out DIR to pack a copy elsewhere.")
    return a


def main(argv: list[str] | None = None) -> int:
    global OUT_3MF, OUT_PNG, ESTIMATES, PACKER
    a = parse_args(argv)
    bad = check_orient()
    if bad:
        raise SystemExit("plates.ORIENT: " + "; ".join(bad))
    out_dir, from_3mf = a.out, a.from_3mf
    if a.nest:
        PACKER = "nest"
    elif a.packer:
        PACKER = a.packer
    if out_dir:
        OUT_3MF = out_dir / "plates"
        OUT_PNG = out_dir / "assets" / "plates"
        ESTIMATES = out_dir / "estimates.csv"
        OUT_PNG.mkdir(parents=True, exist_ok=True)
    wanted = a.plates or list(PLATES)
    if a.repack and a.all and not out_dir:
        wanted = [p for p in wanted if p not in AS_PRINTED]
        print(f"--repack --all: leaving the as-printed plates alone "
              f"({', '.join(sorted(AS_PRINTED))})")
    rows = []
    for pid in wanted:
        r = build_from_3mf(pid) if from_3mf else build(pid)
        rows.append(r)
        was = ("no model figure" if r["prev_hours"] is None else
               f"was {r['prev_hours']:.1f} h / {r['prev_grams']} g, "
               f"{r['d_hours']:+.1f} h {r['d_grams']:+.1f} g")
        print(f"{r['plate']:8s} {r['parts']:2d} parts  {r['raw_time']:>12s}  "
              f"{r['grams']:6.1f} g   ({was})   {r['size_kb']} KB")

    write_estimates(ESTIMATES, rows)

    # the sorting diagrams read the 3MF (outlines) and estimates.csv (hours, grams)
    cmd = [sys.executable, str(RENDERER), *wanted]
    if out_dir:
        cmd += ["--out", str(OUT_PNG), "--plate-dir", str(OUT_3MF),
                "--estimates", str(ESTIMATES)]
    run(cmd)
    print(f"drew {len(wanted)} diagram(s) -> {OUT_PNG}")

    # a hand-moved plate is checked against the rules the packer enforces (edge, gap, brim)
    import audit_plates
    return audit_plates.run(wanted, OUT_3MF)


if __name__ == "__main__":
    raise SystemExit(main())
