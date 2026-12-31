# Strongbox: notes for AI agents

An assembly, not a single model. About 110 separate objects follow one control object through drivers. It holds no shape code of its own: every board, strap and fitting comes from another repository. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Strongbox.json` | The recipe: every setting, part and position. **This is the master** |
| `Strongbox.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Origin:** the **Strongbox** empty is on the ground, in the middle of the body. The front faces -Y. Move, turn or scale the box with it.
- **Lid pivot:** the lid turns on X around the hinge pins. In `Strongbox.blend` it is driven, so set Lid angle. In a ready-made version, rotate the empty: -110 degrees is fully open. Its `motion` property gives the limits.
- **The hasp** must be lifted before the lid opens, or its loop goes through the lock plate. Nothing enforces this. In a ready-made version, rotate **Hasp pivot** on X, within its `motion` limits. With the lid open, it can hang at 0.
- **The handles and keyhole cover** turn on Y, with **Left handle pivot**, **Right handle pivot** and **Cover pivot**. Their `motion` properties give the limits.
- **Collections:** Body timber, Body ironwork, Body nails, Fittings, Lid timber, Lid ironwork and Lid nails, all inside **Strongbox**.
- **Detail** is 1, 2 or 3 on the control. The recipe adds 1, because the parts store their Detail menus as 2, 3 and 4.
- **Materials** are set on each piece: `Oak`, `Oak end grain` and `Forged iron`. Other looks are in `ready_made` in the recipe, with `swap_materials`.
- **Pine and rosewood versions** have the same object and collection names as the oak ones, so they can replace each other.
- **The key fits:** with Cover swing at -95 degrees or so, place it with
  `key.matrix_world = lock.matrix_world @ Matrix.Translation((0, 0, 0.002)) @ Matrix.Rotation(math.pi / 2, 4, "Y")`.

## Known traps

- **Lid nails and ironwork** must stay in the Lid collections. The dirt looks at those collections, so a lid part in a Body collection would drag stains around as the lid opens.
- **The hasp is in Lid ironwork,** so the dirt on the front edge of the lid shifts slightly when it lifts.
- **The hasp and slot line up** because Loop position is .0535 + pin, and the slot and pocket are .045 above the keyhole. Change them together.
- **Keyhole sizes** are shared by the lock, inner plate, cutter and key. Change them together.
- **The hinges, hasp, handles and lock are split** in ready-made versions, so the moving part can turn with its pivot. In `Strongbox.blend` each is one object.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit `Strongbox.json`, then follow the shared guide. Check several sizes, open and closed, and look for gaps and collisions.
