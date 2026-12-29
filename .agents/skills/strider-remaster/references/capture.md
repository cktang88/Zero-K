# Matched Recoil captures

Use two disposable copies of the same Zero-K development game and select only one at a time. The reference run used Recoil 2026.11.08, Zion_v1, a local skirmish with a Null AI opponent, team 0 under player control and sound disabled. Use the same start position and team color for both runs. Use the original S3Os for one run and the rebuilt set for the other.

1. In the test game copy only, install `spawn.lua` as `LuaRules/Gadgets/zz_preview.lua` and `camera.lua` as `LuaUI/Widgets/zz_preview.lua`. Disable the Autoquit widget in this local copy. The large starting army triggers early victory against Null AI. Set `initCloaked` to false in the test copies of the Ultimatum and Scorpion definitions so both are visible.
2. Run a fresh local match at 840 by 720 with advanced unit shading, shadows and a 2048 shadow map. Start with an empty screenshot directory and move the cursor into a corner. The gadget places all units on separated flat terrain. The camera pauses the simulation near frame 520 and hides the UI. It saves 40 PNGs for each unit by default. Each camera move settles for multiple rendered frames.
3. Confirm that the log shows 280 POSE lines. The batches are Ultimatum, Merlin, Paladin, Dante, Detriment, Funnelweb and Scorpion. Within each batch, zero-based frames 0 through 3 are front three-quarter, rear three-quarter, overhead and profile. Frames 4 through 39 rotate in 10-degree increments. Allow the last screenshot to finish saving before exiting.
4. Match by unit and angle. Inspect all frames at reduced size before encoding and compare the terrain in each pair. If a camera change outruns rendering or a unit is cropped, increase dwell time or distance for that unit and recapture both sets. Display stock on the left. A 12 fps animation takes three seconds per complete orbit.

The capture helpers never belong in the live gadget or widget directories of the distributed game.
