# Zero-K · Seven land Striders

Original on the left, revised on the right. Each row uses the same camera and simulation frame for both models. Open a unit below for its full rotation and four matching angles.

[Model branch](https://github.com/cktang88/Zero-K/tree/local/strider-detail) · [Seven asset changes](https://github.com/cktang88/Zero-K/commit/33802be3a9ed46d4026eb2729d0f415bb16a3318) · [Rebuild and review skill](https://github.com/cktang88/Zero-K/tree/33802be3a9ed46d4026eb2729d0f415bb16a3318/.agents/skills/strider-remaster) · [Test results](validation.txt)

![Seven original and revised Striders in the game](game.jpg)

## Mesh budget

| Unit | Original vertices | Revised vertices | Original triangles | Revised triangles |
| --- | ---: | ---: | ---: | ---: |
| [Ultimatum](#ultimatum) | 3,764 | 6,764 | 2,030 | 3,926 |
| [Merlin](#merlin) | 5,360 | 9,840 | 4,000 | 6,624 |
| [Paladin](#paladin) | 10,550 | 16,930 | 8,688 | 12,736 |
| [Dante](#dante) | 2,740 | 5,404 | 2,107 | 3,883 |
| [Detriment](#detriment) | 13,815 | 23,359 | 10,012 | 16,640 |
| [Funnelweb](#funnelweb) | 9,924 | 17,610 | 9,813 | 15,409 |
| [Scorpion](#scorpion) | 2,736 | 5,240 | 1,653 | 3,077 |
| **Total** | **48,889** | **85,147** | **38,303** | **62,295** |

All seven use their original textures and rig. New geometry uses UVs from each unit’s existing atlas. The model branch applies across graphics presets. The totals include optional and effect pieces. Each mesh also stays below the 2× limit with those pieces excluded. Frame rate has not been benchmarked.

## Geometry

These Blender renders use the same material on both sides so the changes in shape are easier to see. The models are in their bind poses with effect and optional parts hidden.

![Original and revised Striders with plain materials](clay.jpg)

## In-game rotations

### Ultimatum

The new visor and chest plate sit beneath the tall crest. Layered gauntlets and knee plates give the limbs more weight.

[Large comparison](Ultimatum-front.jpg) · [Four in-game angles](Ultimatum-views.jpg) · [Plain geometry](Ultimatum-mesh.jpg)

![Ultimatum original and revised in a complete rotation](Ultimatum.gif)

### Merlin

Ribbed launcher frames, side hubs and raised rails surround the two banks of twenty missile openings.

[Large comparison](Merlin-front.jpg) · [Four in-game angles](Merlin-views.jpg) · [Plain geometry](Merlin-mesh.jpg)

![Merlin original and revised in a complete rotation](Merlin.gif)

### Paladin

Swept shoulder plates frame the visor and chest core. Layered greaves follow the movement of the lower legs.

[Large comparison](Paladin-front.jpg) · [Four in-game angles](Paladin-views.jpg) · [Plain geometry](Paladin-mesh.jpg)

![Paladin original and revised in a complete rotation](Paladin.gif)

### Dante

A vented prow and twin jet housings reinforce the wedge profile. The arm guards leave all six forearm ports exposed.

[Large comparison](Dante-front.jpg) · [Four in-game angles](Dante-views.jpg) · [Plain geometry](Dante-mesh.jpg)

![Dante original and revised in a complete rotation](Dante.gif)

### Detriment

Heat sinks and broad shoulder shells sit above six banded barrel sleeves. The head armor leaves room for the face lasers and elevating AA weapon.

[Large comparison](Detriment-front.jpg) · [Four in-game angles](Detriment-views.jpg) · [Plain geometry](Detriment-mesh.jpg)

![Detriment original and revised in a complete rotation](Detriment.gif)

### Funnelweb

Segmented plates follow the carapace and the leg joints. The gaps between the limbs and the cyan emitter accents remain visible.

[Large comparison](Funnelweb-front.jpg) · [Four in-game angles](Funnelweb-views.jpg) · [Plain geometry](Funnelweb-mesh.jpg)

![Funnelweb original and revised in a complete rotation](Funnelweb.gif)

### Scorpion

Overlapping scales follow the segmented tail to a tapered stinger. The claws and knee joints have individual guards.

[Large comparison](Scorpion-front.jpg) · [Four in-game angles](Scorpion-views.jpg) · [Plain geometry](Scorpion-mesh.jpg)

![Scorpion original and revised in a complete rotation](Scorpion.gif)

## How these were made

Recoil 2026.11.08 on Zion_v1, paused at simulation frame 521. The two runs use the same test setup, team, positions, camera, advanced shading and shadows. Test helpers hide the UI and keep the units visible. The orbits use 36 frames at 10° intervals. The separate four-view sheets show front, rear, overhead and profile angles.

The rebuild checks the original piece hierarchy, offsets, material references, vertices and indices. The contact test found no detached additions among 504 solids. The weapon checks cover 66 forward rays across four units and 91 elevations of Detriment’s AA mount. They do not cover every movement or combat animation.

OpenAI Codex generated the added geometry and UV placements, wrote the scripts and documentation, and ran the captures, automated checks and AI reviews. The original models and textures belong to their respective authors. See [the project credits and licenses](https://github.com/cktang88/Zero-K/blob/33802be3a9ed46d4026eb2729d0f415bb16a3318/legal.txt). This is a fork experiment. [Zero-K’s upstream policy](https://github.com/ZeroK-RTS/Zero-K/blob/master/ai_policy.md) prohibits AI-generated media.
