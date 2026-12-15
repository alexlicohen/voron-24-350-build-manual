<div class="mascot-hero-wrap" data-mascot-wave="@mascot/mascot-base-front.svg">
<img class='mascot-hero off-glb' src='@mascot/mascot-base-front.svg' alt='Revali, facing the reader' width='200' height='200' loading='eager' decoding='async'>
</div>

# Voron 2.4 350 — Build Manual

**Where things stand (15 Dec 2026):** the kit is here and every plate is printed: the 33 ASA plates and the seven B11 bay-ducting plates. Left to print, only if needed: the nozzle scrubber (Ch 13 Part L, after measuring) and the B11 fallback plate. Items 1–3 below are done; the build starts at item 4. **On a new device, catch up first:** on the [plate board](print/plate-board.md) tap **Print run finished: mark everything**, which also ticks the Ch 00 steps finished before the build. [Tonight](manual/00-tonight.md) then starts at the kit check, Step 00.33.

## How to begin

```mascot
pose: kitday
caption: Cartons open, bins labelled, every plate printed. I planned it this way. Naturally.
```

1. **Now.** Read [slicer setup](manual/print/00-slicer-setup.md). Do the pre-kit steps of [Ch 00](manual/steps/00-before-you-start/index.md): what the kit supplies, tools, consumables, the flat reference and the bins (Steps 00.8–00.11); the Voron manual's front matter, the measurement log and the gating question (Steps 00.23–00.32). Do [Ch 00a — Mains safety](manual/steps/00a-mains-safety/index.md). Print the [bin labels](print/bin-labels.md).
2. **Pre-B00 checks, on the current Gen 1 belts.** [Step B00.0](manual/steps/b00-calibration-and-jigs/b00-0.md) (the one-time slicer wizard), then the [pre-B00 checks](manual/steps/b00-calibration-and-jigs/note-before-b00-belt-and-hot-bed-checks.md): a belt pluck check, then a hot first-layer check and the brim-gap ladder, each on its own project file, about two hours. The [hardware trays](manual/print/README.md#bench-prints-outside-the-plates) (PLA) print before B00. Then [B00](manual/steps/b00-calibration-and-jigs/index.md), Gate A and Gate B. Gate B's insert row is the insert practice (Steps 00.14–00.16): seven KADRICK inserts, set by the adult. Step 00.13 waits for kit day.
3. **Then every plate, B01 → B10,** with B11-P1 to P3 right after B07, in the [manual index](manual/00-index.md) timeline order. Sort each plate into its bins as it comes off the bed.
4. **The build, as lessons.** Start with the adult [kit check](manual/steps/00-before-you-start/00-33.md), then follow [Tonight](manual/00-tonight.md): Ch 00's Lessons 1 and 2 (name the fasteners, sort them into the trays), Lessons 3 and 4 (read the drawings, soak the rails), Ch 01, Lessons 5 and 6 (grease the rails, heat-set inserts), Ch 02 and on. Each prep step now sits right before the work that needs it; mains safety (Ch 00a) and the Pi setup (Ch 12 Part 1) come right before Ch 09. It is not the **Build** tab's chapter order: the [manual index](manual/00-index.md) timeline interleaves chapters (Ch 06b after Ch 13, and more), and every step's **Next** button follows it.

## How to proceed, every session

Open [Tonight](manual/00-tonight.md): it starts where your ticks stop. Pick the 30, 60 or 90-minute plan, tap its first step, work to the `Pause:` line, tick each step done. **Resume** on any chapter overview jumps to your first unticked step.

<div class="build-progress" data-build-progress="assets/build-progress.json"
     data-tonight="assets/tonight.json"
     data-mascot-empty="@mascot/mascot-print.svg"
     data-mascot-empty-alt="Revali watching a first layer">
  <img class="build-progress__img" alt="" hidden>
  <p class="build-progress__caption">Tick a chapter's steps and this shows the machine as it stands at the end of it.</p>
  <p class="build-progress__counts"></p>
</div>

[Skills](skills.md) lists what each finished session taught, one line per lesson.

## Keep your progress

The ticks live only in this browser on this device. Save them to a file now and then, and load that file to bring them back or to move them to another device.

<div class="progress-backup"></div>

This site consolidates the Voron 2.4 R2 Rev D+ 350 build into one Prusa-style manual. Five tabs across the top (behind ☰ on a phone), and the sidebar only ever shows the tab you are in: **Build** — the 16 assembly chapters, in build order; **Print** — [slicer setup](manual/print/00-slicer-setup.md), the 13 batches of the ASA run plus B11 (bay ducting), and the [plate plans](print/plate-plans.md), [checklists](print/checklists.md) and [bin labels](print/bin-labels.md); **Plan** — the [manual index](manual/00-index.md), the [Tonight](manual/00-tonight.md) planner, the [print plan](voron-print-plan.md) (batch order and dependencies) and the [instruction survey](voron-build-instructions-survey.md) (source docs and known deviations); **Reference** — [troubleshooting](manual/15-troubleshooting.md) and [glossary](manual/16-glossary.md).

!!! tip "Bench mode"
    Open <https://alexlicohen.github.io/voron-24-350-build-manual/> on the iPad (or the LAN URL printed by `scripts/serve.sh` when editing offline). Share → Add to Home Screen for a full-screen, app-like view. Tap the ☼ button in the header to keep the screen awake while you work — it re-arms automatically if the tab is backgrounded, though on iPadOS 16.4–18.3 it only holds inside Safari itself, not once added to the Home Screen (18.4+ fixes this); turn up Auto-Lock as a fallback on older iPadOS.

    **One page per step.** Every chapter has an overview page — time, sessions, and a thumbnail grid of its steps — and each step is its own page: the picture large, then Parts, Do, Check, and what you're looking at. Move with the big **prev / next** bar at the bottom, the **← →** keys, or a swipe. Each step page has a *done* toggle; ticks are shared with the chapter overview grid and with the whole-chapter page (linked from every overview as "Read the whole chapter on one page"), and **Resume** on an overview jumps to your first unticked step. Progress is per-device, in the browser, offline.

    Searching a bare step number (`10.58`) is faster than "Step 10.58"; step pages are indexed individually. [Tonight](manual/00-tonight.md) turns every chapter's `Time:` and `Pause:` lines — and every print plate's start — into a 30/60/90-minute session planner in the index's timeline order, generated fresh on every build and re-planned on each device from the steps and plates ticked there, with a "Before the kit" plan first; each segment links straight to its first step page. Those same `Pause:` lines mark the stopping points — where a sub-assembly is safe to leave and what not to do before walking away. Every step ends with a `Source:` line pinning it to the exact manual page, LDO doc or print-plan section it came from. The print section (see [print-ready checklists and bin labels](print/checklists.md)) has print-ready Checkpoint checklists and a bin-labels sheet — one label per bin (a chapter, or a sub-assembly such as a Z-drive corner), each listing the parts it should hold, its chapter and steps, and a QR code to that chapter's step overview — plus a bin map; every plate diagram in the print chapters shows which bin each part goes to as it comes off the bed. Print them for the garage bench where a tablet doesn't survive.
