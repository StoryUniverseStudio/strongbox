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

2. Open `Strongbox.blend`. It has no scripts inside.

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
| Detail | How fine the shapes are | 1 hero, 2 standard, 3 background |
| Shown | 0 hides the whole box | 0 or 1 |

**It opens at Standard.** Hero takes a few seconds to update, so set everything else first.

## Changing the wood or metal

Link or append the new material into `Strongbox.blend`. Switch the Outliner to **Blender File**, right-click the material to replace, and choose **ID Data > Remap Users**. Pick the new one, and the whole box changes. The adjustable box uses **Oak**, **Oak end grain** and **Forged iron**. For brass, turn **Staining** down to about 0.3 as well.

The pine and rosewood boxes are ready-made versions, below. Their materials are in [wood-pine](https://github.com/StoryUniverseStudio/wood-pine), [wood-rosewood](https://github.com/StoryUniverseStudio/wood-rosewood) and [brass](https://github.com/StoryUniverseStudio/brass).

Your material should use the UV map `UVMap`, where one unit is 1 metre and grain runs along U.

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Strongbox:Standard"`, or leave out `--make` to build everything.

| Level | Faces | Textures |
|---|---|---|
| Hero | About 2.68 million | 8K |
| Standard | About 106,000 | 4K |
| Background | About 7,200 | 1K |

Besides **Strongbox**, there are **Strongbox pine** and **Strongbox rosewood**: `--make "Strongbox pine:Standard"`.

- **To open the lid,** rotate the **Lid pivot** empty on X. -105° is fully open. The moving half of each hinge follows.
- **To lift the hasp,** rotate the **Hasp pivot** empty on X. Try -90°. Lift it before opening the lid.
- **To move the box,** move the **Strongbox** empty.
- **To swing a handle or the keyhole cover,** rotate its pivot empty on Y: **Left handle pivot**, **Right handle pivot** or **Cover pivot**.
- The size and bolt are fixed.

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.5.1/RECIPES.md).

![Hero, Standard and Background](images/detail-levels.jpg)

## Good to know

- **The dirt is live** in `Strongbox.blend`. It follows the ironwork, so moving a strap moves its stains. It's off at Background.
- **Number of nails:** this stays the same at every size, so on a very large chest you may want to add more.
- **Inside the lock** there is only the bolt that holds the hasp. Turning the key doesn't move it, so change **Locked** at the same time.

## The parts

This repository holds only the recipe for fitting the parts together. Each part has its own repository, where it can be used or improved.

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
| [stain-strength](https://github.com/StoryUniverseStudio/stain-strength) | 1.0.0 | Fades the stains for brass |

## Rebuilding it

You only need this if you change the design. It's described in one file, `Strongbox.json`, which lists the settings, the parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch strongbox --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "strongbox/Strongbox.json" --make adjustable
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

- **What the AI did:** wrote the recipe, the parts and the program that builds it, set up the materials, chose the textures, rendered the pictures and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Versions

- **3.2.1:** the hidden shapes that cut its holes no longer show when you link it into a scene. It looks and works the same as before
- **3.2.0:** the handles and keyhole cover can now move in ready-made versions, with their own pivots. In the adjustable file, it looks and works the same as before
- **3.1.0:** the recipe says where each part comes from. The tooltip of a setting with a fixed set of choices now lists them. Ready-made versions built from it record how far each moving part can go. It looks and works the same as before
- **3.0.0:** now built from a recipe, `Strongbox.json`, instead of its own scripts. Ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 2.2.0. The **Strongbox finish** node group is gone, so materials are changed another way. It looks the same
- **2.2.0:** `Strongbox.blend` links to its parts instead of holding copies, so it needs their folders beside it too. Settings can now be changed where it is linked into another file. New **Shown** setting, which hides everything. It looks the same as before
- **2.1.1:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **2.1.0:** adds pine and rosewood boxes, and the Staining setting
- **2.0.1:** adds asset.json, which lists the version and what this needs
- **2.0.0:** rebuilt from adjustable parts, with one control object, a working hasp and hinges, and three detail levels
- **1.0.0:** first version, in one fixed size

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this model for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).
