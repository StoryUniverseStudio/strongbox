"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs these repositories in folders beside this one: brass, forged-iron, metal-fastener, metal-handle, metal-hasp, metal-hinge, metal-key,
metal-lock, metal-sheet, metal-strap, weathering, wood-oak, wood-pine, wood-rosewood and wooden-board.
Change the layout in strongbox.py. Don't edit the ready-made files by hand.
"""
import bpy, bmesh, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import strongbox as model
BESIDE = os.path.dirname(os.path.dirname(HERE))
PARTS = {'wooden-board/Wooden board': ['Wooden board'], 'metal-strap/Metal strap': ['Metal strap'], 'metal-hinge/Metal hinge': ['Metal hinge'], 'metal-handle/Metal handle': ['Metal handle'], 'metal-hasp/Metal hasp': ['Metal hasp'], 'metal-lock/Metal lock': ['Metal lock', 'Keyhole cutter', 'Pocket cutter'],
         'metal-key/Metal key': ['Metal key'], 'metal-sheet/Metal sheet': ['Metal sheet'], 'metal-fastener/Metal fastener': ['Metal fastener'], 'weathering/Weathering': ['Contact grime', 'Nail rust']}

# The other chests hold no shapes. They link the shapes in the oak files, and only choose other materials and how stained the wood is
LOOKS = {'pine': ('wood-pine/Pine wood', 'Pine', 'forged-iron/Forged iron', 'Forged iron', 1.), 'rosewood': ('wood-rosewood/Rosewood', 'Rosewood', 'brass/Aged brass', 'Aged brass', .3)}


def load(base, path, kind, names, link):
    path = os.path.join(base, path + '.blend')
    if not os.path.exists(path): sys.exit(f'Missing {os.path.basename(path)}. Clone its repository into a folder beside this one.')
    with bpy.data.libraries.load(path, link=link) as (src, dst): setattr(dst, kind, list(names))
    return dict(zip(names, getattr(dst, kind)))


def fresh(textures):   # textures: '' for full size, or ' - 4K' or ' - 1K'
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; s.unit_settings.length_unit = 'MILLIMETERS'; parts = {}
    for path, names in PARTS.items(): parts |= load(BESIDE, path, 'node_groups', names, True)   # linked, so a part is only stored once
    near = os.path.dirname(OUT)   # materials stay linked, so the pictures are only stored once
    wood = load(near, 'wood-oak/Oak wood' + textures, 'materials', ['Oak', 'Oak end grain'], True); iron = load(near, 'forged-iron/Forged iron' + textures, 'materials', ['Forged iron'], True)
    return s, *model.build(parts, {'Wood': wood['Oak'], 'End grain': wood['Oak end grain'], 'Metal': iron['Forged iron']}, s)


def drop_unused(): bpy.data.orphans_purge(do_recursive=True); [bpy.data.libraries.remove(x) for x in list(bpy.data.libraries) if not x.users_id]
def save(name): bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


def wrong_drivers(): return [o.name for o in bpy.data.objects if o.animation_data for f in o.animation_data.drivers if not f.driver.is_valid or not f.driver.is_simple_expression]


only = os.environ.get('ONLY', 'adjustable Hero Standard Background pine rosewood').split()   # to rebuild just some of the files
if 'adjustable' in only:
    s, box, pivot, key, root = fresh(''); bpy.context.view_layer.update(); bad = wrong_drivers()
    if bad: sys.exit(f'Broken drivers: {bad}')
    root.asset_mark(); key.users_collection[0].asset_mark(); save('Strongbox')

for level, number, textures in (('Hero', 1, ''), ('Standard', 2, ' - 4K'), ('Background', 3, ' - 1K')):
    if level not in only: continue
    s, box, pivot, key, root = fresh(textures); box['Detail'] = number; box.update_tag(); bpy.context.view_layer.update()
    objects = [o for o in bpy.data.objects if o.type == 'MESH' and not o.hide_render]; hinges = [o for o in objects if o.name.startswith('Hinge')]
    def shape(o): return bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()), preserve_all_data_layers=True, depsgraph=bpy.context.evaluated_depsgraph_get())
    baked = {o: shape(o) for o in objects}
    # part of each hinge has to follow the lid, and part of the hasp has to lift, so find which points move
    moves = {}
    for setting, group in (('Lid angle', hinges), ('Hasp angle', [bpy.data.objects['Hasp']])):
        box[setting] = .5; box.update_tag(); bpy.context.view_layer.update()
        for o in group: moves[o] = [(a.co - b.co).length > 1e-6 for a, b in zip(baked[o].vertices, shape(o).vertices)]
        box[setting] = 0.
    box.update_tag(); bpy.context.view_layer.update(); at = {o: o.matrix_basis.copy() for o in [*objects, pivot]}
    for n in ('Keyhole cutter', 'Pocket cutter'): bpy.data.objects.remove(bpy.data.objects[n])
    for o in [*objects, pivot]:
        o.animation_data_clear(); o.modifiers.clear(); o.matrix_basis = at[o]
    hasp = bpy.data.objects['Hasp']; lift = bpy.data.objects.new('Hasp pivot', None); lift.empty_display_type = 'ARROWS'; lift.empty_display_size = .03; root.objects.link(lift); lift.parent = pivot; lift.location = at[hasp].translation; lift_at = lift.matrix_basis.copy()
    for o in moves:
        half = bpy.data.objects.new(o.name + (', swinging half' if o == hasp else ', lid half'), baked[o].copy()); o.users_collection[0].objects.link(half)
        half.parent = lift if o == hasp else pivot; half.matrix_basis = (lift_at if o == hasp else at[pivot]).inverted() @ at[o]
        for part, mesh, keep in ((o, baked[o], False), (half, half.data, True)):
            bm = bmesh.new(); bm.from_mesh(mesh); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[v for v, m in zip(bm.verts, moves[o]) if m != keep], context='VERTS'); bm.to_mesh(mesh); bm.free(); baked[part] = mesh
    for n in list(box.keys()): del box[n]
    same = {}; total = 0
    for o, me in baked.items():
        kept = [i for i, m in enumerate(me.materials) if m]; mats = [me.materials[i] for i in kept]; index = [kept.index(p.material_index) for p in me.polygons]   # drop the empty slot
        me.materials.clear()
        for m in mats: me.materials.append(m)
        me.polygons.foreach_set('material_index', index); me.name = o.name; bm = bmesh.new(); bm.from_mesh(me); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); vol = bm.calc_volume(signed=True); bm.free(); total += len(me.polygons)
        if gaps or vol <= 0: print('OPEN', level, o.name, gaps, vol)
        print('BAKED', level, o.name, len(me.polygons), 'faces, gaps', gaps, 'ok' if not gaps and vol > 0 else 'FAULTY')
        k = (len(me.vertices), tuple(round(c * 1e6) for v in me.vertices[:200] for c in v.co), len(me.polygons)); o.data = same.setdefault(k, me)   # identical nails share one mesh
    for m in [m for m in bpy.data.materials if not m.library]: bpy.data.materials.remove(m)
    for g in list(bpy.data.node_groups):
        if not g.library: bpy.data.node_groups.remove(g)
    drop_unused(); root.asset_mark(); key.users_collection[0].asset_mark(); save('Strongbox - ' + level); print('LEVEL', level, len(baked), 'objects', total, 'faces', len(same), 'shapes')

for look, (wood, name, metal, metal_name, stained) in LOOKS.items():
    if look not in only: continue
    for level, textures in (('Hero', ''), ('Standard', ' - 4K'), ('Background', ' - 1K')):
        bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; s.unit_settings.length_unit = 'MILLIMETERS'; base = 'Strongbox - ' + level; near = os.path.dirname(OUT)
        for c in load(OUT, base, 'collections', ['Strongbox', 'Key'], False).values(): s.collection.children.link(c); c.asset_mark()
        objects = [o for o in bpy.data.objects if o.type == 'MESH']; shapes = load(OUT, base, 'meshes', sorted({o.data.name for o in objects}), True)
        wm = load(near, wood + textures, 'materials', [name, name + ' end grain'], True); mm = load(near, metal + textures, 'materials', [metal_name], True)
        new = {'Oak': wm[name], 'Oak end grain': wm[name + ' end grain'], 'Forged iron': mm[metal_name]}; copies = {o.data for o in objects}
        for o in objects:
            o.data = shapes[o.data.name]
            for slot, m in zip(o.material_slots, o.data.materials): slot.link = 'OBJECT'; slot.material = new[m.name]
        box = bpy.data.objects['Strongbox']
        if stained < 1 and level != 'Background':
            box['Staining'] = stained; box.id_properties_ui('Staining').update(min=0., max=1., soft_min=0., soft_max=1., default=stained, description=model.CONTROLS['Staining'][5]); box.property_overridable_library_set('["Staining"]', True); less = model.staining()
            for o in objects:
                if 'stain' in o.data.attributes: model.stain(o, less, box)
        for me in copies: bpy.data.meshes.remove(me)
        drop_unused(); own = [m.name for m in [*bpy.data.meshes, *bpy.data.materials] if not m.library]
        if own or wrong_drivers(): sys.exit(f'{look} {level} has its own shapes or materials, or broken drivers: {own[:5]}')
        save(f'Strongbox {look} - {level}'); print('LOOK', look, level, len(objects), 'objects')
