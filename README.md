# Strongbox

A small iron-bound oak strongbox and its key, in the style of the early 1800s. Modelled in Blender for 4K close-ups.

![The strongbox, closed, with its key](images/strongbox-4k.jpg)

| | |
|---|---|
| ![Lock](images/lock.jpg) | ![Open](images/open.jpg) |
| ![Handle and corner](images/end.jpg) | ![Back and hinges](images/back.jpg) |

## The model

- **Size:** about 46 × 28 × 20 cm, modelled at real-world scale in metres
- **Detail:** 124 separate mesh objects and about 2.6 million faces
- **Parts:** every board, strap, nail, hinge piece and handle is its own object
- **Made with:** Blender 5.3, with materials set up for Cycles

## How to use it

1. Download or clone the whole repository, and keep the `maps` folder beside `Strongbox.blend`.
2. Open `Strongbox.blend`, or append the `Strongbox` collection into your own scene.
3. To open the lid, rotate the `Lid pivot` empty on X. `-105°` is fully open.
4. To move the whole box, move the `Strongbox` empty. The key has its own empty, `Key`.

The file contains no lights or camera, so add your own before rendering.

The grime and staining are stored in the mesh as attributes (`wear`, `cavity`, `grime`, `stain` and `rustrun`), and the materials read them. Keep them if you edit or export the model.

## Textures

All three texture sets were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Iron | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |
| Boards | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

The image files in `maps` are unchanged. Their colours are adjusted inside the Blender materials.

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This model was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python script that generates the geometry, UVs, wear, grime and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target, and reviewed and approved the result.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this model for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).
