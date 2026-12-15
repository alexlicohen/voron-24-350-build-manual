# Plate board

The 33 plates of the ASA run in run order, then the seven PETG V0 plates of B11 (the bay ducting, outside the run's 177.4 h; P1–P3 and P6 print after B07), one tile each: hours, grams, filament, whether it is a day plate or an overnight one, the spool it comes off and what should be left on that spool afterwards. Tap **Printed** when it leaves the bed and **Sorted** once the parts are in their bins. The first plate you have not printed is marked *next*, and the header keeps the running count, the hours still to go and the spool you should have loaded.

Ticks are per device, in this browser, and separate from the step ticks in the Build tab. On a device that was not at the printer, **Print run finished: mark everything** sets every plate printed and sorted and ticks every step finished before the build (the print chapters and Ch 00's *Already done* section) in one tap. The numbers are the ones in [print/README](../manual/print/README.md) and `slicer/estimates.csv`; the diagram behind each thumbnail is the same one the batch chapter shows at its Load step. All the diagrams on one page: [plate plans](plate-plans.md).

<div class="plate-board" data-plate-board="../../assets/plate-board.json"
     data-mascot-panel="@mascot/mascot-print.svg"
     data-mascot-panel-alt="Revali watching a first layer"
     data-mascot-next="@mascot/mascot-badge.svg" markdown="1">

The board needs JavaScript. Without it, the same plates and their bins are on the [plate plans](plate-plans.md) page, and the run schedule and spool ledger are in [print/README](../manual/print/README.md).

</div>
