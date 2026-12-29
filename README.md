# Minotaur before and after

The original is on the left and the revised tank is on the right throughout. Both use the same two textures and 22 model pieces. [Zero-K PR #6373](https://github.com/ZeroK-RTS/Zero-K/pull/6373) changes only `Objects3d/correap.s3o`.

## In-game rotation

![Original and revised Minotaurs rotating in sync](orbit.gif)

The camera circles each tank once in 4.8 seconds. Each of the 96 frames pairs captures taken at the same camera angle, distance and field of view in separate local Zero-K matches on Zion_v1 using Recoil 2026.11.08.

## In-game screenshots

### Front armor, optics and barrel collars

![Front view, original left and revised right](front.png)

### Rear armor and cooling vents

![Rear view, original left and revised right](rear.png)

### Overhead

![Overhead view, original left and revised right](overhead.png)

### Selected in the game HUD

![Both Minotaurs selected in their respective games](game.png)

## Mesh budget

| Geometry | Original | Revised | Ratio |
| --- | ---: | ---: | ---: |
| Vertices | 1,453 | 2,653 | 1.83× |
| Triangles | 1,224 | 1,994 | 1.63× |
| Vertices with one track frame visible | 1,309 | 2,509 | 1.92× |
| Triangles with one track frame visible | 1,104 | 1,874 | 1.70× |

These are geometry counts. Frame rate was not benchmarked.

## Blender renders

These offline views use blue team colors and studio lighting. The recoil pose shows one barrel fully retracted.

![Three-quarter view in Blender](studio-front.jpg)
![Recoil and rear views in Blender](studio.jpg)

[Original source](https://github.com/cktang88/Zero-K/commit/49b9d2adf1f7aeb8c29401fd5837cd7ce5d60d95) · [Revised mesh](https://github.com/cktang88/Zero-K/commit/8f283d5d7382d284ca6a10eb7462b69282d70f43)

OpenAI Codex generated the additional geometry through a Python script, automated unit placement and camera movement in a test copy, and assembled these comparisons. The capture scripts are outside the game PR.
