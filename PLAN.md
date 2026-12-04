# Plan

Open work only; what shipped is in the git log.

## Next: vertical bar ([#7](https://github.com/mug31/omarchy-tablet/issues/7))

The marketplace QML check warns `bar-widget-no-vertical-support`: `Panel.qml`
never reads `root.vertical`, `root.barSize` or `root.fixedEdge`, so on a left or
right bar the widget lays out as if the bar were horizontal. Warning only — it
does not block publication and nothing is broken on a horizontal bar.

1. **Bar icon.** Size the button against `root.barSize` when the bar is vertical
   instead of its own natural size. The shell's `Indicators.qml` and
   `Workspaces.qml` already branch on `root.vertical`.
2. **The panel.** It is a wide multi-column panel anchored to the icon. Decide
   whether it opens sideways on a vertical bar and how it clamps to the screen
   edge, or keeps opening as it does now. Settle this before writing code.
3. **The tablet diagram.** Drawn from real proportions in the Pen and Buttons
   tabs; check it survives a narrower panel.

Do not add a bare `root.vertical` reference just to silence the check. The layout
has to work on a vertical bar, or the warning stays.

Testing needs a vertical bar (`omarchy bar`), a different session state than the
usual setup here.

## Waiting on the marketplace

Verification of `f07edaa` is pending a maintainer decision on
[#16602](https://github.com/omacom/omarchy-plugin-marketplace/issues/16602):
`approved-and-verified`, plus `standard-installation-approved` to drop the
"Manual setup" status.

HANCORE-linux's 3 Dec review of `f07edaa` reported one Medium finding: the legacy
cleanup could move a `tablet.lua` it did not write and overwrite an existing
backup. Fixed in 0.5.3 and answered in that thread; the new HEAD needs its own
verification request before the catalog stops showing `Update unverified`.

The three areas he listed as incompletely reviewed on `9e91183` — native
input/compositor contracts, process cleanup, and producer/resource bounds
including the paste pipeline's termination — are still unanswered on
[#14397](https://github.com/omacom/omarchy-plugin-marketplace/issues/14397).

## Release note

While a verification request is open, pushing moves the observed upstream HEAD
and the catalog shows `Update unverified` until the new request is approved.
Batch work locally and push once the pending snapshot has landed.
