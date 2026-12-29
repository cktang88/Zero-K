# Minotaur in Zero-K

[Pull request #6373](https://github.com/ZeroK-RTS/Zero-K/pull/6373) · [Original game files](https://github.com/cktang88/Zero-K/tree/49b9d2adf1f7aeb8c29401fd5837cd7ce5d60d95) · [Revised game files](https://github.com/cktang88/Zero-K/tree/25ad0ac24a0a5b815f683361ccc6ec615472d801)

**Original on the left, revised on the right.** The latest revision includes the mesh, a refreshed 512² diffuse atlas, a new 512² normal map and the unit definition that enables it. OpenAI Codex generated the geometry, UV edits, normal bake, Lua change, tests, capture automation and notes. OpenAI image generation revised the color atlas. Zero-K’s [AI policy](https://github.com/ZeroK-RTS/Zero-K/blob/master/ai_policy.md) prohibits generated media. This proposal requires an exception.

![Synchronized in-game rotation](orbit.gif)

Both runs use the same camera settings in local Zero-K skirmishes on Zion_v1 with Recoil 2026.11.08. The orbit covers 360° in 96 matched frames over 4.8 seconds. Capture helpers and gallery files are separate from the game changes.

## Gun mounts and front armor

The wider turret keeps its cast housings. Short steel collars with hard edges seat each recoil tube. The muzzle openings, red optics and fender ribs have separate geometry.

![Front view](front.png)

## Tracks and wheels

The revised sidewalls use a wider textured region with corrected normals. The outer tread lip follows all four animated track frames. The end hubs rotate with their sprockets.

![Side profile](side.png)

## Full recoil test

For this close-up only, a local test script holds one barrel at the 10-unit recoil limit from the unit script. This is a posed clearance check. The game PR leaves the firing animation unchanged.

![Joint at full retraction](recoil.png)

![Full retraction from the other side](recoil-far.png)

## Rear deck

The vent rails sit about 0.52 model units above the deck with both ends seated.

![Rear view](rear.png)

## Overhead

![View from above](overhead.png)

## Selected in game

![Minotaur selected in the HUD](game.png)

## Geometry and materials

| Geometry | Original | Revised | Ratio |
| --- | ---: | ---: | ---: |
| Vertices | 1,453 | 2,845 | 1.96× |
| Triangles | 1,224 | 2,364 | 1.93× |
| Vertices with one track frame visible | 1,309 | 2,605 | 1.99× |
| Triangles with one track frame visible | 1,104 | 2,184 | 1.98× |

The model preserves all 22 piece names, hierarchy, offsets and texture paths. Tests check triangle winding, UV area, barrel travel and the original team-color mask across every mip level. The new BC1 normal map adds 174,904 bytes including the DDS header. The existing material atlas is unchanged. The revised mesh applies to all graphics presets. Frame rate has not been benchmarked.
