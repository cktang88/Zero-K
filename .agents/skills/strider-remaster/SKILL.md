---
name: strider-remaster
description: Rebuild, retune and validate the seven playable land Strider meshes in this Zero-K fork. Use for S3O silhouette, armor, UV, weapon clearance and side-by-side visual reviews.
---

# Zero-K land Striders

Use this skill in the Zero-K checkout. It covers the seven mobile ground Striders in `units/striderhub.lua`. The profiles use measurements from a specific revision. Keep the source assets separate so a second run cannot stack detail on top of a previous pass.

## Rebuild from the repository root

Use Python 3.11 or 3.12 with NumPy 2 and python-fcl. The geometry builder needs only NumPy. Install the additional collision checker in a temporary environment. The commands below leave the working tree untouched.

```bash
set -eu
base=49b9d2adf1f7aeb8c29401fd5837cd7ce5d60d95
skill=.agents/skills/strider-remaster/scripts
work=$(mktemp -d)
python3 -m venv "$work/env"
py="$work/env/bin/python"
"$py" -m pip install -r "$skill/requirements.txt"
mkdir "$work/stock"
for unit in noruas catapult Bantha dante Detriment funnelweb scorpion; do
  git show "$base:Objects3d/$unit.s3o" > "$work/stock/$unit.s3o"
done
"$py" "$skill/build.py" "$work/stock" "$work/rebuilt"
"$py" "$skill/contacts.py" "$work/stock"
"$py" "$skill/clearance.py" "$work/stock" "$work/rebuilt"
```

For a single iteration, append a display name such as `Merlin` to the build and contact commands. The clearance suite needs all four weapon models it tests. Keep the base revision available in Git. If the source hash differs, inspect the new mesh and remap the corresponding profile before updating its reference hash.

## Design and review

| Unit | S3O stem | Preserve when adjusting geometry |
| --- | --- | --- |
| Ultimatum | noruas | Tall crest, asymmetric forearms and slim hips |
| Merlin | catapult | Twenty missile openings in each independently recognizable bank |
| Paladin | Bantha | Swept shoulder line, luminous visor and opening gun claws |
| Dante | dante | Low wedge nose, three ports on each forearm and jet outlets |
| Detriment | Detriment | Six recoiling barrels, AA elevation and face lasers |
| Funnelweb | funnelweb | Exposed leg gaps, pointed feet and shield emitters |
| Scorpion | scorpion | Five moving tail joints, stinger and two three-barrel claws |

1. Read the unit definition and animation script. Run `"$py" "$skill/s3.py" "$work/stock/catapult.s3o"` to inspect bind-pose bounds. Attach armor to the moving piece that carries it. Left and right naming varies across units.
2. Adjust the corresponding function in `roster.py`. Dimensions are in model units relative to the original bind pose. `Model.at` selects the piece and optional X mirror. `shell` joins cross sections to form chamfers, raised plates and recessed hubs. Leave emitter offsets and the unit definition alone for a cosmetic edit.
3. Pick existing atlas regions using the 320 by 320 reference grid in `model.py`. Inspect actual diffuse, team mask and shading channels. The TGA and DDS coordinate conventions differ. Funnelweb has no stock team mask. Preserve its cyan highlights. Keep replacement artwork scoped to the intended asset.
4. Rebuild and run all checks. Compare the result with the checked-in meshes using `cmp` when reproducing an existing version. For an intentional change, inspect the candidates before copying the approved S3Os into `Objects3d/`.
5. Inspect each pair at roughly 140 pixels across, then at full size. Give priority to the silhouette and team recognition. Look for repeated oversized shapes, unused black atlas regions, detached trim, obstructed weapons and joints that collide when posed. Review front, rear, overhead, profile and a complete turn. Retake both views when the camera or pose changes.

## Geometry-only and in-game captures

Run Blender 4 with Cycles from the same working directory to remove texture and lighting differences. The script omits effect and optional pieces for a consistent bind-pose comparison.

```bash
blender -b -t 4 --python-exit-code 1 -P "$skill/clay.py" -- "$work/stock" "$work/plain-stock"
blender -b -t 4 --python-exit-code 1 -P "$skill/clay.py" -- "$work/rebuilt" "$work/plain-revised"
```

For actual game views, see [the capture notes](references/capture.md). Keep capture helpers in a disposable local game copy and images on a separate gallery branch.

## What the checks cover

- The builder verifies the reference hashes, hierarchy, raw pivot offsets, texture references and preservation of every original vertex and index. It checks new face areas, normal direction, UV area, finite coordinates and maximum directional UV stretch. S3O quad primitives count as two triangles.
- Each model must stay within twice its source vertex and triangle totals. A second comparison excludes optional and effect-only pieces on both sides. This second count is a conservative test configuration, not a live GPU counter.
- The contact test checks for a connected path of intersecting surfaces to the original part on the same piece. It does not simulate every animation.
- The clearance suite checks 66 forward marker rays and the Detriment AA roof at 91 elevations. These are specific regression checks. They cannot establish frame rate, gameplay balance or clearance in every possible pose.

Read [the repository AI policy](../../../ai_policy.md) before proposing upstream changes. OpenAI Codex generated the profiles, scripts, geometry, UV placements, validation and documentation. Zero-K prohibits AI-generated media and requires human verification of assisted code. Keep that provenance visible.
