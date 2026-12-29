# Minotaur in Zero-K

[Pull request #6373](https://github.com/ZeroK-RTS/Zero-K/pull/6373) · [Original game files](https://github.com/cktang88/Zero-K/tree/49b9d2adf1f7aeb8c29401fd5837cd7ce5d60d95) · [Revised game files](https://github.com/cktang88/Zero-K/tree/c0a5bc7f6a968966ea211d08c75ab7a08335cb68)

**Original on the left, revised on the right.** The latest revision includes the mesh, a refreshed 512² diffuse atlas, a new 512² normal map and the unit definition that enables it. OpenAI Codex generated the geometry, UV edits, normal bake, Lua change, tests, capture automation and notes. OpenAI image generation revised the color atlas. Zero-K’s [AI policy](https://github.com/ZeroK-RTS/Zero-K/blob/master/ai_policy.md) prohibits generated media. This proposal requires an exception.

![Synchronized in-game rotation](orbit.gif)

Both runs use the same camera settings in local Zero-K skirmishes on Zion_v1 with Recoil 2026.11.08. The orbit covers 360° in 96 matched frames over 4.8 seconds. Capture helpers and gallery files are separate from the game changes.

## Small silhouettes

These thumbnails scale down the same game captures to show which details remain readable at about 100 pixels across.

![Four small views per version](small.png)

## Shape without textures

These Blender renders use one plain material and the same lighting on both models. The game captures below use the actual game materials.

![Original and revised mesh with no textures](clay.png)

## Gun mounts and front armor

The new turret shell has a counterweight, recessed pivots, armored cheeks, a circular hatch and a raised sight. Short steel collars seat the recoil tubes. A sloped plate covers the nose between the fender ribs.

![Front view](front.png)

## Tracks and wheels

The revised sidewalls use a wider textured region with corrected normals. The outer tread lip follows all four animated track frames. The end hubs rotate with their sprockets.

![Side profile](side.png)

## Full recoil test

For this close-up only, a local test script holds one barrel at the 10-unit recoil limit from the unit script. This is a posed clearance check. The game PR leaves the firing animation unchanged.

![Joint at full retraction](recoil.png)

![Full retraction from the other side](recoil-far.png)

## Rear deck

The radiator sits in a lower bay between the two raised sections on each side. The rails rise 0.60 model units above the bay floor.

![Rear view](rear.png)

## Overhead

![View from above](overhead.png)

## Selected in game

![Minotaur selected in the HUD](game.png)

## Geometry and materials

| Geometry | Original | Revised | Ratio |
| --- | ---: | ---: | ---: |
| Vertices | 1,453 | 2,836 | 1.95× |
| Triangles | 1,224 | 2,250 | 1.84× |
| Vertices with one track frame visible | 1,309 | 2,596 | 1.98× |
| Triangles with one track frame visible | 1,104 | 2,070 | 1.88× |

The model preserves all 22 piece names, hierarchy, offsets and texture paths. Tests check triangle winding, UV area, barrel travel and the original team-color mask across every mip level. The new BC1 normal map adds 174,904 bytes including the DDS header. The existing material atlas is unchanged. The revised mesh applies to all graphics presets. Frame rate has not been benchmarked.
