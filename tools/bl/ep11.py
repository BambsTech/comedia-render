# EP11 "fofoca": copy of DgWiF4CBgbS (talking about someone and they walk in) scene for scene, PT-BR.
# exec'd by shot.py after ep10.py. Shots shot_f01..f13. Office "copa" -> night copa puppet show -> street -> bedroom.
T11 = ROOT + "/ep11_fofoca/tex"
TABLE_TOP = 0.8
BACK_Y = 2.4
DOOR_X, DOOR_W, DOOR_H = 1.15, 0.95, 2.15
RED11 = (0.8, 0.12, 0.15)


def copa(night_time=False):
    """Office kitchen: two-tone walls, counter + coffee along the back wall, door at back right, table in the middle."""
    global EXPO, VT
    if night_time:
        night(-0.75, (2.5, 7, 0.35))
    else:
        world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.4); EXPO = -1.25; VT = "AgX"
    upper = tex_mat("cplaster", "painted_plaster_wall", 0.6, tint=(1.0, 0.95, 0.86))
    lower = flat_mat("cblue", (0.2, 0.33, 0.55), 0.55)
    plane("floor", (8, 8), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.75, 0.62, 0.5)))
    plane("ceil", (8, 8), (0, 0, 2.8), rot=(math.pi, 0, 0), mat=flat_mat("cceil", (0.95, 0.95, 0.93), 0.9))
    # back wall with the door opening
    L0, R0 = -2.6, 2.6
    dl, dr = DOOR_X - DOOR_W / 2, DOOR_X + DOOR_W / 2
    for nm, x0, x1, z0, z1 in [("bwL", L0, dl, 0, 2.8), ("bwR", dr, R0, 0, 2.8), ("bwT", dl, dr, DOOR_H, 2.8)]:
        box(nm + "u", (x1 - x0, 0.1, z1 - max(z0, 1.0)), ((x0 + x1) / 2, BACK_Y + 0.05, (max(z0, 1.0) + z1) / 2), upper)
        if z0 < 1.0: box(nm + "l", (x1 - x0, 0.1, 1.0), ((x0 + x1) / 2, BACK_Y + 0.04, 0.5), lower)
    for nm, x in (("wl", L0), ("wr", R0)):
        box(nm + "u", (0.1, 8, 1.8), (x, 0, 1.9), upper); box(nm + "l", (0.1, 8, 1.0), (x + (0.01 if x < 0 else -0.01), 0, 0.5), lower)
    box("wfront", (5.2, 0.1, 2.8), (0, -3.4, 1.4), upper)
    # door frame + open teal door leaf + lit corridor behind
    fm = flat_mat("dframe", (0.95, 0.95, 0.92), 0.4)
    for nm, dims, loc in [("djL", (0.06, 0.16, DOOR_H), (dl - 0.03, BACK_Y, DOOR_H / 2)), ("djR", (0.06, 0.16, DOOR_H), (dr + 0.03, BACK_Y, DOOR_H / 2)),
                          ("djT", (DOOR_W + 0.12, 0.16, 0.07), (DOOR_X, BACK_Y, DOOR_H + 0.03))]:
        box(nm, dims, loc, fm)
    leaf = box("dleaf", (DOOR_W - 0.04, 0.045, DOOR_H - 0.04), (0, 0, 0), flat_mat("dteal", (0.08, 0.42, 0.48), 0.45))
    piv = bpy.data.objects.new("dpiv", None); bpy.context.collection.objects.link(piv)
    leaf.parent = piv; leaf.location = (-(DOOR_W - 0.04) / 2, 0, (DOOR_H - 0.04) / 2)
    piv.location = (dr, BACK_Y - 0.05, 0); piv.rotation_euler = (0, 0, math.radians(-75))
    corr = flat_mat("corr", (0.85, 0.82, 0.75), 0.7)
    box("corrback", (3, 0.1, 2.8), (DOOR_X, BACK_Y + 1.6, 1.4), corr)
    box("corrside", (0.1, 1.6, 2.8), (DOOR_X - 0.9, BACK_Y + 0.8, 1.4), corr)
    plane("corrfloor", (3, 1.8), (DOOR_X, BACK_Y + 0.9, 0.001), mat=tex_mat("wood2", "wood_floor", 0.8, tint=(0.6, 0.5, 0.42)))
    light("AREA", (DOOR_X, BACK_Y + 0.9, 2.6), 80 if night_time else 160, (1, 0.93, 0.8), target=(DOOR_X, BACK_Y + 0.9, 0), size=1.2)
    # counter along the back wall (left of the door)
    cx0, cx1 = -2.55, dl - 0.25
    cab = flat_mat("cab", (0.28, 0.42, 0.62), 0.5)
    box("cab", (cx1 - cx0, 0.6, 0.86), ((cx0 + cx1) / 2, BACK_Y - 0.3, 0.43), cab)
    box("ctop", (cx1 - cx0 + 0.04, 0.64, 0.04), ((cx0 + cx1) / 2, BACK_Y - 0.32, 0.88), flat_mat("ctopm", (0.93, 0.93, 0.9), 0.3))
    for i in range(int((cx1 - cx0) / 0.6)):
        box(f"cabline{i}", (0.01, 0.005, 0.8), (cx0 + 0.6 * (i + 1), BACK_Y - 0.6, 0.43), flat_mat("cabl", (0.15, 0.25, 0.4), 0.6))
    # coffee things: garrafa térmica, coffee machine, mugs, biscuits
    for nm, r, d_, loc, rgb in [("garrafa", 0.07, 0.32, (-0.55, BACK_Y - 0.3, 1.06), (0.8, 0.1, 0.12)),
                                ("garrafacap", 0.05, 0.06, (-0.55, BACK_Y - 0.3, 1.25), (0.95, 0.95, 0.95))]:
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d_, location=loc); bpy.context.object.data.materials.append(flat_mat(nm, rgb, 0.35))
    box("cafeteira", (0.26, 0.24, 0.36), (-1.05, BACK_Y - 0.28, 1.08), flat_mat("cafm", (0.06, 0.06, 0.07), 0.3))
    for k, (x, rgb) in enumerate([(-0.25, (0.95, 0.95, 0.95)), (-0.12, (0.2, 0.5, 0.85)), (-1.5, (0.95, 0.8, 0.2))]):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.1, location=(x, BACK_Y - 0.4, 0.95)); bpy.context.object.data.materials.append(flat_mat(f"mugc{k}", rgb, 0.3))
    # wall decor
    card("cork", f"{T11}/cork.png", 1.3, (-1.75, BACK_Y - 0.005, 1.75), (math.pi / 2, 0, 0))
    card("poster", f"{T11}/poster.png", 0.55, (-0.55, BACK_Y - 0.005, 1.78), (math.pi / 2, 0, 0))
    # window on the left wall
    sky = (0.55, 0.75, 1.0) if not night_time else (0.08, 0.16, 0.85)
    box("cwin", (0.02, 1.3, 1.0), (-2.54, 0.4, 1.7), flat_mat("cwinm", (0.1, 0.1, 0.2), 0.2, emit=sky, strength=1.4 if not night_time else 1.2))
    # table in the middle
    tw = flat_mat("ctable", (0.92, 0.92, 0.9), 0.35)
    box("table", (1.2, 0.7, 0.04), (0, 0.35, TABLE_TOP - 0.02), tw)
    for sx in (-0.55, 0.55):
        for sy in (0.05, 0.65):
            box("tleg", (0.04, 0.04, TABLE_TOP - 0.04), (sx, sy, (TABLE_TOP - 0.04) / 2), flat_mat("tlegm", (0.2, 0.2, 0.22), 0.4))
    # pendant lamp over the table
    bpy.ops.mesh.primitive_cone_add(radius1=0.26, radius2=0.04, depth=0.2, location=(0, 0.35, 2.3))
    bpy.context.object.data.materials.append(flat_mat("shade", (0.12, 0.12, 0.14), 0.4))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.006, depth=0.5, location=(0, 0.35, 2.55)); bpy.context.object.data.materials.append(flat_mat("cord", (0.05, 0.05, 0.05), 0.5))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(0, 0.35, 2.17)); bpy.context.object.data.materials.append(flat_mat("bulb", (1, 1, 1), 0.2, emit=(1, 0.9, 0.7), strength=30))
    if night_time:
        light("POINT", (0, 0.35, 2.05), 90, (1.0, 0.78, 0.5))
        light("AREA", (0.8, -2.0, 2.2), 25, (0.5, 0.6, 1.0), target=(0, 0.6, 1.2), size=2)
    else:
        light("AREA", (0, 0.2, 2.75), 420, (1, 0.97, 0.92), target=(0, 0.2, 0), size=3.5)
        light("AREA", (0.6, -2.6, 2.0), 160, (1, 0.97, 0.94), target=(0, 0.6, 1.3), size=2.5)
        light("AREA", (-2.3, 0.4, 1.7), 90, (0.8, 0.9, 1.0), target=(0, 0.4, 1.2), size=1.2)


def mug(name="mug", rgb=RED11, r=0.042, h=0.1):
    """Mug as an empty-rooted prop (origin at the bottom centre)."""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    m = flat_mat(name + "m", rgb, 0.3)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=(0, 0, h / 2)); o = bpy.context.object; o.data.materials.append(m); o.parent = root
    bpy.ops.mesh.primitive_torus_add(major_radius=0.028, minor_radius=0.008, location=(r + 0.012, 0, h / 2), rotation=(math.pi / 2, 0, 0))
    o = bpy.context.object; o.data.materials.append(m); o.parent = root
    bpy.ops.mesh.primitive_cylinder_add(radius=r * 0.88, depth=0.004, location=(0, 0, h * 0.88)); o = bpy.context.object
    o.data.materials.append(flat_mat(name + "cof", (0.15, 0.07, 0.03), 0.2)); o.parent = root
    return root


def in_hand(ch, obj, side="Right", off=(0, 0, -0.02)):
    """KEEP helper: put obj at the hand (between wrist and finger roots)."""
    def fn(c):
        bpy.context.view_layer.update()
        hd = bone_world(c, f"mixamorig:{side}Hand"); mid = bone_world(c, f"mixamorig:{side}HandMiddle1")
        obj.location = hd + (mid - hd) * 0.6 + Vector(off)
    return fn


def cup_arm(c, side="Right"):
    """Forearm forward, mug held at belly height."""
    sx = 1 if side == "Left" else -1
    aim_local(c, f"mixamorig:{side}Arm", (sx * 0.2, -0.15, -1)); aim_local(c, f"mixamorig:{side}ForeArm", (sx * -0.1, -1, 0.25))
    aim_local(c, f"mixamorig:{side}Hand", (sx * -0.1, -1, 0.1))


def mouth_pt(c, fwd=0.11, side=0.0):
    h = bone_world(c, "mixamorig:Head"); q = c["root"].matrix_world.to_quaternion()
    return h + q @ Vector((side, -fwd, 0.02))


def hand_to(c, side, target, hand_dir=(0, 0, 1)):
    """Upper arm down-out, forearm aimed at a world point (hand ends near it)."""
    sx = 1 if side == "Left" else -1
    aim_local(c, f"mixamorig:{side}Arm", (sx * 0.35, -0.35, -0.85))
    bpy.context.view_layer.update()
    aim_bone(c, f"mixamorig:{side}ForeArm", Vector(target) - bone_world(c, f"mixamorig:{side}ForeArm"))
    aim_local(c, f"mixamorig:{side}Hand", hand_dir)


def whisper(c):
    """Gossip pose: right hand cupped beside his mouth, toward Bruna (his right)."""
    aim_local(c, "mixamorig:RightArm", (-0.3, -0.55, -0.55)); bpy.context.view_layer.update()
    t = mouth_pt(c, 0.07, -0.07)
    aim_bone(c, "mixamorig:RightForeArm", t - bone_world(c, "mixamorig:RightForeArm"))
    aim_local(c, "mixamorig:RightHand", (0.35, -0.2, 1))


def cough(c):
    aim_local(c, "mixamorig:RightArm", (-0.2, -0.8, -0.3)); bpy.context.view_layer.update()
    t = mouth_pt(c, 0.14, 0.0) + Vector((0, 0, 0.0))
    aim_bone(c, "mixamorig:RightForeArm", t - bone_world(c, "mixamorig:RightForeArm"))
    aim_local(c, "mixamorig:RightHand", (0.8, -0.3, 0.3))


def lean_table(c):
    for b, d in (("Spine", (0, -0.25, 1)), ("Spine1", (0, -0.45, 1)), ("Spine2", (0, -0.5, 1))):
        aim_local(c, f"mixamorig:{b}", d)
    aim_local(c, "mixamorig:Head", (0, -0.35, 1))
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(c, f"mixamorig:{side}Arm", (sx * 0.3, -0.55, -0.8)); aim_local(c, f"mixamorig:{side}ForeArm", (sx * 0.05, -0.25, -1))
        aim_local(c, f"mixamorig:{side}Hand", (sx * 0.05, -1, -0.15))


def hand_on_hip(c, side="Left"):
    sx = 1 if side == "Left" else -1
    aim_local(c, f"mixamorig:{side}Arm", (sx * 0.75, 0.15, -0.65)); aim_local(c, f"mixamorig:{side}ForeArm", (sx * -0.55, -0.35, -0.6))
    aim_local(c, f"mixamorig:{side}Hand", (sx * -0.4, -0.2, -0.8))


def point_at(c, target, side="Right"):
    bpy.context.view_layer.update()
    for b in ("Arm", "ForeArm", "Hand"):
        aim_bone(c, f"mixamorig:{side}{b}", Vector(target) - bone_world(c, f"mixamorig:{side}Arm"))


def puppets_up(c, spread=0.32, low=False):
    """Both hands raised in front of him (each wearing a puppet); low = reaching forward-down (over a bed)."""
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(c, f"mixamorig:{side}Arm", (sx * spread * 0.6, -0.8, -0.7) if low else (sx * spread, -0.85, -0.1))
        aim_local(c, f"mixamorig:{side}ForeArm", (sx * 0.05, -1, 0.35) if low else (sx * 0.05, -0.35, 1))
        aim_local(c, f"mixamorig:{side}Hand", (sx * 0.02, -0.2, 1))


# ---------------- puppets ----------------
SKIN_V, SKIN_J = (0.93, 0.74, 0.62), (0.36, 0.2, 0.12)
PUPPETS = []   # (root, jaw, phase, base_z)


def puppet(name, sleeve_rgb, skin_rgb, glow=False, s=1.0):
    """Hand puppet: sleeve + big round head with a hinged jaw + googly eyes. Faces -Y; origin at the sleeve bottom."""
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    def add(o): o.parent = root; return o
    sm = flat_mat(name + "sl", sleeve_rgb, 0.7); sk = flat_mat(name + "sk", skin_rgb, 0.55)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.065 * s, depth=0.3 * s, location=(0, 0, 0.15 * s)); add(bpy.context.object).data.materials.append(sm)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11 * s, location=(0, 0, 0.36 * s)); o = add(bpy.context.object); o.scale = (1, 0.95, 0.8); o.data.materials.append(sk)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.085 * s, location=(0, -0.02 * s, 0.33 * s)); o = add(bpy.context.object); o.scale = (1.05, 1, 0.5)
    o.data.materials.append(flat_mat(name + "mo", (0.45, 0.02, 0.05), 0.5))
    jp = bpy.data.objects.new(name + "jawp", None); bpy.context.collection.objects.link(jp); jp.parent = root; jp.location = (0, 0.04 * s, 0.31 * s)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.095 * s, location=(0, 0, 0)); jaw = bpy.context.object; jaw.parent = jp
    jaw.location = (0, -0.05 * s, -0.02 * s); jaw.scale = (1, 1, 0.42); jaw.data.materials.append(sk)
    em = flat_mat(name + "ey", (1, 1, 1), 0.3, emit=(1, 1, 1) if glow else None, strength=25 if glow else 0)
    for ex in (-0.045, 0.045):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035 * s, location=(ex * s, -0.075 * s, 0.44 * s)); add(bpy.context.object).data.materials.append(em)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.016 * s, location=(ex * s, -0.105 * s, 0.44 * s)); add(bpy.context.object).data.materials.append(flat_mat(name + "pu", (0.02, 0.02, 0.02), 0.2))
    return root, jp


def talk_puppets(f):
    t = f / 30.0
    for root, jp, ph, bz in PUPPETS:
        k = math.sin(2 * math.pi * 3.2 * t + ph)
        jp.rotation_euler = (math.radians(18 + 16 * k), 0, 0)
        if bz is not None: root.location.z = bz + 0.025 * math.sin(2 * math.pi * 1.6 * t + ph)


def puppet_on(ch, side, root, jp, ph):
    """Puppet rides on the hand (KEEP), mouth flapping."""
    def fn(c):
        bpy.context.view_layer.update()
        hd = bone_world(c, f"mixamorig:{side}Hand")
        root.location = hd + Vector((0, 0, -0.12))
        root.rotation_euler = (0, 0, c["root"].matrix_world.to_euler().z + (0.25 if side == "Left" else -0.25))
        k = math.sin(2 * math.pi * 3.2 * FRAME / 30 + ph); jp.rotation_euler = (math.radians(18 + 16 * k), 0, 0)
    keep(ch, fn)


def puppet_pair(ch, glow=False, low=False):
    pv = puppet("pupV", (0.92, 0.92, 0.9), SKIN_V, glow); pj = puppet("pupJ", (0.95, 0.68, 0.05), SKIN_J, glow)
    keep(ch, lambda c: puppets_up(c, 0.32, low))
    puppet_on(ch, "Right", *pv, 0.0); puppet_on(ch, "Left", *pj, 1.7)


# ---------------- shots (cuts on the original's: 0 1.83 2.73 6.5 8.63 10.2 12.3 13.53 15.37 18.7 20.03 22.07 24.53 | 27.22) ----------------
def shot_f01():
    """FRAME 0 HOOK: Valdir big and front-on, mega grin, hand cupped by his mouth, gossiping to Bruna; door behind."""
    copa()
    v = person("valdir", "Idle", 30, (0.15, 0.95, 0), math.radians(-12), fc=MEGA); keep(v, whisper)
    b = person("bruna", "Idle", 50, (-0.3, 1.1, 0), math.radians(-60), shirt_rgb=RED11, fc=STARE)
    c = mug("bcup", (0.95, 0.95, 0.95), 0.035, 0.07); keep(b, cup_arm); keep(b, in_hand(b, c))
    aim_local(b, "mixamorig:Head", (0.25, -0.1, 1))
    h = head(v)
    camera(h + Vector((-0.2, -1.0, -0.12)), h + Vector((-0.2, 0, -0.2)), lens=26, dof=0.95, fstop=4)
    globals()["PUSH"] = 0.18
    render(OUT)


def shot_f02():
    """'e a pessoa entra': wider; Jefferson walks in through the door with his red mug; Valdir and Bruna turn."""
    copa()
    v = person("valdir", "Idle", 30, (-0.1, 0.75, 0), math.radians(-12), fc=MEGA); keep(v, whisper)
    b = person("bruna", "Idle", 50, (-0.62, 0.85, 0), math.radians(-60), shirt_rgb=RED11, fc=STARE)
    c = mug("bcup", (0.95, 0.95, 0.95), 0.035, 0.07); keep(b, cup_arm); keep(b, in_hand(b, c))
    j = walker("jefferson", 8, (DOOR_X - 0.05, BACK_Y + 0.5, 0), math.radians(10), fc=DEADPAN); WALKERS[-1] = (j, "Walking", 8, 0.75)
    m = mug(); keep(j, cup_arm); keep(j, in_hand(j, m))
    camera((-0.45, -0.75, 1.5), (0.35, 1.5, 1.2), lens=22, dof=1.75, fstop=5.6)
    render(OUT)


def shot_f03():
    """'a maioria das pessoas tosse e muda de assunto. Isso é um erro.': Valdir coughs into his fist, then leans on the table."""
    copa()
    v = person("valdir", "Idle", 30, (0, 0.82, 0), 0, fc=DEADPAN)
    j = person("jefferson", "Idle", 30, (DOOR_X, BACK_Y + 0.15, 0), math.radians(15), fc=DEADPAN)
    m = mug(); keep(j, cup_arm); keep(j, in_hand(j, m))
    def pose(c):
        if FRAME < 42: cough(c); rot_bone(c, "mixamorig:Spine2", (1, 0, 0), 6 * abs(math.sin(math.pi * FRAME / 9)))
        else: lean_table(c)
    keep(v, pose)
    def upd(f, u):
        face(v, {"jawOpen": 0.3, "eyeSquintLeft": 0.6, "eyeSquintRight": 0.6, "mouthFunnel": 0.3} if f < 42 else DEADPAN)
    globals()["UPDATE"] = upd
    camera((0.05, -0.25, 1.45), (0, 0.82, 1.25), lens=24, dof=1.1, fstop=4)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_f04():
    """'Veja bem, ele ouviu o nome dele.': over Valdir's shoulder; Jefferson in the doorway, hand on hip, mug, deadpan."""
    copa()
    v = person("valdir", "Idle", 30, (0.2, -0.2, 0), math.radians(170), fc=DEADPAN)
    j = person("jefferson", "Idle", 30, (DOOR_X - 0.05, BACK_Y - 0.15, 0), math.radians(12), fc=DEADPAN)
    m = mug(); keep(j, cup_arm); keep(j, in_hand(j, m)); keep(j, hand_on_hip)
    hv = head(v); hj = head(j)
    camera(hv + Vector((-0.42, -0.55, 0.0)), hj + Vector((0, 0, -0.35)), lens=30, dof=(hj - hv).length + 0.6, fstop=4)
    render(OUT)


def shot_f05():
    """'São três passos.': Valdir turns from the counter to camera, gag arm locked across his chest, grin."""
    copa()
    v = person("valdir", "Idle", 30, (-1.3, 1.5, 0), math.pi, fc=GRIN); keep(v, strut_lock)
    def upd(f, u):
        k = min(1.0, f / 14.0); k = k * k * (3 - 2 * k)
        v["root"].rotation_euler.z = math.pi * (1 - k) + math.radians(-5) * k
    globals()["UPDATE"] = upd
    camera((-1.25, 0.25, 1.4), (-1.3, 1.5, 1.2), lens=26, dof=1.3, fstop=4)
    render(OUT)


def shot_f06():
    """'Primeiro, não pare.': wide; Valdir sambas in front of the counter, grin, keeping eye contact."""
    copa()
    v = clip("valdir", "SambaDefile", 40, (-1.3, 1.45, 0), 0, fc=MEGA)
    camera((-1.15, -0.55, 1.15), (-1.3, 1.45, 1.0), lens=22, dof=2.0, fstop=5.6)
    globals()["PUSH"] = 0.1
    render(OUT)


def shot_f07():
    """'Termine a frase.': side-on; Valdir points right in Jefferson's face at the door."""
    copa()
    j = person("jefferson", "Idle", 30, (0.75, 1.45, 0), math.radians(-90), fc=DEADPAN)
    m = mug(); keep(j, cup_arm); keep(j, in_hand(j, m))
    v = person("valdir", "Idle", 30, (0.05, 1.45, 0), math.radians(90), fc=MEGA)
    keep(v, lambda c: point_at(c, head(j) + Vector((0, 0, -0.08))))
    hv = head(v); hj = head(j)
    camera((0.42, -0.35, 1.55), ((hv + hj) / 2) + Vector((0, 0, -0.2)), lens=26, dof=1.85, fstop=4)
    render(OUT)


def shot_f08():
    """'Olho no olho.': extreme close-up, Valdir staring, no blink."""
    copa()
    v = person("valdir", "Idle", 30, (0, 0.9, 0), 0, fc={"eyeWideLeft": 0.9, "eyeWideRight": 0.9, "browDownLeft": 0.2, "browDownRight": 0.2, "mouthPressLeft": 0.3, "mouthPressRight": 0.3})
    globals()["LIFE"] = False
    h = head(v) + Vector((0, 0, -0.06))
    light("AREA", h + Vector((0.3, -0.8, 0.3)), 40, (1, 0.96, 0.9), target=h, size=0.8)
    camera(h + Vector((0, -0.6, 0.02)), h + Vector((0, 0, 0.03)), lens=40, dof=0.6, fstop=4)
    globals()["PUSH"] = 0.15
    render(OUT)


def stage(x=0.0, y=0.35):
    """Puppet theatre on the table: red frame, yellow trim, dark backdrop, sign on top."""
    red = flat_mat("stred", (0.75, 0.08, 0.1), 0.5); yel = flat_mat("styel", (1.0, 0.72, 0.08), 0.4)
    z0 = TABLE_TOP; W, Hb, Ho, Ht = 0.95, 0.2, 0.36, 0.14
    box("stB", (W, 0.06, Hb), (x, y, z0 + Hb / 2), red)
    box("stT", (W, 0.06, Ht), (x, y, z0 + Hb + Ho + Ht / 2), red)
    for sx in (-1, 1): box("stS", (0.14, 0.06, Ho), (x + sx * (W / 2 - 0.07), y, z0 + Hb + Ho / 2), red)
    box("sttrim", (W - 0.26, 0.065, 0.02), (x, y, z0 + Hb), yel); box("sttrim2", (W - 0.26, 0.065, 0.02), (x, y, z0 + Hb + Ho), yel)
    box("stback", (W, 0.02, Ho + 0.1), (x, y + 0.32, z0 + Hb + Ho / 2), flat_mat("stbk", (0.05, 0.06, 0.25), 0.8))
    for sx in (-1, 1): box("stcurt", (0.1, 0.03, Ho), (x + sx * (W / 2 - 0.19), y - 0.04, z0 + Hb + Ho / 2), flat_mat("stcur", (0.55, 0.05, 0.12), 0.9))
    card("stsign", f"{T11}/stage_sign.png", W * 0.9, (x, y - 0.035, z0 + Hb + Ho + Ht / 2), (math.pi / 2, 0, 0))
    return z0 + Hb - 0.13


def shot_f09():
    """'Segundo, conte o resto. Tudinho.': night copa; puppet theatre on the table, Valdir's head above it; Jefferson watching from behind."""
    copa(night_time=True)
    zb = stage()
    v = person("valdir", "Idle", 30, (0, 0.95, 0), 0, fc=GRIN); glow_eyes(v, 60)
    for nm, sl, sk, x, ph in (("pupV", (0.92, 0.92, 0.9), SKIN_V, -0.14, 0.0), ("pupJ", (0.95, 0.68, 0.05), SKIN_J, 0.14, 1.7)):
        r, jp = puppet(nm, sl, sk); r.location = (x, 0.42, zb); r.rotation_euler = (0, 0, -0.25 if x < 0 else 0.25); PUPPETS.append((r, jp, ph, zb))
    j = person("jefferson", "Idle", 30, (-0.38, -0.55, 0), math.radians(185), fc=DEADPAN)
    m = mug(); keep(j, cup_arm); keep(j, in_hand(j, m))
    globals()["UPDATE"] = lambda f, u: talk_puppets(f)
    talk_puppets(0)
    hj = head(j)
    camera((0.15, -1.3, 1.5), (0, 0.4, 1.2), lens=26, dof=1.75, fstop=4)
    globals()["PUSH"] = 0.15
    render(OUT)


def shot_f10():
    """'Com fantoches.': close-up on the two puppets, eyes glowing; Valdir's glowing eyes above the stage."""
    copa(night_time=True)
    zb = stage()
    v = person("valdir", "Idle", 30, (0, 0.95, 0), 0, fc=GRIN); glow_eyes(v, 60)
    for nm, sl, sk, x, ph in (("pupV", (0.92, 0.92, 0.9), SKIN_V, -0.14, 0.0), ("pupJ", (0.95, 0.68, 0.05), SKIN_J, 0.14, 1.7)):
        r, jp = puppet(nm, sl, sk, glow=True); r.location = (x, 0.42, zb); r.rotation_euler = (0, 0, -0.25 if x < 0 else 0.25); PUPPETS.append((r, jp, ph, zb))
    globals()["UPDATE"] = lambda f, u: talk_puppets(f)
    talk_puppets(0)
    light("AREA", (0, -0.6, 1.4), 12, (1, 0.85, 0.65), target=(0, 0.4, 1.2), size=0.6)
    camera((0, -0.8, 1.28), (0, 0.42, 1.36), lens=30, dof=1.2, fstop=2.8)
    globals()["PUSH"] = 0.2
    render(OUT)


def shot_f11():
    """'Terceiro, siga ele até em casa.': night street; Jefferson walks home toward camera, Valdir right behind him with a puppet on each hand."""
    night_street()
    lamppost(-1.0, 5.0)
    j = walker("jefferson", 4, (-0.15, 3.2, 0), 0, fc=DEADPAN)
    v = walker("valdir", 18, (0.45, 4.3, 0), 0, fc=GRIN); glow_eyes(v, 50)
    puppet_pair(v, glow=True)
    light("AREA", (0.3, 0.6, 2.2), 90, (0.75, 0.8, 1.0), target=(0.1, 3.8, 1.3), size=2)
    camera((0.1, 1.0, 1.5), (0.15, 4.0, 1.35), lens=28, dof=2.4, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def shot_f12():
    """'Fique do lado da cama. Continue.': from Jefferson's pillow; the bedroom door is open, lit hallway, Valdir comes in with the puppets."""
    L, j = jbed()
    face(j, AWAKE)
    dx = -0.7
    box("doorlight", (0.9, 0.02, 2.05), (dx, -1.885, 1.02), flat_mat("hall", (1, 0.9, 0.7), 0.5, emit=(1, 0.85, 0.6), strength=2.5))
    box("dleafB", (0.06, 0.85, 2.0), (dx - 0.45, -1.45, 1.0), flat_mat("dleafbm", (0.55, 0.45, 0.35), 0.6))
    light("SPOT", (dx, -2.3, 2.0), 260, (1, 0.85, 0.6), target=(L["cx"], 0.5, 0.5), spot=60)
    v = walker("valdir", 10, (dx, -1.75, 0), math.pi, fc=GRIN); WALKERS[-1] = (v, "Walking", 10, 0.55); glow_eyes(v, 60)
    puppet_pair(v, glow=True)
    hj = bone_world(j, "mixamorig:Head")
    camera(hj + Vector((0.38, 0.3, 0.5)), (dx + 0.2, -1.6, 1.0), lens=22, dof=2.8, fstop=4)
    render(OUT)


def shot_f13():
    """'Ele precisa ouvir o final, porque…': bedside; Jefferson wide awake in bed, Valdir looming over him, puppets talking at him."""
    L, j = jbed()
    face(j, AWAKE)
    v = person("valdir", "Idle", 30, (L["cx"] + 0.62, L["head_y"] - 0.45, 0), math.radians(-90 - 30), fc=GRIN); glow_eyes(v, 60)
    puppet_pair(v, glow=True, low=True)
    light("AREA", (L["cx"] + 0.2, L["head_y"] - 1.5, 1.6), 30, (0.8, 0.85, 1.0), target=(L["cx"], L["head_y"], 0.7), size=1)
    camera((L["cx"] - 0.65, L["head_y"] - 1.35, 1.2), (L["cx"] + 0.3, L["head_y"] - 0.2, 1.12), lens=20, dof=1.55, fstop=4)
    globals()["PUSH"] = 0.15
    render(OUT)
