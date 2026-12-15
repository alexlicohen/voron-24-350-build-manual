"""mkdocs on_pre_build hook (R6 B7): generate print-ready pages.

Produces:
  docs/print/checklists.md  — every chapter's `## Checkpoint` list, one per
                               printed page (page-break before each), for
                               docs/stylesheets/print.css to render cleanly,
                               then one more page, `## Plate review (B00.8)`:
                               one checkbox per plate (batch, material, sheet,
                               time, grams from slicer/plates.py + estimates.csv)
                               for Step B00.8 in the B00 batch chapter, so that
                               step never hand-types the 25 plate ids.
  docs/print/bin-labels.md  — one label per sorting bin from slicer/bins.py
                               (bin id, bag, label, chapter · steps, the parts it
                               should contain with qty and the plates or add-on
                               step they come from, a QR code linking to the
                               chapter's step-page overview), two to a US Letter
                               sheet, each half trimming to fit an A5 mesh bag
                               (layout: extra.css `.bin-sheet`), then a
                               bag and box index, one row per container, then a 1:1
                               fastener gauge (inline SVG in mm, from the kit
                               BOM). QR codes are generated with segno (SVG, no
                               external service).
  docs/print/plate-plans.md — every plate sorting diagram on one page,
                               grouped by batch in print order, each with its
                               colour/parts/hours/grams (from slicer/estimates.csv)
                               and bins (from slicer/bins.py), linking to that
                               plate's Load step in the batch chapter.

  docs/print/plate-sort-sheets.md — the paper copy for the bench: every plate's bed
                               (its sorting diagram cropped to the bed) beside
                               the numbered parts grouped by bin, with a tick box
                               per bin. Two plates per US Letter page in print
                               order; drawn from the committed 3MFs through
                               scripts/render_plate_bins.py, so the numbers are
                               the diagram's own.

  docs/assets/build-progress.json — every assembly chapter with its step ids and
                               its cumulative CAD render, for the "what you have
                               built so far" block on Home (docs/javascripts/boards.js).

  docs/assets/plate-board.json — the 20 plates of the ASA run in run order, then
                               B11's PETG V0 plates, with hours, grams,
                               colour, slot, spool and predicted remaining, for
                               the plate board (docs/print/plate-board.md). Hours
                               and grams come from slicer/estimates.csv; slot,
                               spool and remaining are parsed out of
                               docs/manual/print/README.md's hand-written
                               "Run schedule" and "Spool ledger" tables (B11:
                               "B11 run schedule", "B11 spool ledger") and
                               cross-checked against the CSV — a table that stops
                               parsing, or disagrees, fails the build. Also: each
                               batch's gate on its first plate's note, four
                               `milestone` plates, and `runs` (one header line
                               each for the ASA run and B11, never summed).

All six files are regenerated on every build — never hand-edit them. QR SVGs
are written to docs/print/assets/qr/.
"""

import csv
import html
import json
import os
import sys
import re
from pathlib import Path

try:
    import segno
except ImportError:  # pragma: no cover - degrade gracefully if not installed
    segno = None

from markdown.extensions.toc import slugify as _toc_slugify

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "hooks"))
import mascot  # noqa: E402  (hooks/mascot.py — the raven's markup and asset paths)

sys.path.insert(0, str(REPO / "slicer"))
import bins  # noqa: E402  (slicer/bins.py — the bin scheme)
from plates import PETG_COLOURS, PLATES, run_of  # noqa: E402  (slicer/plates.py — what is on each plate)
from check_docs import r0, r1  # noqa: E402  (same additive-rounding convention as the chapters)
DOCS = REPO / "docs"
MANUAL = DOCS / "manual"
PRINT_DIR = DOCS / "print"
QR_DIR = PRINT_DIR / "assets" / "qr"
DATA_DIR = DOCS / "assets"
CAD_DIR = MANUAL / "assets" / "cad"
PLATE_DIAGRAMS = MANUAL / "assets" / "plates"
ESTIMATES = REPO / "slicer" / "estimates.csv"
README = MANUAL / "print" / "README.md"

# A plate of this many hours or more starts in the evening and runs overnight
# (docs/manual/print/README.md "Run schedule"). Parsed rows are checked against it.
OVERNIGHT_H = 7.0

# Print order (docs/manual/print/README.md "Print order" — Gate A batches, then Gate B batches).
_BATCH_PRINT_ORDER = ["B00", "B01", "B02", "B03", "B04", "B05", "B06", "B07", "B08", "B09", "B10",
                      "B12",   # B12: Ch 11 Part C, joined the ASA run 2026-11-12, prints after B10
                      "B13",   # B13: Ch 14 Part H exhaust housing, joined the ASA run 2026-11-12, after B12
                      "B11"]   # B11: PETG V0 bay ducting, outside the ASA run

_SITE_URL = "https://alexlicohen.github.io/voron-24-350-build-manual/"

_EXCLUDE = {"00-index.md", "00-tonight.md", "CONVENTIONS.md", "README.md"}
# One owner for "what a chapter heading looks like": build_tonight.py's parser,
# so a lettered chapter (00a, 06b) or a print batch can never be visible to the
# planner and invisible to the printable sheets.
sys.path.insert(0, str(REPO / "scripts"))
from build_tonight import _CHAPTER_TITLE_RE  # noqa: E402  (# Chapter NN / # Batch BNN)
import render_plate_bins as rpb  # noqa: E402  (plate diagrams: part numbers, bins, bed box)

# A checkpoint heading may carry its own tail ("## Checkpoint 08 — bench test
# before anything is powered"), and a file may hold more than one (Ch 06/06b).
_CHECKPOINT_RE = re.compile(
    r"^##\s*Checkpoint\s+(\S+)\s*(?:—\s*(.+?))?\s*$\n(.*?)(?=^##\s|\Z)",
    re.MULTILINE | re.DOTALL,
)
_GROUP_RE = re.compile(r"^\*\*(.+?)\*\*$")
_PART_RE = re.compile(r"^##\s*Part\s+\S+\s*—\s*(.+?)\s*$", re.MULTILINE)
_PRINTED_PARTS_RE = re.compile(
    r"^\*\*Printed parts\*\*\s*\n\n(.*?)(?=\n\n)", re.MULTILINE | re.DOTALL
)
_STL_CELL_RE = re.compile(r"`([\w\[\]-]+\.stl)`")
_TABLE_ROW_RE = re.compile(r"^\s*\|(.+)\|\s*$", re.MULTILINE)
_LOAD_STEP_RE = re.compile(
    r"^##\s*(Step\s+\S+\s*—\s*Load(?:\s+and\s+print)?\s+plate\s+(B\d\d-P\d+)[^\n]*)$",
    re.MULTILINE,
)


def _chapter_files():
    """Assembly chapters only — this is also what the bin-label QR codes resolve
    a `Ch NN` against, so print batches must not leak into it."""
    return sorted(f for f in MANUAL.glob("*.md") if f.name not in _EXCLUDE)


def _print_files():
    return sorted(f for f in (MANUAL / "print").glob("*.md") if f.name not in _EXCLUDE)


def _slug_for(path):
    return path.stem


def _chapter_url(path):
    # mkdocs `use_directory_urls` default (true): NN-slug.md -> manual/NN-slug/
    return f"{_SITE_URL}manual/{_slug_for(path)}/"


def _parse_header(text):
    m = _CHAPTER_TITLE_RE.search(text)
    if not m:
        return None, None
    return m.group(1), m.group(2)


_LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")


def _relink(text, src_dir):
    """Re-resolve a checklist item's relative links for docs/print/checklists.md,
    which sits a directory away from the chapter the item was written in."""
    def sub(m):
        label, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "#", "/", "mailto:")):
            return m.group(0)
        path, _, frag = target.partition("#")
        if not path:
            return m.group(0)
        new = os.path.relpath((src_dir / path).resolve(), PRINT_DIR)
        return f"[{label}]({new}{'#' + frag if frag else ''})"
    return _LINK_RE.sub(sub, text)


def _checkpoint_items(body):
    """The checkpoint body as blocks: ("group", label) for a bold sub-heading
    (Gate A / Gate B on B00, Part A / Part B on Ch 11), ("item", text) per tick
    box. An indented continuation line joins the item above it."""
    out = []
    for raw in body.splitlines():
        line = raw.strip()
        gm = _GROUP_RE.match(line)
        if gm:
            out.append(("group", gm.group(1)))
        elif line.startswith(("- [ ]", "- [x]")):
            out.append(("item", line[5:].strip()))
        elif line and raw[:1] in " \t" and out and out[-1][0] == "item":
            out[-1] = ("item", f"{out[-1][1]} {line}")
    return out


def _checkpoints(text, title, src_dir):
    """Every checkpoint in a file, in source order: (id, label, blocks).

    The label is the checkpoint heading's own tail where it has one ("Checkpoint
    08 — bench test before anything is powered"); in a file with two checkpoints
    (Ch 06 / Ch 06b) it is the enclosing `## Part …` heading, so the two sheets
    are told apart; otherwise the chapter title."""
    out = []
    parts = [(m.start(), m.group(1)) for m in _PART_RE.finditer(text)]
    found = list(_CHECKPOINT_RE.finditer(text))
    for m in found:
        blocks = [(kind, _relink(s, src_dir)) for kind, s in _checkpoint_items(m.group(3))]
        if not blocks:
            continue
        label = (m.group(2) or "").strip()
        if not label and len(found) > 1:
            label = next((p for pos, p in reversed(parts) if pos < m.start()), "")
            label = re.sub(r"^Chapter\s+\S+\s*[:—-]\s*", "", label)
        out.append((m.group(1), label or title, blocks))
    return out


def _printed_part_names(text):
    m = _PRINTED_PARTS_RE.search(text)
    if not m:
        return []
    names = []
    for row in _TABLE_ROW_RE.finditer(m.group(1)):
        for stl in _STL_CELL_RE.findall(row.group(1)):
            names.append(stl)
    return names


def _write_qr(slug, url):
    if segno is None:
        return None
    QR_DIR.mkdir(parents=True, exist_ok=True)
    out = QR_DIR / f"{slug}.svg"
    segno.make(url, error="m").save(out, kind="svg", scale=4, border=2)
    return out.relative_to(PRINT_DIR)


def build_checklists_markdown(chapters):
    lines = [
        "# Printable checklists",
        "",
        "_Generated by `scripts/build_printables.py` — do not hand-edit. Print with "
        "`.print-images` off (default) for a text-only sheet._",
        "",
        "One page per checkpoint, assembly chapters first (Ch 00 → Ch 14, including "
        "Ch 00a and Ch 06b), then the print batches in print order (B00 → B10 → B12 → B13, then B11). "
        "**Gate A** and **Gate B** are the two halves of the B00 sheet — the day-1 and "
        "kit-day gates for the whole build.",
        "",
    ]
    first = True
    for path, _number, title, text in chapters:
        for cp_id, label, blocks in _checkpoints(text, title, path.parent):
            if not first:
                lines.append('<div class="print-page-break"></div>')
                lines.append("")
            first = False
            lines.append(f"## Checkpoint {cp_id} — {label}")
            lines.append("")
            for btype, text_ in blocks:
                if btype == "group":
                    # A group heading after a tick box needs its own paragraph, or
                    # python-markdown folds it into the last item's text (sweep G8-13).
                    if lines[-1] != "":
                        lines.append("")
                    lines.append(f"**{text_}**")
                    lines.append("")
                else:
                    lines.append(f"- [ ] {text_}")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _chapter_overview_url(chapter_number):
    """The chapter's step-page overview (scripts/build_steps.py writes
    docs/manual/steps/<chapter-slug>/index.md), e.g. manual/steps/02-z-drives/."""
    for path in _chapter_files():
        if path.stem.startswith(f"{chapter_number}-"):
            return f"{_SITE_URL}manual/steps/{path.stem}/", path.stem
    return None, None


def _bin_contents():
    """bin id -> part key -> {name, n, made, note, geom}: slicer/bins.py contents(), the one owner
    (plate parts through bins.copies_bins, the add-on bins' parts from bins.ADDON_PARTS)."""
    return bins.contents()


def _inline(text):
    """Escape for raw HTML, then the label text's `code` spans to <code>."""
    out = html.escape(text, quote=False)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", out)


DENSE_ABOVE = 24   # distinct parts in a bin; above it a part's cover/lid shares its part's tile
_COVER_RE = re.compile(r"_(?:COVER|LID)(?=_|$)")
_VERSION_RE = re.compile(r"^(?:CMD_V\d_\w{2}_|CMD_Remix-V3_)")


def _tiles(contents):
    """Tiles for a label's parts: [{name, n, made, note, geom, cover}] in bin order.

    A bin with more than DENSE_ABOVE distinct parts is too dense for one picture
    each at >= 8 mm, so a `*_COVER` / `*_LID` that matches a part in the same bin (same name apart
    from the cover token and the CMD version stamp, same quantity) folds into that part's tile as
    "+ cover" and gets no picture of its own. Every other part keeps its own tile."""
    entries = list(contents.values())
    for e in entries:
        e["cover"] = False
    if len(entries) <= DENSE_ABOVE:
        return entries

    def stem(e):
        return Path(e["geom"][1]).stem

    def key(e):
        return _VERSION_RE.sub("", _COVER_RE.sub("", stem(e)))

    bases = {key(e): e for e in entries if not _COVER_RE.search(stem(e))}
    out = []
    for e in entries:
        base = bases.get(key(e)) if _COVER_RE.search(stem(e)) else None
        if base is not None and base["n"] == e["n"] and not base["cover"]:
            base["cover"] = True
            base["made"] = base["made"] + [m for m in e["made"] if m not in base["made"]]
        else:
            out.append(e)
    return out


def _tier(n_tiles):
    """Picture size tier by tile count (extra.css `.bin-label__parts--t1..t4`: 14 / 12 / 10 / 8 mm)."""
    return 1 if n_tiles <= 6 else 2 if n_tiles <= 12 else 3 if n_tiles <= 18 else 4


def _thumb_rel(geom):
    """Part picture for a label (scripts/render_label_thumbs.py), relative to docs/print/."""
    rel = Path("assets") / "parts" / f"{Path(geom[1]).stem}.png"
    if not (PRINT_DIR / rel).exists():
        _fail([f"bin label picture missing: {rel} (run python3 scripts/render_label_thumbs.py)"])
    return rel.as_posix()


def _cond_text(contents):
    """The fallback sentence for a label: what replaces what, and when."""
    conds = [e for e in contents.values() if e["cond"]]
    if not conds:
        return ""
    swaps = "; ".join(f'{e["name"]}{" ×" + str(e["n"]) if e["n"] > 1 else ""} instead of {e["instead"]}'
                      for e in conds)
    return f"Fallback, {conds[0]['cond']}: {swaps}. Not counted above."


def _bought_text(bin_id, contents):
    """'Also in bag N, bought: ...' for a label; the bag is named when the bin has several."""
    bought = [(k, e) for k, e in contents.items() if e["bought"]]
    if not bought:
        return ""
    where = "this bag"
    bags = [c["k"] for c in bins.containers() if c["bin"] == bin_id
            and any(k in c["parts"] for k, _e in bought)]
    if bags and max(c["of"] for c in bins.containers() if c["bin"] == bin_id) > 1:
        where = "bag " + ", ".join(str(b) for b in bags)
    items = "; ".join(f'{e["name"]}{" ×" + str(e["n"]) if e["n"] > 1 else ""}'
                      f'{" (" + e["note"] + ")" if e["note"] else ""}' for _k, e in bought)
    return f"Also in {where}, bought, not printed: {items}."


def _label_extras(bin_id, contents):
    out = ""
    cond = _cond_text(contents)
    if cond:
        out += f'<p class="bin-label__cond">{_inline(cond)}</p>'
    bought = _bought_text(bin_id, contents)
    if bought:
        out += f'<p class="bin-label__bought">{_inline(bought)}</p>'
    return out


def _index_extras(parts):
    """Short fallback / bought lines under a row's pictures."""
    out = ""
    conds = [e for e in parts.values() if e["cond"]]
    if conds:
        names = ", ".join(f'{_VERSION_RE.sub("", e["name"].strip("`"))}{" ×" + str(e["n"]) if e["n"] > 1 else ""}'
                          for e in conds)
        out += (f'<span class="bag-index__extra">or, {html.escape(bins.FALLBACK_SHORT)}: '
                f'{html.escape(names)}</span>')
    bought = [e for e in parts.values() if e["bought"]]
    if bought:
        names = ", ".join(f'{e["short"] or e["name"]}{" ×" + str(e["n"]) if e["n"] > 1 else ""}' for e in bought)
        out += f'<span class="bag-index__extra">+ bought: {html.escape(names)}</span>'
    return out


def _label_html(bin_id, meta, contents, qr_rel):
    """One half-sheet label (5.5 x 8.5 in) as a single raw-HTML line: a frame that trims to fit an
    A5 bag, the bin id large, the bag, the label and steps, the QR, and what should be inside.
    docs/stylesheets/extra.css (`.bin-label`) lays it out on screen and on paper."""
    kind, nbags = bins.bag_parse(meta["bag"])
    n = bins.pieces(contents)
    if kind == "box":
        bag_note = "tape this label to the box"
    elif nbags > 1:
        others = "2 on the other" if nbags == 2 else f"2 … {nbags} on the others"
        bag_note = f"this label in bag 1; write {bin_id} {others}"
    else:
        bag_note = "slide this label in, facing out"
    tiles = _tiles({k: e for k, e in contents.items() if not e["bought"]})
    # A fallback or bought line under the tiles takes about a row of room: count it as six tiles.
    extra_lines = any(e["cond"] for e in contents.values()) + any(e["bought"] for e in contents.values())
    tier = _tier(len(tiles) + 6 * extra_lines)
    items = []
    for e in tiles:
        qty = f"×{e['n']}" if e["n"] > 1 else ""
        qty = f"{qty} + cover" if e["cover"] and qty else ("+ cover" if e["cover"] else qty)
        made = f"fallback, {bins.FALLBACK_SHORT}" if e["cond"] else ", ".join(e["made"])
        # Notes only where there is room (up to 12 tiles); a denser bin's notes live in the chapters.
        note = (f'<span class="bin-label__note">{_inline(e["note"])}</span>'
                if e["note"] and tier <= 2 else "")
        img = (f'<img class="bin-label__part-img" loading="eager" decoding="sync" '
               f'src="../{_thumb_rel(e["geom"])}" alt="">')
        cls = ' class="bin-label__part--cond"' if e["cond"] else ""
        items.append(f'<li{cls}>{img}<span class="bin-label__part-text"><span class="bin-label__part-name">'
                     f'{_inline(e["name"]).replace("_", "_<wbr>")}</span>'
                     f'<span class="bin-label__from">{html.escape(qty)}{" · " if qty else ""}{_inline(made)}</span>'
                     f'{note}</span></li>')
    listing = (f'<ul class="bin-label__parts bin-label__parts--t{tier}">{"".join(items)}</ul>'
               if items else '<p class="bin-label__empty">(empty: nothing in the plan feeds this bin)</p>')
    listing += _label_extras(bin_id, contents)
    # Raw HTML is not re-linked by MkDocs: the page is served at print/bin-labels/ (directory
    # URLs), so a docs/print/-relative path needs one more `../`.
    # Eager: hooks/callouts.py makes every other image lazy, and a lazy QR below the fold can
    # print blank when the browser prints before it has scrolled there.
    qr = (f'<img class="bin-label__qr-img" loading="eager" decoding="sync" src="../{qr_rel}" alt="QR code: {html.escape(meta["chapter"])} step overview">'
          if qr_rel else "")
    on_chapter = meta["chapter"].startswith("Ch ")
    target = f'{meta["chapter"]} steps' if on_chapter else "bin scheme"
    where = f'{html.escape(meta["chapter"])} · {_inline(meta["steps"])}' if on_chapter else _inline(meta["steps"])
    return (
        f'<section class="bin-label" id="bin-{bin_id}" style="--bin-colour: {meta["colour"]}">'
        f'<div class="bin-label__frame">'
        f'<div class="bin-label__id">{html.escape(bin_id)}</div>'
        f'<div class="bin-label__bag bin-label__bag--{kind.lower()}">'
        f'<strong>{html.escape(bins.bag_text(meta["bag"]))}</strong>'
        f'<span>{html.escape(bag_note)}</span></div>'
        f'<div class="bin-label__what"><p class="bin-label__name">{_inline(meta["label"])}</p>'
        f'<p class="bin-label__steps">{where}</p></div>'
        f'<div class="bin-label__qr">{qr}<span>{html.escape(target)}</span></div>'
        f'<div class="bin-label__contents"><p class="bin-label__contains">Should contain · '
        f'<strong>{n} piece{"s" if n != 1 else ""}</strong></p>{listing}</div>'
        f'</div></section>'
    )


# ---------------------------------------------------------------------------
# Fastener gauge (sweep G1-28): 1:1 silhouettes of every M3/M5 SHCS/BHCS/FHCS the
# kit BOM ships, the heat-set insert and both roll-in T-nuts, plus a 50 mm bar to
# check the print scale. Inline SVG in mm, so it prints true at 100 %.
# ---------------------------------------------------------------------------

_SCREW_RE = re.compile(r"^Machine Screw, (SHCS|BHCS|FHCS), M([35])x(\d+)$")
_INSERT_RE = re.compile(r"^Heatset Insert, Brass, (M3x(\d+)x(\d+))$")
_TNUT_RE = re.compile(r"^T-nut, Roll-in, 2020, M([35])$")
# Head sizes (mm): SHCS ISO 4762 (dk, k); BHCS ISO 7380 (dk, k); FHCS dk as drawn in
# the Voron CAD (~/.cache/voron-cad index: M3 FHCS head 6.0 mm), 90° countersink.
_HEAD = {("SHCS", 3): (5.5, 3.0), ("SHCS", 5): (8.5, 5.0),
         ("BHCS", 3): (5.7, 1.65), ("BHCS", 5): (9.5, 2.75),
         ("FHCS", 3): (6.0, 1.5), ("FHCS", 5): (10.0, 2.5)}
# Roll-in (drop-in) 2020 T-nut footprint from the same CAD: M3 12.5 × 7.7, M5 13.0 × 7.7.
_TNUT = {3: (12.5, 7.7), 5: (13.0, 7.7)}
_TYPE_ORDER = {"SHCS": 0, "BHCS": 1, "FHCS": 2}


def _gauge_items():
    """(screws, insert, tnuts) from the vendored kit BOM, via scripts/parts.py's loader."""
    import parts   # scripts/parts.py owns the BOM load
    screws, insert, tnuts = [], None, []
    for row in parts.load_bom():
        item = str(row.get("item", "")).strip()
        m = _SCREW_RE.match(item)
        if m:
            screws.append((m.group(1), int(m.group(2)), int(m.group(3)), row.get("qty")))
            continue
        m = _INSERT_RE.match(item)
        if m:
            insert = (m.group(1), float(m.group(2)), float(m.group(3)), row.get("qty"))
            continue
        m = _TNUT_RE.match(item)
        if m:
            tnuts.append((int(m.group(1)), row.get("qty")))
    screws.sort(key=lambda s: (s[1], _TYPE_ORDER[s[0]], s[2]))
    tnuts.sort()
    return screws, insert, tnuts


def _f(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")


def _screw_svg(kind, d, length, xo, y):
    """One screw lying along +x, its length measured from x = xo (under the head for
    SHCS/BHCS, the flat top for FHCS), plus a length bar under the shank."""
    dk, k = _HEAD[(kind, d)]
    out = []
    shank = 'fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.2"'
    head = 'fill="currentColor" fill-opacity="0.75" stroke="currentColor" stroke-width="0.2"'
    if kind == "SHCS":
        out.append(f'<rect x="{_f(xo - k)}" y="{_f(y - dk / 2)}" width="{_f(k)}" height="{_f(dk)}" {head}/>')
        out.append(f'<rect x="{_f(xo)}" y="{_f(y - d / 2)}" width="{_f(length)}" height="{_f(d)}" {shank}/>')
    elif kind == "BHCS":
        out.append(f'<path d="M{_f(xo)} {_f(y - dk / 2)} A{_f(k)} {_f(dk / 2)} 0 0 0 {_f(xo)} {_f(y + dk / 2)} Z" {head}/>')
        out.append(f'<rect x="{_f(xo)}" y="{_f(y - d / 2)}" width="{_f(length)}" height="{_f(d)}" {shank}/>')
    else:   # FHCS: the countersunk head is inside the stated length
        out.append(f'<path d="M{_f(xo)} {_f(y - dk / 2)} L{_f(xo + k)} {_f(y - d / 2)} '
                   f'L{_f(xo + k)} {_f(y + d / 2)} L{_f(xo)} {_f(y + dk / 2)} Z" {head}/>')
        out.append(f'<rect x="{_f(xo + k)}" y="{_f(y - d / 2)}" width="{_f(length - k)}" height="{_f(d)}" {shank}/>')
    by = y + max(d / 2, 1.5) + 1.2
    out.append(f'<path d="M{_f(xo)} {_f(by)} H{_f(xo + length)} M{_f(xo)} {_f(by - 0.7)} V{_f(by + 0.7)} '
               f'M{_f(xo + length)} {_f(by - 0.7)} V{_f(by + 0.7)}" stroke="currentColor" stroke-width="0.25" fill="none"/>')
    return out


def _fastener_gauge_svg():
    screws, insert, tnuts = _gauge_items()
    if not screws:
        raise SystemExit("build_printables.py: no M3/M5 screws parsed from scripts/data/ldo-350-bom.yml "
                         "— the fastener gauge would be empty")
    txt = 'fill="currentColor" font-family="Arial, Helvetica, sans-serif"'
    parts_ = []
    cols = {3: (16.0, 8.5), 5: (104.0, 12.5)}   # size -> (origin x, row pitch)
    bottom = 0.0
    for size, (xo, pitch) in cols.items():
        rows = [s for s in screws if s[1] == size]
        if not rows:
            continue
        top = 8.0
        parts_.append(f'<text x="{_f(xo - 12)}" y="4" font-size="3.6" font-weight="700" {txt}>M{size} screws</text>')
        y_first, y_last = top + pitch / 2, top + pitch / 2 + pitch * (len(rows) - 1)
        parts_.append(f'<path d="M{_f(xo)} {_f(y_first - pitch / 2 + 1)} V{_f(y_last + pitch / 2 - 1)}" '
                      f'stroke="currentColor" stroke-width="0.2" stroke-dasharray="1 1" fill="none"/>')
        max_len = max(s[2] for s in rows)
        for i, (kind, d, length, qty) in enumerate(rows):
            y = top + pitch / 2 + pitch * i
            parts_ += _screw_svg(kind, d, length, xo, y)
            parts_.append(f'<text x="{_f(xo + max_len + 3)}" y="{_f(y + 1)}" font-size="2.8" {txt}>'
                          f'M{d}×{length} {kind}</text>')
        bottom = max(bottom, y_last + pitch / 2)

    # insert and T-nuts under the M5 column
    xo = cols[5][0]
    y = 8.0 + cols[5][1] * sum(1 for s in screws if s[1] == 5) + 6
    if insert:
        name, od, ln, _q = insert
        parts_.append(f'<rect x="{_f(xo)}" y="{_f(y - od / 2)}" width="{_f(ln)}" height="{_f(od)}" '
                      f'fill="currentColor" fill-opacity="0.5" stroke="currentColor" stroke-width="0.2"/>')
        for kx in range(1, int(ln)):
            parts_.append(f'<path d="M{_f(xo + kx)} {_f(y - od / 2)} V{_f(y + od / 2)}" stroke="currentColor" '
                          f'stroke-width="0.15" fill="none"/>')
        cx = xo + ln + 6
        parts_.append(f'<circle cx="{_f(cx)}" cy="{_f(y)}" r="{_f(od / 2)}" fill="currentColor" fill-opacity="0.5" '
                      f'stroke="currentColor" stroke-width="0.2"/>')
        parts_.append(f'<circle cx="{_f(cx)}" cy="{_f(y)}" r="1.5" style="fill: var(--md-default-bg-color, #fff)" stroke="currentColor" stroke-width="0.2"/>')
        parts_.append(f'<text x="{_f(cx + od / 2 + 3)}" y="{_f(y + 1)}" font-size="2.8" {txt}>'
                      f'{name.replace("x", "×")} heat-set insert, Ø{_f(od)} × {_f(ln)} mm</text>')
        y += 12
    for size, _q in tnuts:
        w, h = _TNUT[size]
        parts_.append(f'<rect x="{_f(xo)}" y="{_f(y - h / 2)}" width="{_f(w)}" height="{_f(h)}" rx="1.2" '
                      f'fill="currentColor" fill-opacity="0.35" stroke="currentColor" stroke-width="0.2"/>')
        parts_.append(f'<circle cx="{_f(xo + w / 2)}" cy="{_f(y)}" r="{_f(size / 2)}" style="fill: var(--md-default-bg-color, #fff)" '
                      f'stroke="currentColor" stroke-width="0.2"/>')
        parts_.append(f'<text x="{_f(xo + w + 3)}" y="{_f(y + 1)}" font-size="2.8" {txt}>'
                      f'M{size} roll-in T-nut, top view: M{size} hole</text>')
        y += h + 4
    bottom = max(bottom, y - 2)

    # 50 mm scale bar
    y0 = bottom + 6
    ticks = []
    for mm in range(0, 51):
        t = 3.0 if mm % 10 == 0 else (2.0 if mm % 5 == 0 else 1.2)
        ticks.append(f"M{_f(4 + mm)} {_f(y0)} V{_f(y0 + t)}")
    parts_.append(f'<path d="M4 {_f(y0)} H54 {" ".join(ticks)}" stroke="currentColor" stroke-width="0.2" fill="none"/>')
    for mm in range(0, 51, 10):
        parts_.append(f'<text x="{_f(4 + mm)}" y="{_f(y0 + 6.2)}" font-size="2.6" text-anchor="middle" {txt}>{mm}</text>')
    parts_.append(f'<text x="58" y="{_f(y0 + 3)}" font-size="2.8" {txt}>50 mm: caliper this bar. 50.0 mm means '
                  f'the sheet printed at 100 %.</text>')
    height = y0 + 9
    width = 172
    return (f'<svg class="fastener-gauge__svg" xmlns="http://www.w3.org/2000/svg" width="{width}mm" '
            f'height="{_f(height)}mm" viewBox="0 0 {width} {_f(height)}" role="img" '
            'style="max-width: 100%; height: auto" '
            f'aria-label="Fastener gauge: kit screws, insert and T-nuts drawn at 1:1, with a 50 mm scale bar">'
            + "".join(parts_) + "</svg>")


def build_fastener_gauge_markdown():
    return [
        '<div class="print-page-break"></div>',
        "",
        "## Fastener gauge, print at 100 %",
        "",
        "_Every M3 and M5 cap, button and flat head screw in the kit BOM "
        "(`scripts/data/ldo-350-bom.yml`), the heat-set insert and both roll-in T-nuts, drawn 1:1. "
        "Print with scaling at 100 % (not *fit to page*), then check the 50 mm bar with the caliper. "
        "Lay a screw on its drawing: length runs from the dashed line, under the head for cap and button "
        "heads, from the flat top for a flat head. The bar under each shank is that length._",
        "",
        '<div class="fastener-gauge">',
        _fastener_gauge_svg(),
        "</div>",
        "",
    ]


# ---------------------------------------------------------------------------
# Bag and box index: one row per physical container (slicer/bins.py containers()).
# ---------------------------------------------------------------------------

INDEX_PICS = 5            # part pictures per row; the rest is "+N more"
INDEX_ROWS_PAGE1 = 17     # rows on the first printed page (the heading and tally take the rest)
_FIRST_STEP_RE = re.compile(r"\d\d\.\d+")
_PLATE_RE = re.compile(r"^(B\d\d)-P(\d+)$")
_INDEX_COLS = ("Filled", "Used", "Container", "Bag", "Parts", "Fills from", "Opens at", "Pieces")


def _index_tiles(parts):
    """The distinct parts of one container, in bin order, a `*_COVER` / `*_LID` that has a base part
    of the same name here folded into it (it is the same picture)."""
    entries = list(parts.values())

    def stem(e):
        return Path(e["geom"][1]).stem

    def key(e):
        return _VERSION_RE.sub("", _COVER_RE.sub("", stem(e)))

    bases = {key(e) for e in entries if not _COVER_RE.search(stem(e))}
    return [e for e in entries if not (_COVER_RE.search(stem(e)) and key(e) in bases)]


def _index_from(c):
    """Print batches a container fills from. A split bin lists its plates (B11 P4), so the bags that
    fill after kit day read differently from bag 1. Fallback parts add "or fallback", bought ones
    "+ bought"."""
    printed = [e for e in c["parts"].values() if not e["cond"] and not e["bought"]]
    made = [m for e in printed for m in e["made"]]
    tail = ((" or fallback" if any(e["cond"] for e in c["parts"].values()) else "")
            + (" + bought" if any(e["bought"] for e in c["parts"].values()) else ""))
    if not made:
        return "—" + tail if tail else "—"
    if c["of"] > 1 and all(_PLATE_RE.match(m) for m in made):
        by_batch = {}
        for m in sorted(set(made)):
            bt, n = _PLATE_RE.match(m).groups()
            by_batch.setdefault(bt, []).append(f"P{n}")
        return " · ".join(f"{bt} {', '.join(ps)}" for bt, ps in by_batch.items()) + tail
    if c["of"] > 1:
        return "add-on" + tail
    return ", ".join(sorted({m[:3] if _PLATE_RE.match(m) else "add-on" for m in made})) + tail


def _index_opens(meta):
    first = _FIRST_STEP_RE.search(meta["steps"].split(" (")[0])
    if not meta["chapter"].startswith("Ch ") or not first:
        return "not fitted"
    return f'{meta["chapter"]} · {first.group(0)}'


def _index_row_html(c):
    meta = bins.BINS[c["bin"]]
    kind = c["kind"]
    tiles = _index_tiles({k: e for k, e in c["parts"].items() if not e["cond"] and not e["bought"]})
    pics = "".join(
        f'<img class="skip-glightbox" src="../{_thumb_rel(e["geom"])}" alt="" title="{html.escape(re.sub(chr(96), "", e["name"]))}" '
        f'loading="eager" decoding="sync">' for e in tiles[:INDEX_PICS])
    more = (f'<span class="bag-index__more">+{len(tiles) - INDEX_PICS} more</span>'
            if len(tiles) > INDEX_PICS else "")
    parts = f'<div class="bag-index__pics">{pics}{more}</div>' if tiles else '<span class="bag-index__more">no parts</span>'
    parts += _index_extras(c["parts"])
    bagn = (f'<span class="bag-index__of">bag {c["k"]} of {c["of"]}</span>' if c["of"] > 1 else "")
    return (
        f'<tr class="bag-index__row" style="--bin-colour: {meta["colour"]}">'
        f'<td class="bag-index__tick"><span class="bag-index__box" role="img" aria-label="Filled"></span></td>'
        f'<td class="bag-index__tick"><span class="bag-index__box" role="img" aria-label="Used"></span></td>'
        f'<td class="bag-index__id"><a href="#bin-{c["bin"]}">{html.escape(c["bin"])}</a>{bagn}'
        f'<span class="bag-index__name">{_inline(meta["label"])}</span></td>'
        f'<td><span class="bag-index__chip bag-index__chip--{kind.lower()}">{kind.upper()}</span></td>'
        f'<td>{parts}</td>'
        f'<td>{html.escape(_index_from(c))}</td>'
        f'<td>{html.escape(_index_opens(meta))}</td>'
        f'<td class="bag-index__n">{c["n"]}</td></tr>')


def build_bag_index_markdown():
    """The 'Bag and box index' (replaces the old bin map): every physical container on one table,
    tick boxes to print, then the containers outside the bin scheme. Two Letter pages at most."""
    conts = bins.containers()
    counts = bins.bag_counts()
    spare = bins.spares()
    total = sum(counts.values())
    head = "".join(f"<th>{h}</th>" for h in _INDEX_COLS)
    rows = []
    for i, c in enumerate(conts):
        if i == INDEX_ROWS_PAGE1:
            # Print only: a new page has no margin (see extra.css), so a spacer row insets it and a
            # copy of the header row repeats the columns.
            rows.append('<tr class="bag-index__pagepad" aria-hidden="true"><td colspan="8"></td></tr>')
            rows.append(f'<tr class="bag-index__rehead" aria-hidden="true">{head}</tr>')
        rows.append(_index_row_html(c))
    table = ('<div class="bag-index__scroll"><table class="bag-index__table">'
             f'<thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')
    other = [
        ("LDO-supplied printed parts", "one bag",
         "Ten part types, not printed; their bag is labelled <code>LDO SUPPLIED — DO NOT PRINT</code>. "
         "Ch 00 Steps 00.6 (set aside) and 00.11 (spare bins)."),
        ("Greased rails", "one bin",
         "The seven rails, bagged and labelled by destination, carriages taped. "
         "Ch 00 Steps 00.17–00.22 (label and bag at 00.21)."),
        ("Hardware trays A–C", "printed trays",
         "The kit's fastener bags, emptied into labelled compartments on kit day; the empty bags "
         "stay flat in the <em>Fasteners, Tools &amp; Misc</em> box as spares. A PLA bench print. "
         "Ch 00 Step 00.12."),
        ("Bought consumables", "bench",
         "Grease, IPA, Loctite 243, gloves, cloth, tape, marker: on the bench, not in a bin. Ch 00 Step 00.9."),
    ]
    other_html = "".join(
        f'<li><strong>{n}</strong> <span class="bag-index__chip bag-index__chip--other">{k}</span> {d}</li>'
        for n, k, d in other)
    lines = [
        '<span id="bin-map"></span>', "",
        "## Bag and box index", "",
        f"**{total} containers:** {bins.bag_summary()}. {bins.stock_note()}", "",
        '<div class="bag-index__intro" markdown="1">', "",
        "One row per container, in chapter order. **Filled**: tick when its print batch is sorted in. "
        "**Used**: tick when its chapter is done. A bin in several bags opens all of them at once: "
        + "; ".join(f"{b} {why}" for b, why in bins.BAG_SPLIT_WHY.items()) + ". "
        f"Pictures show up to {INDEX_PICS} part types; covers and lids share their part's picture. "
        "Fallback and bought parts are named in the row and not counted in *Pieces*.",
        "", "</div>", "",
        '<div class="bag-index">' + table + "</div>", "",
        '<div class="bag-index__other"><h3>Other containers, not in the bin scheme</h3>'
        f'<ul>{other_html}</ul></div>', "",
    ]
    return lines


def build_bin_labels_markdown(chapters):
    lines = [
        "# Bin labels",
        "",
        # The intro is screen-only: on paper the first sheet starts at the top of page 1.
        '<div class="bin-labels-intro" markdown="1">',
        "",
        # extra.css hides every mascot inside @media print, so the bird is on the screen copy
        # and never on the paper.
        mascot.panel_html("carry"),
        "",
        "_Generated by `scripts/build_printables.py` from `slicer/bins.py` — do not hand-edit._",
        "",
        f"**{len(bins.BINS)} bins in {bins.bag_summary()}.** "
        "Each bin's bag comes from its parts' measured size (`slicer/bin_bags.py`; the rule is in "
        "[print/README.md § Bins](../manual/print/README.md#bins)).",
        "",
        "Print on US Letter at 100 %, two labels to a sheet. Cut on the dashed line, then trim along "
        "the frame: a trimmed label is 200 × 130 mm and slides into an A5 bag, reading through the "
        "mesh. A box label tapes on. The bin id is what the plate diagrams and the batch chapters' "
        "*Sort into bins* steps use, and each QR opens the chapter's step overview. After the labels "
        "come the [bag and box index](#bin-map) and a 1:1 [fastener gauge](#fastener-gauge-print-at-100), "
        "each on its own page.",
        "",
        "</div>",
        "",
    ]
    contents = _bin_contents()
    labels = []
    for bin_id, meta in bins.BINS.items():
        number = meta["chapter"].replace("Ch ", "") if meta["chapter"].startswith("Ch ") else None
        url, slug = _chapter_overview_url(number) if number else (None, None)
        if url is None:
            url, slug = f"{_SITE_URL}manual/print/#bins", "print-README-bins"
        qr_rel = _write_qr(f"bin-{bin_id}", url)
        labels.append(_label_html(bin_id, meta, contents.get(bin_id, {}), qr_rel))
    # Two labels per US Letter sheet, a cut line between them. One raw-HTML line per sheet
    # (no blank line inside), so Python-Markdown passes it through untouched.
    for i in range(0, len(labels), 2):
        pair = labels[i:i + 2]
        cut = '<div class="bin-sheet__cut" aria-hidden="true"><span>✂ cut</span></div>'
        lines.append(f'<div class="bin-sheet">{pair[0]}{cut if len(pair) > 1 else ""}'
                     f'{pair[1] if len(pair) > 1 else ""}</div>')
        lines.append("")

    lines += build_bag_index_markdown()
    lines += build_fastener_gauge_markdown()
    return "\n".join(lines).rstrip() + "\n"


def _load_estimates():
    """plate id -> (colour, parts, display-hours, display-grams), rounded the same additive
    way as the batch chapters and print/README.md (slicer/check_docs.py r1/r0) so every caption
    on this page matches the number already printed elsewhere."""
    out = {}
    with ESTIMATES.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row["plate"].startswith("TOTAL"):
                continue
            out[row["plate"]] = (row["colour"], int(row["parts"]), r1(row["hours"]), r0(row["grams"]))
    return out


def _plate_bins():
    """plate id -> bin ids on it, in slicer/bins.py order — same owner function
    (bins.copies_bins) that _bin_contents() uses, just grouped the other way round."""
    out = {}
    for pid, spec in PLATES.items():
        seen = set()
        for _repo, path, qty in spec["parts"]:
            stl = path.rsplit("/", 1)[-1]
            seen.update(bins.copies_bins(pid, stl, qty))
        out[pid] = [b for b in bins.BINS if b in seen] + sorted(seen - set(bins.BINS))
    return out


def _batch_files():
    """batch id -> (path, title) for docs/manual/print/BNN-*.md."""
    out = {}
    for path in _print_files():
        text = path.read_text(encoding="utf-8")
        number, title = _parse_header(text)
        if number:
            out[number] = (path, title, text)
    return out


def _check_batch_print_order(plates_by_batch, batches):
    """`_BATCH_PRINT_ORDER` is hand-maintained from docs/manual/print/README.md's
    "Print order" section — fail loudly instead of silently dropping/duplicating
    a batch if a new one is added there without updating this list."""
    known = set(plates_by_batch) | set(batches)
    listed = set(_BATCH_PRINT_ORDER)
    missing = known - listed
    extra = listed - known
    dupes = {b for b in _BATCH_PRINT_ORDER if _BATCH_PRINT_ORDER.count(b) > 1}
    if missing or extra or dupes:
        problems = []
        if missing:
            problems.append(f"missing from _BATCH_PRINT_ORDER: {sorted(missing)}")
        if extra:
            problems.append(f"in _BATCH_PRINT_ORDER but no such batch: {sorted(extra)}")
        if dupes:
            problems.append(f"listed more than once: {sorted(dupes)}")
        raise SystemExit(
            "build_printables.py: _BATCH_PRINT_ORDER is out of sync with "
            "slicer/plates.py / docs/manual/print/ — " + "; ".join(problems)
        )


def build_plate_plans_markdown():
    estimates = _load_estimates()
    plate_bins = _plate_bins()
    batches = _batch_files()

    plates_by_batch = {}
    for pid, spec in PLATES.items():
        plates_by_batch.setdefault(spec["batch"], []).append(pid)

    _check_batch_print_order(plates_by_batch, batches)

    asa = {pid: e for pid, e in estimates.items() if run_of(pid) == "asa"}
    bay = {pid: e for pid, e in estimates.items() if run_of(pid) == "bay"}
    petg = {pid: e for pid, e in estimates.items() if run_of(pid) == "petg"}
    total_hours = sum(h for _c, _n, h, _g in asa.values())
    grams_black = sum(g for c, _n, _h, g in asa.values() if c == "black")
    grams_accent = sum(g for c, _n, _h, g in asa.values() if c == "blue")
    petg_note = "".join(
        f"{pid} ({h:.1f} h, {g:.0f} g Jet Black PETG) prints with its batch, outside the run's totals. "
        for pid, (_c, _n, h, g) in petg.items())

    lines = [
        "# Plate plans",
        "",
        mascot.panel_html("gather"),   # screen only; extra.css hides it in @media print
        "",
        "_Generated by `scripts/build_printables.py` — do not hand-edit._",
        "",
        f"All **{len(asa)} plates** of the ASA run, **{total_hours:.1f} h**, **{grams_black:.0f} g Galaxy "
        f"Black + {grams_accent:.0f} g ASA Blue**, in print order (batches: "
        f"{' → '.join(b for b in _BATCH_PRINT_ORDER if b != 'B11')}), then B11, the bay ducting: "
        f"**{len(bay)} plates**, **{sum(h for _c, _n, h, _g in bay.values()):.1f} h**, "
        f"**{sum(g for _c, _n, _h, g in bay.values()):.0f} g Jet Black PETG V0**, outside the run's totals. "
        f"{petg_note}"
        "Every diagram is drawn from the committed PrusaSlicer "
        "project `slicer/plates/<id>.3mf` (`python3 slicer/build_plates.py --from-3mf`). "
        "For paper at the bench: [plate sort sheets](plate-sort-sheets.md).",
        "",
    ]

    for batch in _BATCH_PRINT_ORDER:
        path, title, text = batches[batch]
        rel = os.path.relpath(path, PRINT_DIR)
        lines.append(f"## Batch {batch} — [{title}]({rel})")
        lines.append("")
        load_steps = {m.group(2): m.group(1) for m in _LOAD_STEP_RE.finditer(text)}
        lines.append(f'<div class="plate-grid" markdown="1">')
        lines.append("")
        for pid in plates_by_batch.get(batch, []):
            colour, parts, hours, grams = estimates[pid]
            bin_list = ", ".join(plate_bins.get(pid, []))
            heading = load_steps.get(pid)
            if heading is None:
                raise SystemExit(f"build_printables.py: no Load step for plate {pid} in {path.name}")
            anchor = _toc_slugify(heading, "-")
            lines.append(f'<div class="plate-card" markdown="1">')
            lines.append("")
            lines.append(f"![Plate {pid} — sorting diagram](../manual/assets/plates/{pid}.png)")
            lines.append("")
            lines.append(
                f"**{pid}** · {colour} · {parts} parts · {hours:.1f} h · {grams:.0f} g · "
                f"bins: {bin_list} · [Load step]({rel}#{anchor})"
            )
            lines.append("")
            lines.append("</div>")
            lines.append("")
        lines.append("</div>")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def build_plate_review_markdown():
    """`## Plate review (B00.8)` — one checkbox per plate, appended to
    docs/print/checklists.md for Step B00.8 (docs/manual/print/B00-calibration-and-jigs.md):
    "Review every plate in PrusaSlicer, together". Never hand-write the 25 plate ids in the
    chapter — this is the generated list they tick against, batch/colour/material/sheet from
    `slicer/plates.py` (`run_of`), hours/grams from `slicer/estimates.csv` via `_load_estimates`,
    same sources `build_plate_plans_markdown` above reads."""
    estimates = _load_estimates()
    plates_by_batch: dict[str, list[str]] = {}
    for pid, spec in PLATES.items():
        plates_by_batch.setdefault(spec["batch"], []).append(pid)

    lines = [
        "## Plate review (B00.8)",
        "",
        "_Generated by `scripts/build_printables.py` from `slicer/plates.py` and "
        "`slicer/estimates.csv` — do not hand-edit. One box per plate for "
        "[Step B00.8](../manual/print/B00-calibration-and-jigs.md#step-b008-review-every-plate-in-prusaslicer-together): "
        "open it in PrusaSlicer 2.9.7, slice it, and check the slicer's time and grams "
        "against the figure here._",
        "",
    ]
    for batch in _BATCH_PRINT_ORDER:
        pids = plates_by_batch.get(batch, [])
        if not pids:
            continue
        lines.append(f"**Batch {batch}**")
        lines.append("")
        for pid in pids:
            colour, _parts, hours, grams = estimates[pid]
            asa = colour not in PETG_COLOURS
            material = "ASA" if asa else ("PETG V0" if colour == "petg" else "PETG")
            # sheet follows the material (00-slicer-setup § Print sheet): ASA satin, no glue
            sheet = ("satin sheet, no glue" if asa else
                     "satin sheet" if colour == "petg" else "textured sheet")   # PETG V0: index row 59
            # `colour` is "petg" for every B11 plate and "petgblack" for an ordinary-PETG plate
            # (B12-P1 on 2026-11-21/22; none now; slicer/plates.py's colour key doubles as its ini
            # selector) — both filaments are Jet Black.
            shown_colour = "black" if not asa else colour
            lines.append(
                f"- [ ] {pid} — {material}, {sheet}, {shown_colour} · "
                f"{hours:.1f} h · {grams:.0f} g"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


# ---------------------------------------------------------------------------
# JSON for the two client-side boards (R7). Both are read at runtime by
# docs/javascripts/boards.js; neither carries a hand-maintained list.
# ---------------------------------------------------------------------------

_STEP_HEAD_RE = re.compile(r"^#{2,3}\s*Step\s+([A-Za-z]?\d+[A-Za-z]?\.\d+)\b")
_FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")


def _step_ids(text):
    """Every step id in a chapter, in source order, ignoring fenced code
    (Ch 12's printer.cfg carries `## Step`-looking lines)."""
    ids, fence = [], None
    for line in text.splitlines():
        m = _FENCE_RE.match(line)
        if m:
            token = m.group(1)[0] * 3
            fence = None if fence and line.strip().startswith(fence) else (fence or token)
            continue
        if fence is not None:
            continue
        sm = _STEP_HEAD_RE.match(line)
        if sm:
            ids.append(sm.group(1))
    return ids


def build_progress_json():
    """Assembly chapters in build order: the progress key (`slug`, the same one
    progress.js uses), the step ids that have to be ticked for the chapter to
    count as finished, and the cumulative render to show once they are.

    Paths are relative to the site root, which is where docs/index.md sits."""
    chapters = []
    for path in _chapter_files():
        text = path.read_text(encoding="utf-8")
        number, title = _parse_header(text)
        if number is None:
            continue
        steps = _step_ids(text)
        if not steps:                      # Ch 15 / Ch 16 are reference pages
            continue
        render = CAD_DIR / f"ch-{number}-after.png"
        chapters.append({
            "number": number,
            "slug": path.stem.lower(),     # scripts/build_steps.py's chapter slug
            "title": title,
            "steps": steps,
            "image": (f"manual/assets/cad/{render.name}" if render.exists() else None),
        })
    if not chapters:
        raise SystemExit("build_printables.py: no assembly chapter carried a step heading")
    data = {"chapters": chapters}
    start = CAD_DIR / "ch-00-after.png"
    if start.exists():
        data["start"] = {"image": f"manual/assets/cad/{start.name}",
                         "title": "Before the first chapter"}
    return data


_SECTION_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
# | 1 | B00-P1 | 4.0 | black | day | #1 |
_RUN_ROW_RE = re.compile(
    r"^\|\s*(\d+)\s*\|\s*(B\d\d-P\d)\s*\|\s*([\d.]+)\s*\|\s*([A-Za-z]+)\s*\|"
    r"\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$",
    re.MULTILINE,
)
# | B00-P1 | 52 | | #1 | 748 |
_LEDGER_ROW_RE = re.compile(
    r"^\|\s*(B\d\d-P\d)\s*\|\s*(\d+)\s*\|[^|]*\|\s*([^|]+?)\s*\|\s*(\d+)\s*\|\s*$",
    re.MULTILINE,
)
_SPOOL_HEAD_RE = re.compile(r"[#AVJ]\d+")   # #1-#3 black, A1 accent, V1 B11's PETG V0, J1 ordinary PETG (unused)
# README sections that hold the schedule and ledger rows of the plates outside the ASA run,
# by plates.py run key, read only while a plate is in that run ("petg": B12-P1 on 2026-11-21/22,
# none now). One section may hold both tables (the row patterns cannot collide).
_OUTSIDE_SECTIONS = {"bay": ("B11 run schedule", "B11 spool ledger"),
                     "petg": ("B12-P1 — side spool frame (PETG)",) * 2}
# A batch chapter's gate is the bold one its **Prerequisites:** line names ("**Gate B passed**",
# "**Gate A**"); B11 names neither. The plate board shows it on the batch's first plate.
_PREREQ_RE = re.compile(r"^\*\*Prerequisites:\*\*(.*)$", re.MULTILINE)
_GATE_RE = re.compile(r"\*\*Gate ([AB])\b[^*]*\*\*")


def _readme_section(text, heading):
    """The body under a `## <heading>` up to the next `##`."""
    spans = [(m.start(), m.end(), m.group(1)) for m in _SECTION_RE.finditer(text)]
    for i, (start, end, title) in enumerate(spans):
        if title.strip().lower() == heading.lower():
            stop = spans[i + 1][0] if i + 1 < len(spans) else len(text)
            return text[end:stop]
    raise SystemExit(
        f"build_printables.py: {README.name} has no '## {heading}' section — "
        "the plate board reads its slot/spool/remaining columns from it"
    )


def _fail(problems):
    raise SystemExit(
        "build_printables.py: docs/manual/print/README.md no longer agrees with "
        "slicer/estimates.csv — " + "; ".join(problems)
    )


def _batch_gate(text):
    """'A', 'B' or None: the gate a batch chapter's Prerequisites line names in bold."""
    m = _PREREQ_RE.search(text)
    g = _GATE_RE.search(m.group(1)) if m else None
    return g.group(1) if g else None


def _milestones(plates):
    """plate id -> milestone text for the four moments the plate board celebrates (sweep
    G8-29), all derived from the run order: B00 off the bed (Gate A is next), the last
    accent-colour plate, the middle plate of the ASA run, and its last plate."""
    asa = [p for p in plates if p["run"] == "asa"]
    if not asa:
        return {}
    out = {}
    b00 = [p for p in asa if p["batch"] == "B00"]
    if b00:
        out[b00[-1]["id"]] = "B00 done: the first plate is off the bed. Gate A's cube is next."
    blue = [p for p in asa if p["colour"] == "blue"]
    if blue:
        out[blue[-1]["id"]] = "Blue day done: every accent part is printed."
    half = asa[(len(asa) + 1) // 2 - 1]
    out[half["id"]] = f"Halfway: plate {(len(asa) + 1) // 2} of {len(asa)}."
    out[asa[-1]["id"]] = f"Last ASA plate off the bed: all {len(asa)} plates of the run are done."
    return out


def build_plate_board_json():
    """The plates of the ASA run in run order, then B11's, for docs/print/plate-board.md.

    Hours, grams and colour are the CSV's (rounded the same additive way as every
    other page); slot, spool and predicted remaining come from README.md's two
    hand-written tables. Everything that can be cross-checked is, because those
    tables are edited by hand after a re-slice and a silent drift is exactly what
    the board would hide."""
    estimates = _load_estimates()
    batches = _batch_files()
    text = README.read_text(encoding="utf-8")

    run = {}
    outside = [k for k in _OUTSIDE_SECTIONS if any(run_of(p) == k for p in estimates)]
    schedules = ["Run schedule"] + [_OUTSIDE_SECTIONS[k][0] for k in outside]
    ledgers = ["Spool ledger"] + [_OUTSIDE_SECTIONS[k][1] for k in outside]
    for m in (m for sec in schedules for m in _RUN_ROW_RE.finditer(_readme_section(text, sec))):
        order, pid, hours, colour, slot, spool = m.groups()
        run[pid] = {"order": int(order), "hours": float(hours), "colour": colour,
                    "slot": slot, "spool": spool}
    ledger = {}
    for m in (m for sec in ledgers for m in _LEDGER_ROW_RE.finditer(_readme_section(text, sec))):
        pid, grams, spool, remaining = m.groups()
        ledger[pid] = {"grams": int(grams), "spool": spool.replace("*", "").strip(),
                       "remaining": int(remaining)}

    problems = []
    if set(run) != set(estimates):
        problems.append(f"run schedule parsed {sorted(set(run) ^ set(estimates))} "
                        "differently from the CSV")
    if set(ledger) != set(estimates):
        problems.append(f"spool ledger parsed {sorted(set(ledger) ^ set(estimates))} "
                        "differently from the CSV")
    if problems:
        _fail(problems)
    if sorted(r["order"] for r in run.values()) != list(range(1, len(run) + 1)):
        problems.append("the run schedule's # column is not 1..N")

    plates = []
    for pid in sorted(run, key=lambda p: run[p]["order"]):
        colour, _parts, hours, grams = estimates[pid]
        row, led = run[pid], ledger[pid]
        if row["hours"] != hours:
            problems.append(f"{pid}: run schedule says {row['hours']} h, CSV says {hours}")
        if row["colour"] != colour:
            problems.append(f"{pid}: run schedule says {row['colour']}, CSV says {colour}")
        if led["grams"] != grams:
            problems.append(f"{pid}: ledger says {led['grams']} g, CSV says {grams}")
        slot = "overnight" if hours >= OVERNIGHT_H else "day"
        run_key = run_of(pid)
        if not row["slot"].lower().startswith(slot):
            problems.append(f"{pid}: {hours} h is a {slot} plate, the run schedule "
                            f"calls it {row['slot']!r}")
        heads = [_SPOOL_HEAD_RE.search(s) for s in (row["spool"], led["spool"])]
        if not all(heads) or heads[0].group(0) != heads[1].group(0):
            problems.append(f"{pid}: run schedule spool {row['spool']!r} and ledger "
                            f"spool {led['spool']!r} are not the same spool")
        note = row["slot"][len(slot):].strip(" ()") if len(row["slot"]) > len(slot) else ""
        batch = pid[:3]
        if batch not in batches:
            problems.append(f"{pid}: no batch chapter for {batch}")
            continue
        path, title, batch_text = batches[batch]
        gate = _batch_gate(batch_text)
        if gate and not any(p["batch"] == batch for p in plates):
            note = " · ".join(n for n in (note, f"after Gate {gate}") if n)
        diagram = PLATE_DIAGRAMS / f"{pid}.png"
        if not diagram.exists():
            problems.append(f"{pid}: no sorting diagram at {diagram.relative_to(DOCS)}")
        plates.append({
            "id": pid,
            "batch": batch,
            "batch_title": title,
            "run": run_key,
            "hours": hours,
            "grams": grams,
            "colour": colour,
            "slot": slot,
            "note": note,
            "spool": row["spool"],
            "remaining": led["remaining"],
            # Relative to docs/print/plate-board.md's page URL (…/print/plate-board/).
            "diagram": f"../../manual/assets/plates/{pid}.png",
            "chapter": f"../../manual/steps/{path.stem.lower()}/",
        })
    if problems:
        _fail(problems)

    for pid, text in _milestones(plates).items():
        next(p for p in plates if p["id"] == pid)["milestone"] = text

    # One header line per run (sweep G8-24): the 20-plate ASA run and B11 are never summed.
    runs = []
    for p in plates:
        if not runs or runs[-1]["run"] != p["run"]:
            runs.append({"run": p["run"], "plates": 0, "hours": 0.0, "batches": []})
        r = runs[-1]
        r["plates"] += 1
        r["hours"] = round(r["hours"] + p["hours"], 1)
        if p["batch"] not in r["batches"]:
            r["batches"].append(p["batch"])
    for r in runs:
        ids = [p["id"] for p in plates if p["run"] == r["run"]]
        whole = all(run_of(pid) == r["run"] for pid in PLATES if pid[:3] in r["batches"])
        r["label"] = (f"{r['plates']}-plate run" if r["run"] == "asa"
                      else " + ".join(r["batches"]) if whole
                      else " + ".join(ids) + " (PETG)")   # part of a batch (B12-P1, 11-21/22)
        del r["batches"]

    # Every print-batch chapter with its step ids, for the board's "print run finished"
    # button (boards.js): it ticks these in progress.js's per-chapter stores.
    print_chapters = [
        {"slug": path.stem.lower(), "steps": ids}
        for path in _print_files()
        for ids in [_step_ids(path.read_text(encoding="utf-8"))] if ids
    ]
    # ...and the steps of every timeline row marked `*Done:*` in 00-index.md (row 14: the
    # Ch 00 steps finished before the build), so the same tap catches a new device up.
    import build_tonight
    for row in build_tonight._model()[1]:
        if row.get("done"):
            by_slug = {}
            for seg in row["segments"]:
                by_slug.setdefault(seg["chapter"], []).extend(seg["steps"])
            print_chapters += [{"slug": s, "steps": ids, "done_row": row["n"]}
                               for s, ids in by_slug.items()]

    return {
        "plates": plates,
        "runs": runs,
        "print_chapters": print_chapters,
        "totals": {
            "plates": len(plates),
            "hours": round(sum(p["hours"] for p in plates), 1),
            "overnight": sum(1 for p in plates if p["slot"] == "overnight"),
            # the ASA run alone (20 plates, 157.0 h); B11 is the remainder
            "run_plates": sum(1 for p in plates if p["run"] == "asa"),
            "run_hours": round(sum(p["hours"] for p in plates if p["run"] == "asa"), 1),
        },
    }



# ---------------------------------------------------------------- plate sort sheets
_SORT_MATERIAL = {"black": "Galaxy Black ASA, satin sheet", "blue": "ASA Blue, satin sheet",
                  "petg": "Jet Black PETG V0, satin sheet",
                  "petgblack": "Jet Black PETG, textured sheet"}
_SORT_CROP = 6            # px of diagram kept around the bed box
_COPIES_RE = re.compile(r"_x\d+$")
_SORT_DENSE_ABOVE = 18    # bin headings + part rows on one plate; above it the paper list shrinks
_sort_cache = {}          # plate id -> (3MF mtime, block html): `mkdocs serve` rebuilds stay fast


def _sort_plate_html(pid, spec, estimate):
    """One plate of the sort sheets, as a single raw-HTML line: the plate's sorting diagram cropped
    to the bed (the committed SVG, shown through an overflow-hidden box) and, beside it, the
    diagram's part numbers grouped by bin. Numbering and bins come from the same functions that
    draw the diagram (render_plate_bins), so sheet and diagram cannot disagree."""
    _plate, parts, warnings = rpb.load_plate(pid)
    if warnings:
        raise SystemExit("build_printables.py: plate sort sheets: " + "; ".join(warnings))
    rpb.number_parts(parts)
    by_bin = {}
    for stl, bin_id, nums_txt, nums in rpb.legend_rows(parts):
        by_bin.setdefault(bin_id, []).append((nums_txt, nums, stl))
    order = sorted(by_bin, key=lambda b: min(n for _t, ns, _s in by_bin[b] for n in ns))
    groups = []
    for bin_id in order:
        label = bins.BINS.get(bin_id, {}).get("label", "").replace("`", "")
        items = "".join(
            f"<li><b>{html.escape(txt)}</b><span>{html.escape(_COPIES_RE.sub('', Path(stl).stem))}"
            f"{' ×' + str(len(nums)) if len(nums) > 1 else ''}</span></li>"
            for txt, nums, stl in by_bin[bin_id])
        groups.append(
            f'<div class="sort-bin"><div class="sort-bin__hd">'
            f'<span class="sort-bin__chip" style="background:{rpb.bin_colour(bin_id)}"></span>'
            f"<b>{html.escape(bin_id)}</b><span class=\"sort-bin__label\">{html.escape(label)}</span>"
            f'<span class="sort-bin__box" aria-hidden="true">☐</span></div><ul>{items}</ul></div>')
    # Crop: the SVG is OUT_W px wide; show only the bed box plus a small border.
    x0, y0 = rpb.BED_OX - _SORT_CROP, rpb.BED_OY - _SORT_CROP
    w, h = rpb.BED_W + 2 * _SORT_CROP, rpb.BED_H + 2 * _SORT_CROP
    img_style = (f"width:{100 * rpb.OUT_W / w:.3f}%;margin-left:{-100 * x0 / w:.3f}%;"
                 f"margin-top:{-100 * y0 / w:.3f}%")
    colour, n_parts, hours, grams = estimate
    qc = ('<span class="sort-plate__qc">awaiting GUI review</span>'
          if spec.get("qc") == "pending" else "")
    # Raw HTML is not re-linked by MkDocs: the page is served at print/plate-sort-sheets/.
    # A long list (many bins, many rows) prints smaller so it fits its half page.
    rows = len(groups) + sum(len(v) for v in by_bin.values())
    dense = " sort-plate--dense" if rows > _SORT_DENSE_ABOVE else ""
    return (
        f'<section class="sort-plate{dense}" id="sort-{pid}"><div class="sort-plate__hd"><b>{pid}</b>'
        f"<span>Batch {spec['batch']} · {n_parts} part{'s' if n_parts != 1 else ''} · {hours:.1f} h · "
        f"{grams:.0f} g · {_SORT_MATERIAL[colour]}</span>{qc}"
        f'<span class="sort-plate__back">back of bed ↑</span></div>'
        f'<div class="sort-plate__row"><div class="sort-plate__bed" style="aspect-ratio:{w}/{h}">'
        f'<img src="../../manual/assets/plates/{pid}.svg" alt="Plate {pid}: the bed, parts numbered" '
        f'style="{img_style}"></div>'
        f'<div class="sort-plate__bins">{"".join(groups)}</div></div></section>')


def build_plate_sort_sheets_markdown():
    estimates = _load_estimates()
    plates_by_batch = {}
    for pid, spec in PLATES.items():
        plates_by_batch.setdefault(spec["batch"], []).append(pid)
    _check_batch_print_order(plates_by_batch, _batch_files())
    blocks = []
    for batch in _BATCH_PRINT_ORDER:
        for pid in plates_by_batch.get(batch, []):
            mtime = (rpb.PLATE_DIR / f"{pid}.3mf").stat().st_mtime
            key = (mtime, estimates[pid], PLATES[pid].get("qc"))
            if _sort_cache.get(pid, (None,))[0] != key:
                _sort_cache[pid] = (key, _sort_plate_html(pid, PLATES[pid], estimates[pid]))
            blocks.append(_sort_cache[pid][1])
    lines = [
        "# Plate sort sheets",
        "",
        # Screen-only, like the bin labels' intro: on paper the first sheet starts page 1.
        '<div class="sort-sheets-intro" markdown="1">',
        "",
        mascot.panel_html("gather"),
        "",
        "_Generated by `scripts/build_printables.py` from the committed plate 3MFs — do not hand-edit._",
        "",
        "The paper copy for the bench: one bed per plate with its parts numbered as on the "
        "[plate plans](plate-plans.md), and beside it which numbers go into which bin. Lift the "
        "parts off the bed bin by bin and tick each box. The back of the bed is at the top.",
        "",
        "Print on US Letter at 100 %, two plates to a page, in print order (the ASA run, then B11). "
        "After a plate is re-arranged, reprint its page: the numbers follow the positions on the bed.",
        "",
        "</div>",
        "",
    ]
    # Two plates per sheet; one raw-HTML line per sheet so Python-Markdown passes it through.
    for i in range(0, len(blocks), 2):
        lines.append(f'<div class="sort-sheet">{"".join(blocks[i:i + 2])}</div>')
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def _load_chapters():
    """Assembly chapters then print batches, each in file order — which is
    chapter order (00, 00a, 01 … 14) and print order (B00 … B10)."""
    chapters = []
    for paths in (_chapter_files(), _print_files()):
        for path in paths:
            text = path.read_text(encoding="utf-8")
            number, title = _parse_header(text)
            if number is None:          # print/README.md, 00-slicer-setup.md
                continue
            chapters.append((path, number, title, text))
    return chapters


def on_pre_build(config, **kwargs):
    PRINT_DIR.mkdir(parents=True, exist_ok=True)
    chapters = _load_chapters()
    checklists = (build_checklists_markdown(chapters).rstrip("\n") + "\n\n"
                  '<div class="print-page-break"></div>\n\n'
                  + build_plate_review_markdown())
    (PRINT_DIR / "checklists.md").write_text(checklists, encoding="utf-8")
    (PRINT_DIR / "bin-labels.md").write_text(
        build_bin_labels_markdown(chapters), encoding="utf-8"
    )
    (PRINT_DIR / "plate-plans.md").write_text(
        build_plate_plans_markdown(), encoding="utf-8"
    )
    (PRINT_DIR / "plate-sort-sheets.md").write_text(
        build_plate_sort_sheets_markdown(), encoding="utf-8"
    )
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for name, payload in (("build-progress.json", build_progress_json()),
                          ("plate-board.json", build_plate_board_json())):
        (DATA_DIR / name).write_text(
            json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    chapters = _load_chapters()
    print(build_checklists_markdown(chapters)[:2000])
    print("---")
    print(build_bin_labels_markdown(chapters)[:2000])
    print("---")
    print(build_plate_plans_markdown()[:2000])
    print("---")
    print(build_plate_review_markdown()[:2000])
    print("---")
    progress = build_progress_json()
    print(f"build-progress.json: {len(progress['chapters'])} chapters, "
          f"{sum(len(c['steps']) for c in progress['chapters'])} steps, "
          f"{sum(1 for c in progress['chapters'] if c['image'])} renders")
    board = build_plate_board_json()
    print(f"plate-board.json: {board['totals']}")
    print(json.dumps(board["plates"][:2], indent=1))
