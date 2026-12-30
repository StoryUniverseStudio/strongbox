# Strongbox

An adjustable iron-bound strongbox with a working lid, hinges, handles, hasp and lock, and a key that fits, in the style of the early 1800s. Made in Blender.

![The strongbox, closed, with its key](images/preview.jpg)

| | |
|---|---|
| ![The key in the lock](images/lock.jpg) | ![Open](images/open.jpg) |
| ![The hasp lifted off the lock](images/hasp.jpg) | ![Three sizes from the same file](images/sizes.jpg) |
| ![Handle and corner irons](images/end.jpg) | ![Back and hinges](images/back.jpg) |

![Pine and iron, oak and iron, and rosewood and brass](images/woods.jpg)

| | |
|---|---|
| ![The pine chest](images/pine.jpg) | ![The rosewood chest](images/rosewood.jpg) |

- **Three looks:** oak or pine with iron, and rosewood with brass
- **One control object:** change the size, open the lid or lift the handles from one place
- **Everything stays separate:** each board, strap and nail is its own object, so you can select, swap or remove it
- **Real geometry:** grain, hammer marks, worn edges and dents are modelled, not painted on
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

1. The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

   ```
   git clone https://github.com/StoryUniverseStudio/asset-format
   git clone https://github.com/StoryUniverseStudio/strongbox
   python3 asset-format/asset_tool.py fetch strongbox
   ```

   The ready-made boxes only need the materials for their look:

   | Look | Materials |
   |---|---|
   | Oak | [wood-oak](https://github.com/StoryUniverseStudio/wood-oak) and [forged-iron](https://github.com/StoryUniverseStudio/forged-iron) |
   | Pine | [wood-pine](https://github.com/StoryUniverseStudio/wood-pine) and [forged-iron](https://github.com/StoryUniverseStudio/forged-iron) |
   | Rosewood | [wood-rosewood](https://github.com/StoryUniverseStudio/wood-rosewood) and [brass](https://github.com/StoryUniverseStudio/brass) |

2. Open one of the files below.

| File | Use it for |
|---|---|
| `Strongbox.blend` | Changing the size or the materials, or animating every part |
| `Strongbox - Hero.blend` | A fixed 46 cm box for close-ups |
| `Strongbox - Standard.blend` | The same box for normal shots |
| `Strongbox - Background.blend` | The same box for backgrounds |
| `Strongbox pine - ....blend` | The pine box, at the same three levels |
| `Strongbox rosewood - ....blend` | The rosewood box, at the same three levels |

**Keep the pine and rosewood files beside the oak ones.** They hold no shapes of their own. They use the ones in the oak files, with other materials. Blender may warn that the oak materials are missing. You can ignore that, because these boxes don't use them.

To use it in your own scene, link or append the **Strongbox** collection. The **Key** is a separate collection.

Made and tested in Blender 5.3. Older versions haven't been tested.

## Settings

In `Strongbox.blend`, select the **Strongbox** empty, the small cube outline in the middle. Its settings are under **Object Properties > Custom Properties**.

| Setting | What it does | Range |
|---|---|---|
| Length, Depth, Height | Resizes the boards and straps, and moves every fitting to match. Boards and ironwork keep their thickness | 40-160, 27-90 and 22-90 cm |
| Lid angle | Opens the lid, and the hinges with it | 0 to 110° |
| Hasp angle | Lifts the hasp off the lock. Do this before opening the lid | 0 to 255° |
| Locked | 1 slides the bolt through the hasp's loop, and 0 lets it go | 0 to 1 |
| Handle swing | 0 hangs down | 0 to 180° |
| Cover swing | Moves the keyhole cover. 90° clears the hole | -180 to 180° |
| Staining | How much the metal has stained the wood. Use 1 for iron and about 0.3 for brass | 0 to 1 |
| Detail | 1 Hero, 2 Standard, 3 Background | 1 to 3 |
| Shown | 0 hides the whole box | 0 or 1 |

**It opens at Standard.** Hero takes a few seconds to update, so set everything else first.

## Changing the wood or metal

Every piece shares one node group called **Strongbox finish**. Select any piece, open that group in the Geometry Nodes editor, and choose a different material in **Wood**, **End grain** or **Metal**. The whole box changes. For brass, turn **Staining** down to about 0.3 as well.

The materials used for the other looks are in [wood-pine](https://github.com/StoryUniverseStudio/wood-pine), [wood-rosewood](https://github.com/StoryUniverseStudio/wood-rosewood) and [brass](https://github.com/StoryUniverseStudio/brass).

Your material should use the UV map `UVMap`, where one unit is 1 metre and grain runs along U.

## Ready-made files

- **To open the lid,** rotate the **Lid pivot** empty on X. -105° is fully open. The moving half of each hinge follows.
- **To lift the hasp,** rotate the **Hasp pivot** empty on X. Try -90°. Lift it before opening the lid.
- **To move the box,** move the **Strongbox** empty.
- The size, handles, keyhole cover and bolt are fixed.

| Level | Faces | Textures |
|---|---|---|
| Hero | About 2.68 million | 8K |
| Standard | About 106,000 | 4K |
| Background | About 7,200 | 1K |

![Hero, Standard and Background](images/detail-levels.jpg)

## Good to know

- **The dirt is live** in `Strongbox.blend`. It follows the ironwork, so moving a strap moves its stains. It's off at Background.
- **Number of nails:** this stays the same at every size, so on a very large chest you may want to add more.
- **Inside the lock** there is only the bolt that holds the hasp. Turning the key doesn't move it, so change **Locked** at the same time.

## The parts

This repository holds only the instructions for fitting the parts together. Each part has its own repository, where it can be used or improved.

| Repository | Version | Used here |
|---|---|---|
| [wooden-board](https://github.com/StoryUniverseStudio/wooden-board) | 1.4.0 | 10 boards for the box, 4 for the lid |
| [metal-sheet](https://github.com/StoryUniverseStudio/metal-sheet) | 1.2.2 | The plate behind the lock |
| [metal-strap](https://github.com/StoryUniverseStudio/metal-strap) | 1.3.0 | 2 body straps, 2 lid straps and 8 corner irons |
| [metal-hinge](https://github.com/StoryUniverseStudio/metal-hinge) | 1.1.0 | 2 hinges |
| [metal-hasp](https://github.com/StoryUniverseStudio/metal-hasp) | 1.1.0 | The hasp |
| [metal-handle](https://github.com/StoryUniverseStudio/metal-handle) | 1.1.0 | 2 handles |
| [metal-lock](https://github.com/StoryUniverseStudio/metal-lock) | 1.2.0 | The lock, and the cutters that make room for it |
| [metal-key](https://github.com/StoryUniverseStudio/metal-key) | 1.1.0 | The key |
| [metal-fastener](https://github.com/StoryUniverseStudio/metal-fastener) | 1.0.3 | 76 nails |
| [wood-oak](https://github.com/StoryUniverseStudio/wood-oak) | 1.0.5 | The oak timber |
| [wood-pine](https://github.com/StoryUniverseStudio/wood-pine) | 1.0.2 | The pine timber |
| [wood-rosewood](https://github.com/StoryUniverseStudio/wood-rosewood) | 1.0.2 | The rosewood timber |
| [forged-iron](https://github.com/StoryUniverseStudio/forged-iron) | 1.1.3 | The ironwork |
| [brass](https://github.com/StoryUniverseStudio/brass) | 1.0.2 | The brass on the rosewood box |
| [weathering](https://github.com/StoryUniverseStudio/weathering) | 1.1.1 | The dirt around the ironwork |

## Rebuilding the files

The scripts are in `source`. Clone all the repositories above into folders beside this one, then run this from here:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

## Textures

All the texture sets were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Iron | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |
| Brass | Metal 048 C | [ambientCG](https://ambientcg.com/a/Metal048C) | | [8K JPG](https://ambientcg.com/get?file=Metal048C_8K-JPG.zip) |
| Oak boards | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Pine boards | Wood 098 | [ambientCG](https://ambientcg.com/a/Wood098) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-098) | [8K JPG](https://ambientcg.com/get?file=Wood098_8K-JPG.zip) |
| Rosewood boards | Wood 067 | [ambientCG](https://ambientcg.com/a/Wood067) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-067) | [8K JPG](https://ambientcg.com/get?file=Wood067_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

The image files are in the material repositories, not here.

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and needed repositories are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Made with AI assistance

This model was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that build the parts and fit them together, set up the materials, chose the textures, rendered the pictures and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Versions

- **2.2.0:** `Strongbox.blend` links to its parts instead of holding copies, so it needs their folders beside it too. Settings can now be changed where it is linked into another file. New **Shown** setting, which hides everything. It looks the same as before
- **2.1.1:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **2.1.0:** adds pine and rosewood boxes, and the Staining setting
- **2.0.1:** adds asset.json, which lists the version and what this needs
- **2.0.0:** rebuilt from adjustable parts, with one control object, a working hasp and hinges, and three detail levels
- **1.0.0:** first version, in one fixed size

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this model for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).
