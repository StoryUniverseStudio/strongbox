"""Assembles the strongbox. Every board, strap, fitting and nail stays its own object, and simple drivers tie them all to one control object. Imported by build.py."""
import bpy, math
from mathutils import Matrix, Vector
CONTROLS = {   # name: (default, lowest, highest, kind, short name used in formulas, tip)
    'Length': (.46, .4, 1.6, 'DISTANCE', 'L', 'Left to right'),
    'Depth': (.28, .27, .9, 'DISTANCE', 'D', 'Front to back'),
    'Height': (.2275, .22, .9, 'DISTANCE', 'H', 'From the ground to the top of the lid'),
    'Lid angle': (0., 0., math.radians(110), 'ANGLE', 'A', '0 is closed'),
    'Hasp angle': (0., 0., math.radians(255), 'ANGLE', 'P', '0 is closed. Lift it before opening the lid'),
    'Locked': (1., 0., 1., 'FACTOR', 'K', '1 holds the hasp, 0 lets it go'),
    'Handle swing': (0., 0., math.pi, 'ANGLE', 'S', '0 hangs down'),
    'Cover swing': (0., -math.pi, math.pi, 'ANGLE', 'C', '0 hangs over the keyhole. 90 degrees clears it'),
    'Staining': (1., 0., 1., 'FACTOR', 'W', 'How much the metal has stained the wood. Iron stains it a lot, and brass much less'),
    'Detail': (2, 1, 3, 'NONE', 'V', '1 Hero, 2 Standard, 3 Background'),
    'Shown': (1, 0, 1, 'NONE', 'Z', '0 hides all of it'),
}
# formulas, in metres. The front faces -Y and the ground is Z = 0
T = .0224                                    # thickness of the main boards
FOOT = .004                                  # the straps underneath lift it off the ground
TOP = '(H - 0.0235)'                         # top of the body
UNDER = '(H - 0.0225)'                       # underside of the lid
PIVOT = ('0', '(D/2 + 0.005175)', '(H - 0.023)')   # the middle of the hinge pins
OVER = .006                                  # how far the lid hangs over the front
BX = '(L/2 - 0.095)'                         # straps and hinges, left and right of the middle
KEYHOLE = '(H - 0.0985)'
SW, ST = .028, .003                          # strap width and thickness
LEAF = .0033                                 # room for a hinge leaf under a lid strap


def facing(out, up):   # a rotation that turns a part's Z to face `out` and its Y to `up`
    z, y = Vector(out), Vector(up); return Matrix((y.cross(z), y, z)).transposed().to_euler()


FRONT, BACK, RIGHT, LEFT, TOPSIDE = (0, -1, 0), (0, 1, 0), (1, 0, 0), (-1, 0, 0), (0, 0, 1); UP = (0, 0, 1)


def finish(real):
    """One node group shared by every piece. Changing a material here changes it on the whole box."""
    g = bpy.data.node_groups.new('Strongbox finish', 'GeometryNodeTree'); g.is_modifier = True; plain = {}
    for way in ('INPUT', 'OUTPUT'): g.interface.new_socket('Geometry', in_out=way, socket_type='NodeSocketGeometry')
    last = g.nodes.new('NodeGroupInput'); last.location = (-300, 0)
    for i, (n, m) in enumerate(real.items()):
        plain[n] = bpy.data.materials.new(f'{n} (set in Strongbox finish)'); q = g.nodes.new('GeometryNodeReplaceMaterial'); q.label = n; q.width = 240; q.location = (i * 280, 0)
        q.inputs['Old'].default_value = plain[n]; q.inputs['New'].default_value = m; g.links.new(last.outputs[0], q.inputs['Geometry']); last = q
    end = g.nodes.new('NodeGroupOutput'); end.location = (900, 0); g.links.new(last.outputs[0], end.inputs[0]); return g, plain


def staining():
    """Turns down the stains that Contact grime left on a board. It only needs the stored values, so it also works on the ready-made shapes."""
    g = bpy.data.node_groups.new('Strongbox staining', 'GeometryNodeTree'); g.is_modifier = True
    g.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); q = g.interface.new_socket('Staining', in_out='INPUT', socket_type='NodeSocketFloat'); q.default_value = 1.; q.min_value = 0.; q.max_value = 1.; q.subtype = 'FACTOR'
    g.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    start = g.nodes.new('NodeGroupInput'); start.location = (-600, 0); last = start.outputs[0]
    for i, n in enumerate(('stain', 'rustrun')):
        read = g.nodes.new('GeometryNodeInputNamedAttribute'); read.data_type = 'FLOAT'; read.inputs['Name'].default_value = n; read.location = (i * 420 - 400, -220)
        less = g.nodes.new('ShaderNodeMath'); less.operation = 'MULTIPLY'; less.location = (i * 420 - 200, -220); keep = g.nodes.new('GeometryNodeStoreNamedAttribute'); keep.data_type = 'FLOAT'; keep.domain = 'POINT'; keep.inputs['Name'].default_value = n; keep.location = (i * 420, 0)
        g.links.new(read.outputs['Attribute'], less.inputs[0]); g.links.new(start.outputs[1], less.inputs[1]); g.links.new(less.outputs[0], next(s for s in keep.inputs if s.name == 'Value' and s.enabled)); g.links.new(last, keep.inputs['Geometry']); last = keep.outputs[0]
    end = g.nodes.new('NodeGroupOutput'); end.location = (700, 0); g.links.new(last, end.inputs[0]); return g, q.identifier


def stain(o, group, box):   # follows the Staining setting on the control object
    g, i = group; md = o.modifiers.new('Staining', 'NODES'); md.node_group = g; d = o.driver_add(f'modifiers["Staining"].properties.inputs.{i}.value').driver; d.type = 'SCRIPTED'
    v = d.variables.new(); v.name = 'W'; v.targets[0].id = box; v.targets[0].data_path = '["Staining"]'; d.expression = 'W'; return md


def build(parts, mats, scene):
    """parts: node groups by name. mats: Wood, End grain and Metal materials."""
    look, mats = finish(mats)
    root = bpy.data.collections.new('Strongbox'); scene.collection.children.link(root); cols = {}
    for n in ('Body timber', 'Body ironwork', 'Body nails', 'Fittings', 'Lid timber', 'Lid ironwork', 'Lid nails'):
        cols[n] = bpy.data.collections.new(n); root.children.link(cols[n])
    box = bpy.data.objects.new('Strongbox', None); box.empty_display_type = 'CUBE'; box.empty_display_size = .03; root.objects.link(box)
    for n, (v, lo, hi, kind, _, tip) in CONTROLS.items():
        box[n] = v; ui = box.id_properties_ui(n)
        ui.update(min=lo, max=hi, soft_min=lo, soft_max=hi, description=tip, default=v, **({} if kind in ('NONE', 'FACTOR') else {'subtype': kind, 'precision': 3 if kind == 'DISTANCE' else 1})); box.property_overridable_library_set(f'["{n}"]', True)   # so that changes made where this is linked are kept
    short = {c[4]: n for n, c in CONTROLS.items()}

    def drive(o, path, formula, i=-1):
        d = (o.driver_add(path, i) if i >= 0 else o.driver_add(path)).driver; d.type = 'SCRIPTED'
        for q in short:
            if q in formula.replace('min', '').replace('max', ''):
                v = d.variables.new(); v.name = q; v.targets[0].id = box; v.targets[0].data_path = f'["{short[q]}"]'
        d.expression = formula

    def place(o, at, lid=False):
        o.parent = pivot if lid else box
        for i, f in enumerate(at):
            f = str(f) + (f' - {PIVOT[i]}' if lid and PIVOT[i] != '0' else '')
            if any(q in f for q in 'LDH'): drive(o, 'location', f, i)
            else: o.location[i] = eval(f)

    pivot = bpy.data.objects.new('Lid pivot', None); pivot.empty_display_type = 'ARROWS'; pivot.empty_display_size = .05; root.objects.link(pivot); place(pivot, PIVOT); drive(pivot, 'rotation_euler', '-A', 0); count = [0]

    def add(name, group, col, at, turn, lid=False, driven={}, detail=True, **k):
        o = bpy.data.objects.new(name, bpy.data.meshes.new(name)); cols[col].objects.link(o) if col else scene.collection.objects.link(o)
        g = parts[group]; md = o.modifiers.new(group, 'NODES'); md.node_group = g; ids = {s.name: s.identifier for s in g.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}; count[0] += 1
        k = {'Seed': count[0], **{q: m for q, m in mats.items() if q in ids}, **k} if 'Seed' in ids else k
        for n, v in k.items(): getattr(md.properties.inputs, ids[n.replace('_', ' ')]).value = v
        for n, f in ({'Detail': 'V + 1'} if detail else {}) .items() | driven.items(): drive(o, f'modifiers["{group}"].properties.inputs.{ids[n]}.value', f)   # Detail's own numbers start at 2
        if at: place(o, at, lid)
        o.rotation_euler = turn; return o

    def effect(o, group, **k):
        g = parts[group]; md = o.modifiers.new(group, 'NODES'); md.node_group = g; ids = {s.name: s.identifier for s in g.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
        for n, v in k.items(): getattr(md.properties.inputs, ids[n.replace('_', ' ')]).value = v
        for q in ('show_viewport', 'show_render'): drive(o, f'modifiers["{group}"].{q}', 'V < 3')   # Background has too few points to hold dirt

    # ---- timber
    def board(name, at, turn, length, width, lid=False, thick=T, **k):
        return add(name, 'Wooden board', 'Lid timber' if lid else 'Body timber', at, turn, lid, {'Length': length, 'Width': width, 'Warp': '0.01/L'}, Thickness=thick, **{'Knocks': .5, 'Edge_wear': .5, 'Cracks': .4, 'Tool_marks': .5, **k})
    tall = f'({TOP} - {FOOT})'; low, high = f'({tall}*0.54)', f'({tall}*0.46)'; y = f'(D/2 - {T / 2})'; x = f'(L/2 - {T / 2})'; wood = []
    for side, out, sign in (('front', FRONT, '-'), ('back', BACK, '')):
        a, b = (low, high) if side == 'front' else (high, low)
        wood.append(board(f'Board, {side} 1', ('0', sign + y, f'{FOOT} + {a}/2'), facing(out, UP), 'L', f'{a} - 0.0005')); wood.append(board(f'Board, {side} 2', ('0', sign + y, f'{TOP} - {b}/2'), facing(out, UP), 'L', f'{b} - 0.0005'))
    for side, out, sign in (('left', LEFT, '-'), ('right', RIGHT, '')):
        wood.append(board(f'Board, {side} end 1', (sign + x, '0', f'{FOOT} + {high}/2'), facing(out, UP), f'D - {2 * T + .0004}', f'{high} - 0.0005')); wood.append(board(f'Board, {side} end 2', (sign + x, '0', f'{TOP} - {low}/2'), facing(out, UP), f'D - {2 * T + .0004}', f'{low} - 0.0005'))
    for n, s in ((1, '-'), (2, '')): wood.append(board(f'Board, base {n}', ('0', f'{s}(D/4 - {T / 2})', FOOT + .0094), (0, 0, 0), f'L - {2 * T + .0006}', f'D/2 - {T + .0005}', thick=.0184))
    lidw = f'(D + {OVER})'; front = f'-(D/2 + {OVER})'
    board('Board, lid 1', ('0', f'{front} + {lidw}*0.28', f'{UNDER} + {T / 2}'), (0, 0, 0), 'L + 0.01', f'{lidw}*0.56 - 0.0005', True, Cracks=.5); board('Board, lid 2', ('0', f'D/2 - {lidw}*0.22', f'{UNDER} + {T / 2}'), (0, 0, 0), 'L + 0.01', f'{lidw}*0.44 - 0.0005', True, Cracks=.5)
    for n, s in (('left', '-'), ('right', '')): board(f'Batten, lid {n}', (f'{s}(L/2 - 0.065)', '0', f'{UNDER} - 0.0072'), (0, 0, math.pi / 2), f'D - {2 * T + .03}', '0.034', True, thick=.014)

    # ---- ironwork
    def strap(name, at, turn, lid=False, driven={}, **k): return add(name, 'Metal strap', 'Lid ironwork' if lid else 'Body ironwork', at, turn, lid, driven, **{'Width': SW, 'Thickness': ST, 'Tip_length': .024, **k})
    def nail(at, out, lid=False, **k):
        n = sum(len(cols[c].objects) for c in ('Body nails', 'Lid nails')) + 1
        add(f'Nail {n:02}', 'Metal fastener', 'Lid nails' if lid else 'Body nails', at, facing(out, UP if out[2] == 0 else BACK), lid, **{'Length': .018, 'Shaft_width': .004, 'Size_1': .0142, 'Height_1': .0046, 'Seed': n % 4 + 1, **k})
    leaf = f'({tall}*0.42)'
    for n, s in (('left', '-'), ('right', '')):
        under = Matrix(((0, 1, 0), (1, 0, 0), (0, 0, -1))).to_euler()   # wraps underneath, with its arms up the front and back
        strap(f'Strap, body {n}', (s + BX, '0', FOOT), under, driven={'Length': 'D', 'Arm 1': f'{tall} - 0.008', 'Arm 2': f'{tall}*0.5'})
        for f in (.09, .355, .62, .885): nail((s + BX, f'-(D/2 + {ST})', f'{FOOT + .016} + ({tall} - 0.036)*{f}'), FRONT)
        for f in (.2, .41): nail((s + BX, f'D/2 + {ST}', f'{FOOT} + {tall}*{f}'), BACK)
        add(f'Hinge, {n}', 'Metal hinge', 'Fittings', (s + BX, *PIVOT[1:]), Matrix(((0, 1, 0), (0, 0, 1), (1, 0, 0))).to_euler(), driven={'Angle': f'{math.pi:.6f} + A', 'Length 1': leaf}, Width=SW, Length_2=.021, End_2='Square', Taper_1=0., Taper_2=0., Holes_1=0, Holes_2=0, Tip_length=.024)
        for f in (.022, .06): nail((s + BX, 'D/2 + 0.0025', f'{TOP} - {f}' if f < .03 else f'{TOP} - {leaf} + 0.031'), BACK)
        over = Matrix(((0, -1, 0), (1, 0, 0), (0, 0, 1))).to_euler()   # goes over the lid, and outside the hinge leaf at the back
        strap(f'Strap, lid {n}', (s + BX, f'-{(OVER - LEAF) / 2:.5f}', 'H'), over, True, {'Length': f'D + {OVER + LEAF}'}, Arm_1=.0205, Arm_2=.0155, End_1='Square', End_2='Square')
        for f in (-.42, -.21, 0, .21, .42): nail((s + BX, f'D*{f}', f'H + {ST}'), TOPSIDE, True)
        nail((s + BX, f'D/2 + {LEAF + ST:.4f}', 'H - 0.0085'), BACK, True, Size_1=.0095, Height_1=.0032)
    for level, z in (('lower', f'{FOOT + .02}'), ('upper', f'{TOP} - 0.022')):
        for side, out, sy in (('front', FRONT, '-'), ('back', BACK, '')):
            for hand, sx, end in (('left', '-', LEFT), ('right', '', RIGHT)):
                arm = 'Arm_1' if (side == 'front') == (hand == 'left') else 'Arm_2'
                strap(f'Corner iron, {level} {side} {hand}', (f'{sx}(L/2 - 0.0345)', f'{sy}D/2', z), facing(out, UP), Length=.069, Width=.0245, Thickness=.0025, Tip_length=.02, **{arm: .069})
                for d in (.0165, .05): nail((f'{sx}(L/2 - {d})', f'{sy}(D/2 + 0.0025)', z), out, Size_1=.0125, Height_1=.0042); nail((f'{sx}(L/2 + 0.0025)', f'{sy}(D/2 - {d})', z), end, Size_1=.0125, Height_1=.0042)

    # ---- hasp, lock and handles
    long = f'({lidw}*0.7)'; pin = .005 * .535 + ST   # from the lid's front corner to the middle of the hasp's pin
    add('Hasp', 'Metal hasp', 'Lid ironwork', ('0', f'{front} - {pin:.6f}', f'H + {pin:.6f}'), Matrix(((0, 1, 0), (-1, 0, 0), (0, 0, 1))).to_euler(), True, {'Open': 'P', 'Fixed length': f'{long} + {pin:.6f}'}, Width=.033, Thickness=ST, Tip_length=.024, Holes=0, Loop_position=.0535 + pin)
    for f in (.12, .36, .6, .8): nail(('0', f'{front} + {long}*{f}', f'H + {ST}'), TOPSIDE, True)
    hole = dict(Keyhole_width=.011, Keyhole_height=.026, Slot_width=.005); at = ('0', '-D/2', KEYHOLE)
    lock = add('Lock', 'Metal lock', 'Body ironwork', at, facing(FRONT, UP), driven={'Cover swing': 'C', 'Locked': 'K'}, Height=.1, Width=.094, Keyhole_position=-.015, Hasp_slot=True, Hasp_slot_position=.03, Hasp_bolt=True, **hole)
    for sx in (-1, 1):
        for sz in (-1, 1): nail((sx * .038, '-(D/2 + 0.002)', f'{KEYHOLE} + {.015 + sz * .039:.4f}'), FRONT, Size_1=.0125, Height_1=.0042)
    cut = add('Keyhole cutter', 'Keyhole cutter', 'Fittings', at, facing(FRONT, UP), detail=False, Material=mats['Wood'], Depth=.03, **hole); pocket = add('Pocket cutter', 'Pocket cutter', 'Fittings', ('0', '-D/2', f'{KEYHOLE} + 0.045'), facing(FRONT, UP), detail=False, Material=mats['Wood'])   # room for the loop and bolt
    for q in (cut, pocket): q.display_type = 'WIRE'; q.hide_render = True
    add('Lock back plate, inside', 'Metal sheet', 'Fittings', ('0', f'-(D/2 - {T + .0002})', f'{KEYHOLE} + 0.005'), facing(BACK, RIGHT), Length=.08, Width=.094, Holes=2, Hole_rows=2, Keyhole=True, Keyhole_position=-.005, **hole)
    for sx in (-.035, .035):
        for sz in (-.028, .028): nail((sx, f'-(D/2 - {T + .0022})', f'{KEYHOLE} + {.005 + sz:.4f}'), BACK, Size_1=.0095, Height_1=.0032, Length=.012)
    grip = 'min(0.09, D*0.32)'
    for n, sx, out in (('left', '-', LEFT), ('right', '', RIGHT)):
        z = f'({TOP}*0.5)'; add(f'Handle, {n}', 'Metal handle', 'Fittings', (f'{sx}L/2', '0', z), facing(out, UP), driven={'Swing': 'S', 'Length': grip})
        for sy in ('-', ''): nail((f'{sx}(L/2 + 0.0025)', f'{sy}({grip}/2 + 0.0223)', f'{z} + 0.0241'), out, Size_1=.0105, Height_1=.0036)
    keycol = bpy.data.collections.new('Key'); scene.collection.children.link(keycol); key = add('Key', 'Metal key', None, None, (0, 0, .35), **hole); scene.collection.objects.unlink(key); keycol.objects.link(key); key.location = (.13, -.24, .0048)

    # ---- cut the keyhole, then add dirt where parts touch
    for o in wood[:2]:
        for n, q in (('Keyhole', cut), ('Pocket', pocket)): b = o.modifiers.new(n, 'BOOLEAN'); b.operation = 'DIFFERENCE'; b.object = q; b.solver = 'EXACT'; b.material_mode = 'TRANSFER'
    less = staining()
    for i, o in enumerate([*cols['Body timber'].objects, *cols['Lid timber'].objects]):
        effect(o, 'Contact grime', Ironwork=cols['Lid ironwork' if o.parent == pivot else 'Body ironwork'], Up_from=box, Seed=i * 7.3); stain(o, less, box)
        for q in ('show_viewport', 'show_render'): drive(o, f'modifiers["Staining"].{q}', 'V < 3')
    for c in ('Body', 'Lid'):
        for o in cols[c + ' ironwork'].objects: effect(o, 'Nail rust', Nails=cols[c + ' nails'])
    for o in [q for q in bpy.data.objects if q.type == 'MESH' and q not in (cut, pocket) and q.modifiers and (q.parent in (box, pivot) or q == key)]: o.modifiers.new('Finish', 'NODES').node_group = look
    for o in [q for c in root.children for q in c.objects if q not in (cut, pocket)]: drive(o, 'hide_render', '1 - Z'); drive(o, 'hide_viewport', '1 - Z')
    return box, pivot, key, root
