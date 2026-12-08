# EP13 "apetite": waiter says "bom apetite", you answer "você também". Restaurant -> Sunday lunch at the waiter's house.
# exec'd by shot.py after ep12.py. Shots shot_h01..h13. Reuses diner()/dining()/family() (ep09), point_at (ep11), clip (ep10).
T13 = ROOT + "/ep13_apetite/tex"
RT = 0.76                 # restaurant table top
TX, TY = 0.0, 0.5          # Valdir's table centre
SEAT_V = (0.0, 0.98)       # Valdir's chair (faces -Y, toward camera)
SEAT_W = (0.62, 0.5)       # side chair (faces -X)


def checker_mat():
    m = img_mat("piso", f"{T13}/piso.png", 0, 0.35)
    nt = m.node_tree; t = [n for n in nt.nodes if n.type == "TEX_IMAGE"][0]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (4, 4, 1)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], t.inputs["Vector"])
    return m


def rtable(x, y, w=0.8, d=0.7, cloth=True):
    wood = flat_mat("rtw", (0.4, 0.25, 0.13), 0.6)
    box("rtable", (w, d, 0.04), (x, y, RT - 0.02), wood)
    box("rtleg", (0.08, 0.08, RT - 0.04), (x, y, (RT - 0.04) / 2), wood)
    box("rtfoot", (0.45, 0.45, 0.03), (x, y, 0.015), wood)
    if cloth: card("rtoalha", f"{T3}/toalha.png", w * 0.98, (x, y, RT + 0.003), (0, 0, 0))


def pf_plate(x, y, eaten=0.0):
    """Prato feito: rice, beans, salad, steak."""
    white = flat_mat("rplate", (0.94, 0.94, 0.92), 0.25)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.13, depth=0.015, location=(x, y, RT + 0.01)); bpy.context.object.data.materials.append(white)
    for nm, dx, dy, r, rgb in (("arroz", -0.04, 0.03, 0.06, (0.96, 0.95, 0.9)), ("feijao", 0.045, 0.03, 0.055, (0.3, 0.15, 0.08)),
                                ("bife", 0.0, -0.05, 0.05, (0.45, 0.22, 0.1)), ("alface", -0.06, -0.04, 0.035, (0.3, 0.65, 0.2))):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r * (1 - eaten), location=(x + dx, y + dy, RT + 0.03)); o = bpy.context.object; o.scale.z = 0.45
        o.data.materials.append(flat_mat(nm, rgb, 0.7))


def pudim(x, y):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=0.012, location=(x, y, RT + 0.008)); bpy.context.object.data.materials.append(flat_mat("pplate", (0.94, 0.94, 0.92), 0.25))
    bpy.ops.mesh.primitive_cone_add(radius1=0.055, radius2=0.045, depth=0.05, location=(x, y, RT + 0.04)); bpy.context.object.data.materials.append(flat_mat("pudim", (0.95, 0.75, 0.35), 0.3))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.046, depth=0.008, location=(x, y, RT + 0.066)); bpy.context.object.data.materials.append(flat_mat("calda", (0.45, 0.18, 0.04), 0.1))


def restaurante(extra_diners=True):
    """Small Brazilian restaurant: checker floor, white tiles below, warm yellow wall, chalkboard menu, clock, hanging lamps."""
    global EXPO, VT; EXPO = -0.9; VT = "AgX"
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.35)
    plane("rfloor", (10, 10), (0, 0, 0), mat=checker_mat())
    plane("rceil", (10, 10), (0, 0, 2.9), rot=(math.pi, 0, 0), mat=flat_mat("rceilm", (0.95, 0.93, 0.88), 0.9))
    up = tex_mat("rwall", "painted_plaster_wall", 0.6, tint=(1.0, 0.8, 0.45)); tile = flat_mat("rtile", (0.95, 0.95, 0.93), 0.15)
    box("rwback", (8, 0.1, 1.8), (0, 2.25, 1.95), up); box("rwbackt", (8, 0.1, 1.05), (0, 2.24, 0.52), tile)
    for sx in (-1, 1):
        box("rwside", (0.1, 8, 1.8), (sx * 3.0, 0, 1.95), up); box("rwsidet", (0.1, 8, 1.05), (sx * 2.99, 0, 0.52), tile)
    box("rwfront", (8, 0.1, 2.9), (0, -3.2, 1.45), up)
    for k in range(9): box(f"tline{k}", (8, 0.005, 0.006), (0, 2.19, 0.12 * (k + 1)), flat_mat("tgrout", (0.7, 0.7, 0.68), 0.5))
    card("menu", f"{T13}/menu.png", 0.85, (-1.15, 2.19, 1.75), (math.pi / 2, 0, 0))
    card("clock", f"{T13}/clock.png", 0.42, (0.75, 2.19, 2.25), (math.pi / 2, 0, 0))
    # glass front door + window on the left wall, daylight through it
    box("rdoor", (0.04, 1.0, 2.1), (-2.96, 0.2, 1.05), flat_mat("rglass", (0.6, 0.75, 0.85), 0.05, emit=(0.85, 0.92, 1.0), strength=1.6))
    box("rdoorf", (0.06, 1.12, 2.2), (-2.97, 0.2, 1.1), flat_mat("rdf", (0.15, 0.15, 0.17), 0.4))
    box("rwin", (0.04, 1.6, 1.0), (-2.96, 1.5, 1.6), flat_mat("rwinm", (0.6, 0.75, 0.85), 0.05, emit=(0.85, 0.92, 1.0), strength=1.6))
    light("AREA", (-2.6, 0.8, 1.6), 260, (0.9, 0.95, 1.0), target=(0, 0.6, 1.0), size=2)
    rtable(TX, TY); wchair(*SEAT_V, 0.0)
    for x, y in ((-1.6, 1.2), (1.6, 1.3), (-1.7, -1.0), (1.7, -1.1)): rtable(x, y)
    for lx, ly in ((0, 0.5), (-1.6, 1.2), (1.6, 1.3)): lamp_hang(lx, ly)
    light("AREA", (0.4, -2.2, 2.4), 220, (1, 0.96, 0.9), target=(0, 0.6, 1.1), size=2.5)
    if extra_diners:
        diner("bruna", -1.6, 1.68, 0.0, (0.8, 0.12, 0.15), DEADPAN)
        diner("seu_jorge", 1.6, 1.78, 0.0, (0.25, 0.35, 0.6), DEADPAN)


def apron(ch):
    """Waiter: black apron + white towel over the arm, via KEEP (follows the hips/spine)."""
    ap = box("apron", (0.36, 0.02, 0.55), (0, 0, 0), flat_mat("apronm", (0.05, 0.07, 0.15), 0.7))
    def fn(c):
        bpy.context.view_layer.update()
        hp = bone_world(c, "mixamorig:Hips"); q = c["root"].matrix_world.to_quaternion()
        ap.location = hp + q @ Vector((0, -0.12, -0.2)); ap.rotation_euler = c["root"].matrix_world.to_euler()
    keep(ch, fn)


def waiter(loc, rot, fc=None, plate=True):
    j = person("jefferson", "Idle", 30, loc, rot, fc=fc or DEADPAN)
    if plate:
        p = bpy.data.objects.new("wplate", None); bpy.context.collection.objects.link(p)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.13, depth=0.015, location=(0, 0, 0)); o = bpy.context.object; o.parent = p
        o.data.materials.append(flat_mat("wpl", (0.94, 0.94, 0.92), 0.25))
        keep(j, lambda c: cup_arm(c, "Left")); keep(j, in_hand(j, p, "Left", (0, 0, 0.01)))
    return j


def valdir_seated(fc=MEGA):
    v = diner("valdir", *SEAT_V, 0.0, None, fc)
    return v


def eat(c):
    k = 0.5 + 0.5 * math.sin(2 * math.pi * 2.4 * FRAME / 30)
    mouth = head(c) + Vector((0, -0.1, -0.12)); plate = Vector((TX, TY + 0.05, RT + 0.05))
    tgt = plate.lerp(mouth, k)
    aim_local(c, "mixamorig:RightArm", (-0.2, -0.6, -0.8)); bpy.context.view_layer.update()
    aim_bone(c, "mixamorig:RightForeArm", tgt - bone_world(c, "mixamorig:RightForeArm"))
    aim_local(c, "mixamorig:Head", (0, -0.55, 1))


# ---------------- shots ----------------
def shot_h01():
    """FRAME 0 HOOK: Valdir big and front-on at his table, mega grin mid-'você também'; the waiter beside him with a plate."""
    restaurante(); pf_plate(TX, TY - 0.05)
    v = valdir_seated(MEGA)
    w = waiter((0.75, 0.75, 0), math.radians(-70))
    h = head(v)
    camera(h + Vector((0.05, -1.0, -0.05)), h + Vector((0.22, 0, -0.2)), lens=24, dof=1.0, fstop=4)
    globals()["PUSH"] = 0.15
    render(OUT)


def shot_h02():
    """Waiter close-up, frozen, deadpan."""
    restaurante()
    w = waiter((0.75, 0.75, 0), math.radians(-70), plate=False)
    h = head(w)
    light("AREA", h + Vector((-0.6, -0.8, 0.3)), 30, (1, 0.96, 0.9), target=h, size=1)
    camera(h + Vector((-0.38, -0.32, -0.04)), h + Vector((0, 0, -0.05)), lens=32, dof=0.5, fstop=2.8)
    globals()["PUSH"] = 0.1
    render(OUT)


def shot_h03():
    """'a maioria das pessoas finge que nada aconteceu': Valdir head down, shovelling food, waiter still beside him."""
    restaurante(); pf_plate(TX, TY - 0.05)
    v = valdir_seated(DEADPAN); keep(v, eat)
    w = waiter((0.75, 0.75, 0), math.radians(-70))
    camera((0.15, -0.6, 1.25), (0.05, 0.85, 1.0), lens=26, dof=1.5, fstop=4)
    render(OUT)


def shot_h04():
    """'Isso é um erro.': Valdir at the table points straight at camera."""
    restaurante(); pf_plate(TX, TY - 0.05)
    v = valdir_seated(DEADPAN)
    cam = Vector((0.0, -0.05, 1.25))
    keep(v, lambda c: point_at(c, cam + Vector((-0.12, 0, -0.05))))
    camera(cam, (0, 0.98, 1.2), lens=26, dof=1.05, fstop=4)
    render(OUT)


def shot_h05():
    """'Veja bem, agora ele tá com fome.': low from the plate, the waiter staring down at Valdir's food."""
    restaurante(); pf_plate(TX, TY - 0.05)
    w = waiter((0.55, 0.62, 0), math.radians(-80), plate=False)
    keep(w, lambda c: (aim_local(c, "mixamorig:Neck", (0, -0.4, 1)), aim_local(c, "mixamorig:Head", (0, -0.85, 1))))
    camera((TX - 0.15, TY - 0.2, RT + 0.12), head(w) + Vector((0, 0, -0.2)), lens=22, dof=0.95, fstop=4)
    render(OUT)


def shot_h06():
    """'São três passos.': Valdir stands up beside the table, gag arm locked across his chest, grin."""
    restaurante(); pf_plate(TX, TY - 0.05)
    v = person("valdir", "Idle", 30, (-0.6, 0.6, 0), 0, fc=GRIN); keep(v, strut_lock)
    camera((-0.55, -1.1, 1.35), (-0.6, 0.6, 1.2), lens=26, dof=1.7, fstop=4)
    globals()["PUSH"] = 0.15
    render(OUT)


def shot_h07():
    """'Primeiro, puxe uma cadeira pra ele.': the waiter sits down at Valdir's table, apron on; Valdir grins."""
    restaurante(); pf_plate(TX, TY - 0.05)
    v = valdir_seated(GRIN)
    wchair(*SEAT_W, math.radians(-90))
    j = diner("jefferson", *SEAT_W, math.radians(-90), None, DEADPAN)
    camera((-0.2, -1.2, 1.3), (0.2, 0.65, 0.95), lens=26, dof=1.9, fstop=4)
    render(OUT)


def shot_h08():
    """'Divida o prato. A sobremesa também.': one plate between them, a pudim; Valdir grin, waiter deadpan."""
    restaurante(); pf_plate(TX + 0.2, TY - 0.05, 0.3); pudim(TX + 0.05, TY - 0.25)
    v = valdir_seated(GRIN)
    wchair(*SEAT_W, math.radians(-90))
    j = diner("jefferson", *SEAT_W, math.radians(-90), None, DEADPAN)
    camera((0.2, -0.55, 1.25), (0.3, 0.7, 1.0), lens=24, dof=1.3, fstop=4)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_h09():
    """'Segundo, volte todo dia.': Valdir walks in through the restaurant toward camera, grin."""
    restaurante()
    v = walker("valdir", 8, (-1.0, 1.4, 0), math.radians(-30), fc=GRIN)
    camera((-0.1, -1.6, 1.4), (-0.6, 0.9, 1.2), lens=24, dof=2.6, fstop=4)
    render(OUT)


def shot_h10():
    """'Mesma mesa. Mesmo horário. Mesmo garçom.': same table, the clock at 12:00 above, waiter beside him with the plate."""
    restaurante(); pf_plate(TX, TY - 0.05)
    v = valdir_seated(GRIN)
    w = waiter((0.75, 0.75, 0), math.radians(-70))
    camera((0.25, -1.25, 1.6), (0.35, 1.3, 1.6), lens=24, dof=2.3, fstop=4)
    globals()["PUSH"] = 0.1
    render(OUT)


def shot_h11():
    """'Terceiro, almoço de domingo na casa dele.': the waiter's family round the Sunday lunch table."""
    dining(); F = family()
    camera((0.0, -1.8, 1.7), (0, 0.8, 0.95), lens=24, dof=2.6, fstop=4)
    globals()["PUSH"] = 0.12
    render(OUT)


def feijoada():
    """Panela de barro de feijoada: clay pot, black beans, linguiça and bacon on top, two ear handles."""
    root = bpy.data.objects.new("feijoada", None); bpy.context.collection.objects.link(root)
    def cyl(nm, r, d, z, rgb, rough=0.5, loc=(0, 0)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=r, depth=d, location=(loc[0], loc[1], z))
        o = bpy.context.active_object; o.name = nm; o.data.materials.append(flat_mat(nm, rgb, rough)); o.parent = root
        bpy.ops.object.shade_smooth(); return o
    cyl("fpot", 0.17, 0.13, 0.065, (0.16, 0.06, 0.035), 0.75)
    cyl("frim", 0.18, 0.02, 0.125, (0.2, 0.08, 0.045), 0.75)
    cyl("fbeans", 0.165, 0.012, 0.14, (0.05, 0.02, 0.018), 0.2)
    for i, (x, y) in enumerate(((0.05, 0.03), (-0.06, 0.05), (0.0, -0.07), (-0.07, -0.04), (0.08, -0.05))):
        o = cyl(f"flin{i}", 0.028, 0.018, 0.15, (0.55, 0.16, 0.1), 0.35, (x, y))
    for sx in (1, -1):
        o = box(f"fear{sx}", (0.05, 0.06, 0.025), (sx * 0.19, 0, 0.1), flat_mat("fear", (0.16, 0.06, 0.035), 0.75)); o.parent = root
    return root


def lasanha():
    return feijoada()


def _old_lasanha():
    root = bpy.data.objects.new("lasanha", None); bpy.context.collection.objects.link(root)
    for nm, dims, z, rgb in (("ltray", (0.4, 0.28, 0.06), 0.0, (0.75, 0.75, 0.78)), ("lfood", (0.37, 0.25, 0.05), 0.012, (0.85, 0.45, 0.15)),
                             ("lcheese", (0.33, 0.21, 0.01), 0.04, (0.98, 0.85, 0.45))):
        o = box(nm, dims, (0, 0, z), flat_mat(nm, rgb, 0.4)); o.parent = root
    return root


def carry_tray(c, tray):
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(c, f"mixamorig:{side}Arm", (sx * 0.25, -0.3, -1)); aim_local(c, f"mixamorig:{side}ForeArm", (sx * -0.2, -1, 0.05))
        aim_local(c, f"mixamorig:{side}Hand", (sx * -0.1, -1, 0))
    bpy.context.view_layer.update()
    tray.location = hands_mid(c) + c["root"].matrix_world.to_quaternion() @ Vector((0, -0.08, 0.04))
    tray.rotation_euler.z = c["root"].matrix_world.to_euler().z


def shot_h12():
    """'Entre com uma lasanha e diga: bom apetite.': Valdir walks into the dining room carrying a lasagna, grin; family turns."""
    dining(); F = family()
    v = walker("valdir", 14, (0.6, -1.6, 0), math.radians(160), fc=MEGA); WALKERS[-1] = (v, "Walking", 14, 0.5)
    t = lasanha(); keep(v, lambda c: carry_tray(c, t))
    light("AREA", (1.4, 0.0, 2.0), 150, (1, 0.95, 0.88), target=(0.4, -1.3, 1.2), size=1.5)
    camera((1.9, 0.3, 1.6), (0.4, -1.3, 1.15), lens=24, dof=2.3, fstop=4)
    render(OUT)


def shot_h13():
    """'Ele vai responder "você também", porque…': Valdir's POV, lasagna in the bottom of frame; the waiter at the table looks up, deadpan."""
    dining(); F = family()
    j = F["jeff"]
    CAM13 = Vector((-0.75, -0.55, 1.6))
    def look_up(c):
        for bn in ("Spine1", "Spine2"): aim_local(c, f"mixamorig:{bn}", (0, 0.1, 1))
        aim_local(c, "mixamorig:Neck", (0, 0.05, 1)); bpy.context.view_layer.update()
        aim_local(c, "mixamorig:Head", (0.05, 0.5, 1))
    keep(j, look_up)
    t = lasanha(); t.location = (-0.95, 0.1, 1.0); t.scale = (0.75, 0.75, 0.75)
    hj = head(j)
    camera((-0.75, -0.55, 1.6), hj + Vector((0, 0, -0.1)), lens=26, dof=(hj - Vector((-0.75, -0.55, 1.6))).length, fstop=4)
    globals()["PUSH"] = 0.15
    render(OUT)
