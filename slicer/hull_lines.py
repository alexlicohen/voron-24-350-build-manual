#!/usr/bin/env python3
"""Find likely hull lines in a sliced G-code file and soften them.

A hull line is the horizontal mark on an outer wall at the height where the time per layer
changes abruptly, typically where sparse infill meets a stack of solid layers (Prusa's
"Benchy hull line" article names that layer-time step as the main culprit). The wall below
the step was laid on a layer that had cooled for one interval, the wall above on another.

  detect   per-layer time from the moves (distance / feedrate, no acceleration model, so the
           times are low but their ratios are usable); reports every step of at least --step
           between neighbouring layers, with the share of the layer spent on solid fill.
  ramp     makes the step gradual: layers next to a long layer are slowed so that layer time
           changes by at most --rate per layer. Only sparse infill, buried solid infill and
           support body are slowed (never perimeters, top surfaces or bridges, so the wall is
           extruded exactly as sliced); a layer's infill is slowed to at most 1/--max-slow.
           It cannot shorten the long layers, so the line is spread out, not removed.

Works on ASCII G-code from PrusaSlicer (relative E, G1/G2/G3). The printer reads .gcode
as well as .bgcode. The slicer's time estimate and M73 lines are not updated.

usage: hull_lines.py detect FILE.gcode [--step 1.3]
       hull_lines.py ramp FILE.gcode -o OUT.gcode [--rate 0.10] [--max-slow 4] [--z LO HI]
       hull_lines.py --self-test
"""
from __future__ import annotations

import argparse
import math
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

SLOWABLE = {"Internal infill", "Solid infill", "Support material"}
SOLID = {"Solid infill", "Top solid infill", "Bridge infill"}
WORD = re.compile(r"([XYZEFIJ])(-?\d*\.?\d+)")
MOVE = re.compile(r"^G([0123])\s")


@dataclass
class Layer:
    z: float
    start: int                      # index of the ;LAYER_CHANGE line
    time: float = 0.0               # seconds, all moves
    by_type: dict = field(default_factory=dict)   # extruding time per ;TYPE
    scale: float = 1.0              # feedrate factor for the slowable moves


def arc_len(x0, y0, x1, y1, i, j, cw):
    r = math.hypot(i, j)
    if r == 0: return math.hypot(x1 - x0, y1 - y0)
    cx, cy = x0 + i, y0 + j
    a = math.atan2(y1 - cy, x1 - cx) - math.atan2(y0 - cy, x0 - cx)
    if cw: a = -a
    if a <= 1e-9: a += 2 * math.pi
    return r * a


def walk(lines):
    """Yield (index, layer_no, type, words, length_mm, extruding, feed) for every move line."""
    x = y = z = 0.0; f = 0.0; typ = ""; layer = -1
    for n, line in enumerate(lines):
        if line.startswith(";"):
            if line.startswith(";LAYER_CHANGE"): layer += 1
            elif line.startswith(";TYPE:"): typ = line[6:].strip()
            continue
        m = MOVE.match(line)
        if not m: continue
        w = {k: float(v) for k, v in WORD.findall(line.split(";", 1)[0])}
        if "F" in w: f = w["F"]
        nx, ny, nz = w.get("X", x), w.get("Y", y), w.get("Z", z)
        if m.group(1) in "23": d = arc_len(x, y, nx, ny, w.get("I", 0.0), w.get("J", 0.0), m.group(1) == "2")
        else: d = math.sqrt((nx - x) ** 2 + (ny - y) ** 2 + (nz - z) ** 2)
        e = w.get("E", 0.0)
        if d == 0: d = abs(e)
        x, y, z = nx, ny, nz
        yield n, layer, typ, w, d, (e > 0 and (("X" in w) or ("Y" in w))), f


def read_layers(lines) -> list[Layer]:
    layers: list[Layer] = []
    zs = {n: float(l[3:]) for n, l in enumerate(lines) if l.startswith(";Z:")}
    starts = [n for n, l in enumerate(lines) if l.startswith(";LAYER_CHANGE")]
    for s in starts:
        z = next((zs[k] for k in range(s + 1, min(s + 4, len(lines))) if k in zs), float("nan"))
        layers.append(Layer(z, s))
    for n, layer, typ, w, d, ext, f in walk(lines):
        if layer < 0 or f <= 0: continue
        t = d / f * 60.0
        L = layers[layer]; L.time += t
        if ext: L.by_type[typ] = L.by_type.get(typ, 0.0) + t
    return layers


def share(L: Layer, types) -> float:
    return sum(v for k, v in L.by_type.items() if k in types) / L.time if L.time else 0.0


def detect(layers: list[Layer], step: float):
    """Steps of at least `step` (ratio) between neighbouring layers; neighbours within 3 layers merge."""
    found = []
    for i in range(1, len(layers)):
        a, b = layers[i - 1], layers[i]
        if min(a.time, b.time) <= 0 or not (a.by_type.get("External perimeter") and b.by_type.get("External perimeter")): continue
        r = b.time / a.time
        if max(r, 1 / r) < step: continue
        if found and i - found[-1]["i"] <= 3 and (r > 1) == (found[-1]["ratio"] > 1):
            g = found[-1]; g["i"] = i; g["after"] = b; g["ratio"] = b.time / g["before"].time
        else: found.append(dict(i=i, first=i, before=a, after=b, ratio=r))
    return found


def plan(layers: list[Layer], rate: float, max_slow: float, z_lo: float = -1e9, z_hi: float = 1e9):
    """Target times: the smallest sequence >= the sliced one whose log changes by <= rate per layer."""
    t = [L.time for L in layers]; k = math.exp(-rate); want = t[:]
    for i in range(1, len(t)): want[i] = max(want[i], want[i - 1] * k)
    for i in range(len(t) - 2, -1, -1): want[i] = max(want[i], want[i + 1] * k)
    for L, w in zip(layers, want):
        slow = sum(v for key, v in L.by_type.items() if key in SLOWABLE)
        extra = w - L.time
        if extra <= 1e-6 or slow <= 0 or not (z_lo <= L.z <= z_hi): continue
        L.scale = max(slow / (slow + extra), 1.0 / max_slow)
    return want


def rewrite(lines, layers: list[Layer]):
    """Scale the feedrate of slowable extruding moves; every other move keeps its sliced feedrate."""
    out = list(lines); last = None     # last = feedrate the printer currently holds
    for n, layer, typ, w, d, ext, f in walk(lines):
        s = layers[layer].scale if layer >= 0 and ext and typ in SLOWABLE else 1.0
        want = round(f * s, 1)
        if "F" in w:
            if s != 1.0: out[n] = re.sub(r"F-?\d*\.?\d+", f"F{want:g}", lines[n], count=1)
            last = want
        elif last is not None and abs(want - last) > 0.05 and want > 0:
            body, sep, com = lines[n].rstrip("\n").partition(";")
            out[n] = f"{body.rstrip()} F{want:g}{' ' + sep + com if sep else ''}\n"
            last = want
    return out


def report(layers, step, out=sys.stdout):
    found = detect(layers, step)
    print(f"{len(layers)} layers, {sum(L.time for L in layers) / 60:.0f} min of moves (no acceleration model)", file=out)
    for g in sorted(found, key=lambda g: -abs(math.log(g["ratio"]))):
        a, b = g["before"], g["after"]
        print(f"  z {a.z:6.2f} -> {b.z:6.2f}  layer time {a.time:6.1f} s -> {b.time:6.1f} s  (x{g['ratio']:.2f})"
              f"  solid fill {share(a, SOLID):.0%} -> {share(b, SOLID):.0%}", file=out)
    if not found: print(f"  no layer-time step of x{step} or more", file=out)
    return found


def synthetic(band=(20, 25), n=40):
    """A 40-layer box: perimeter each layer, short sparse infill, long solid infill in the band."""
    g = ["G90\n", "M83\n"]
    for i in range(n):
        g += [";LAYER_CHANGE\n", f";Z:{0.2 * (i + 1):.2f}\n", f"G1 Z{0.2 * (i + 1):.2f} F720\n", "G1 X0 Y0 F12000\n",
              ";TYPE:External perimeter\n", "G1 F3000\n", "G1 X100 Y0 E3\n", "G1 X100 Y100 E3\n", "G1 X0 Y100 E3\n", "G1 X0 Y0 E3\n"]
        solid = band[0] <= i < band[1]
        g += [f";TYPE:{'Solid infill' if solid else 'Internal infill'}\n", "G1 F9000\n"]
        for k in range(40 if solid else 6):
            g += [f"G1 X{5 + k * 2} Y5 F12000\n", f"G1 X{5 + k * 2} Y95 E2.5 F9000\n"]
    return g


def self_test():
    src = synthetic(); L = read_layers(src)
    f = detect(L, 1.3)
    assert len(f) == 2 and f[0]["first"] == 20 and f[1]["first"] == 25, [(g["first"], g["ratio"]) for g in f]
    plan(L, 0.10, 4.0); out = rewrite(src, L); L2 = read_layers(out)
    assert all(b.time >= a.time - 1e-6 for a, b in zip(L, L2)), "a layer got faster"
    assert all(abs(a.time - b.time) < 1e-6 for a, b in zip(L[20:25], L2[20:25])), "the long layers changed"
    worst = max(abs(math.log(L2[i].time / L2[i - 1].time)) for i in range(1, len(L2)))
    assert worst < max(abs(math.log(L[i].time / L[i - 1].time)) for i in range(1, len(L))) * 0.6, worst
    for a, b in zip(L, L2):
        for typ in ("External perimeter",): assert abs(a.by_type[typ] - b.by_type[typ]) < 1e-6, "perimeter speed changed"
    e = lambda g: sum(float(m.group(1)) for l in g for m in [re.search(r"E(-?\d*\.?\d+)", l)] if m and MOVE.match(l))
    assert abs(e(src) - e(out)) < 1e-6 and len(src) == len(out)
    travel = [(a, b) for a, b in zip(src, out) if a.startswith("G1 X") and "E" not in a]
    assert all("F12000" in b for a, b in travel), "a travel was slowed"
    arc = arc_len(10, 0, -10, 0, -10, 0, False); assert abs(arc - math.pi * 10) < 1e-6, arc
    print(f"self-test passed: 2 steps found, worst step x{math.exp(worst):.2f} after the ramp")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", nargs="?", choices=["detect", "ramp"]); ap.add_argument("file", nargs="?", type=Path)
    ap.add_argument("-o", "--output", type=Path); ap.add_argument("--step", type=float, default=1.3, help="smallest ratio reported")
    ap.add_argument("--rate", type=float, default=0.10, help="largest layer-time change per layer (0.10 = about 10 %%)")
    ap.add_argument("--max-slow", type=float, default=4.0, help="infill is slowed to at most 1/this of its sliced speed")
    ap.add_argument("--z", nargs=2, type=float, metavar=("LO", "HI"), default=[-1e9, 1e9], help="only slow layers in this height range")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test: return self_test()
    if not a.cmd or not a.file: ap.error("need a command and a file")
    head = a.file.open("rb").read(4)
    if head == b"GCDE": sys.exit("binary G-code: slice with --binary-gcode=0 (the printer reads .gcode too)")
    lines = a.file.read_text(errors="replace").splitlines(keepends=True)
    layers = read_layers(lines)
    print("as sliced:"); report(layers, a.step)
    if a.cmd == "detect": return
    if not a.output or a.output.resolve() == a.file.resolve(): ap.error("ramp needs -o, a different file")
    before = sum(L.time for L in layers); plan(layers, a.rate, a.max_slow, *a.z)
    out = rewrite(lines, layers); a.output.write_text("".join(out))
    after = read_layers(out)
    print(f"with the ramp (rate {a.rate}, infill slowed at most x{a.max_slow:g}):"); report(after, a.step)
    print(f"  {sum(1 for L in layers if L.scale < 1)} layers slowed, +{(sum(L.time for L in after) - before) / 60:.0f} min; wrote {a.output}")


if __name__ == "__main__":
    main()
