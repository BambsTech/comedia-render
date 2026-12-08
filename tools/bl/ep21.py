# EP21 "cadeira": exact scene-by-scene copy of animate_cloud DgbCjBKBIr0 (chair squeak sounds like a fart). exec'd by shot.py after ep20.py.
# Shots shot_v01..v13. Cuts: 0 2.2 4.37 8.33 10.73 12.23 14.8 16.4 18.4 19.6 20.7 22.7 24.7 | 27.1
T21 = ROOT + "/ep21_cadeira/tex"
CH_RED = (0.72, 0.03, 0.04)
CH_BROWN = (0.28, 0.15, 0.07)
STRAW = (0.86, 0.66, 0.34)
WIDE = dict(DEADPAN, eyeWideLeft=0.9, eyeWideRight=0.9, browInnerUp=0.5, mouthPressLeft=0.5, mouthPressRight=0.5)
ROW = {"valdir": 0.0, "jefferson": 0.62, "seu_jorge_priest": 1.24, "bruna": 1.86, "dona_cida": 2.48}
ROW_Y = 0.3
STRIPE = (0.55, 0.65, 0.95)


def wchair(name="wch", rgb=CH_RED):
    """Ladder-back wooden chair with a straw seat, built at the origin (sitter faces -Y), parented to an empty."""
    e = bpy.data.objects.new(name, None); scn.collection.objects.link(e)
    fm = flat_mat(name + "f", rgb, 0.4); sm = flat_mat(name + "s", STRAW, 0.85)
    P = [soft_box(name + "seat", (0.42, 0.40, 0.04), (0, 0, 0.45), sm, 0.012, 1)]
    for ly, xs in ((-0.2, (0.44, 0.035)), (0.2, (0.44, 0.035))): P.append(box(name + "rim", (xs[0], xs[1], 0.05), (0, ly, 0.445), fm))
    for lx in (-0.21, 0.21): P.append(box(name + "rim", (0.035, 0.44, 0.05), (lx, 0, 0.445), fm))
    for lx in (-0.2, 0.2):
        for ly in (-0.19, 0.19):
            h = 1.02 if ly > 0 else 0.45
            P.append(box(name + "leg", (0.04, 0.04, h), (lx, ly, h / 2), fm))
    for z in (0.64, 0.78, 0.92): P.append(box(name + "slat", (0.4, 0.03, 0.075), (0, 0.19, z), fm))
    for ly in (-0.19, 0.19): P.append(box(name + "str", (0.4, 0.025, 0.025), (0, ly, 0.16), fm))
    for lx in (-0.2, 0.2): P.append(box(name + "str", (0.025, 0.38, 0.025), (lx, 0, 0.2), fm))
    for p in P: p.parent = e
    return e


def on_bone(o, c, bone):
    """Attach a prop to a bone, keeping where it is now."""
    bpy.context.view_layer.update()
    mw = o.matrix_world.copy()
    o.parent = c["arm"]; o.parent_type = "BONE"; o.parent_bone = bone
    bpy.context.view_layer.update(); o.matrix_world = mw


def ride(c, e):
    """Character moves with the chair (for rocking)."""
    bpy.context.view_layer.update()
    c["root"].parent = e; c["root"].matrix_parent_inverse = e.matrix_world.inverted()


def sit_on(name, x, y, rot_z=0.0, rgb=CH_BROWN, fc=None, shirt_rgb=None, lap=True):
    e = wchair("ch_" + name, rgb); e.location = (x, y, 0); e.rotation_euler.z = rot_z
    c = person(name, "SittingChair", 30, (x, y, 0), rot_z, down=False, shirt_rgb=shirt_rgb, fc=fc)
    q = Quaternion((0, 0, 1), rot_z)
    sit_at(c, Vector((x, y, 0.47)) + q @ Vector((0, 0.02, 0)))
    if lap: lap_arms(c)
    keep(c, chair_legs)
    return c, e


def hat(c):
    straw = flat_mat("straw", (0.92, 0.8, 0.5), 0.8)
    h = bone_world(c, "mixamorig:Head")
    bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.012, location=h + Vector((0, 0, 0.19)))
    b = bpy.context.object; b.data.materials.append(straw)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.115, depth=0.1, location=h + Vector((0, 0, 0.24)))
    t = bpy.context.object; t.data.materials.append(straw)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.118, depth=0.025, location=h + Vector((0, 0, 0.205)))
    r = bpy.context.object; r.data.materials.append(flat_mat("band", (0.75, 0.08, 0.1), 0.5))
    for o in (b, t, r): on_bone(o, c, "mixamorig:Head")


def tourist_cam(c):
    s = bone_world(c, "mixamorig:Spine2"); q = c["root"].matrix_world.to_quaternion()
    cam = box("tcam", (0.14, 0.07, 0.09), s + q @ Vector((0, -0.17, -0.12)), flat_mat("tcamm", (0.05, 0.05, 0.06), 0.3))
    on_bone(cam, c, "mixamorig:Spine2")


def tie(c):
    s = bone_world(c, "mixamorig:Spine2"); q = c["root"].matrix_world.to_quaternion()
    t = box("tie", (0.05, 0.02, 0.3), s + q @ Vector((0, -0.15, 0.0)), flat_mat("tiem", (0.8, 0.05, 0.08), 0.5))
    on_bone(t, c, "mixamorig:Spine2")


def waiting_room():
    """Pale grey walls over a blue dado, dark wood floor, sign + clock + picture, a row of chairs along the back wall."""
    global EXPO, VT; EXPO = -0.6; VT = "AgX"
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.35)
    plane("floor", (14, 10), (0.5, 0, 0), mat=tex_mat("wfloor", "wood_floor", 0.7, tint=(0.55, 0.33, 0.2)))
    plane("ceil", (14, 10), (0.5, 0, 2.7), rot=(math.pi, 0, 0), mat=flat_mat("wceil", (0.9, 0.88, 0.82), 0.9))
    up = flat_mat("wup", (0.86, 0.87, 0.84), 0.85); lo = flat_mat("wlo", (0.38, 0.56, 0.68), 0.7)
    BW = 0.75
    box("wall_up", (14, 0.04, 1.75), (0.5, BW, 1.825), up); box("wall_lo", (14, 0.04, 0.95), (0.5, BW, 0.475), lo)
    box("rail", (14, 0.05, 0.05), (0.5, BW - 0.03, 0.96), flat_mat("rail", (0.95, 0.95, 0.93), 0.5))
    box("side_up", (0.04, 10, 1.75), (4.2, -4, 1.825), up); box("side_lo", (0.04, 10, 0.95), (4.2, -4, 0.475), lo)
    box("skirt", (14, 0.03, 0.1), (0.5, BW - 0.03, 0.05), flat_mat("skirt", (0.25, 0.15, 0.08), 0.6))
    card("sign", f"{T21}/sign.png", 0.5, (-0.42, BW - 0.025, 1.68), (math.pi / 2, 0, 0))
    card("picture", f"{T21}/picture.png", 0.42, (1.9, BW - 0.025, 1.62), (math.pi / 2, 0, 0))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.16, depth=0.04, location=(0.9, BW - 0.03, 2.3), rotation=(math.pi / 2, 0, 0))
    bpy.context.object.data.materials.append(flat_mat("clockrim", (0.2, 0.25, 0.35), 0.4))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.14, depth=0.01, location=(0.9, BW - 0.055, 2.3), rotation=(math.pi / 2, 0, 0))
    bpy.context.object.data.materials.append(flat_mat("clockface", (0.97, 0.97, 0.97), 0.3))
    k = flat_mat("hands", (0.05, 0.05, 0.05), 0.4)
    box("hh", (0.012, 0.005, 0.08), (0.9, BW - 0.065, 2.33), k); box("mh", (0.1, 0.005, 0.01), (0.94, BW - 0.065, 2.3), k)
    for x in (-1.24, -0.62, 3.1):
        e = wchair("empty", CH_BROWN); e.location = (x, ROW_Y, 0)
    light("AREA", (0.8, -1.0, 2.6), 380, (1, 0.97, 0.92), target=(0.8, 0.3, 0.5), size=5)
    light("AREA", (0.5, -3.0, 1.6), 160, (1, 0.98, 0.95), target=(0.5, 0.3, 1.0), size=4)
    light("AREA", (3.6, -1.0, 2.2), 60, (1, 0.95, 0.9), target=(1.5, 0.3, 0.8), size=2)


def cast(valdir=True, who=("jefferson", "seu_jorge_priest", "bruna", "dona_cida"), vfc=None):
    """Seat the row. Returns dict name -> (char, chair)."""
    P = {}
    if valdir: P["valdir"] = sit_on("valdir", ROW["valdir"], ROW_Y, rgb=CH_RED, fc=vfc or WIDE)
    for n in who:
        rgb = {"jefferson": None, "seu_jorge_priest": None, "bruna": (0.85, 0.1, 0.12), "dona_cida": (0.1, 0.72, 0.7)}[n]
        c, e = sit_on(n, ROW[n], ROW_Y, rgb=CH_BROWN, fc=DEADPAN, shirt_rgb=rgb)
        if n == "seu_jorge_priest": suit(c, (0.08, 0.1, 0.25)); tie(c)
        if n == "dona_cida": hat(c); tourist_cam(c)
        P[n] = (c, e)
    return P


def grip_seat(c, e):
    """Hands out at the sides gripping the seat edge."""
    bpy.context.view_layer.update()
    M = e.matrix_world
    for side, sx in (("Left", 1), ("Right", -1)):
        hand_to(c, side, M @ Vector((sx * 0.26, -0.05, 0.47)), (sx * 0.3, -0.2, -1))


def rock(e, deg, hz=1.5, f0=0, f1=9999):
    a = deg * math.sin(2 * math.pi * hz * (FRAME - f0) / 30) if f0 <= FRAME <= f1 else 0.0
    e.rotation_euler.y = math.radians(a)


def nose(c, side="Right"):
    """Hand clamped over nose and mouth."""
    sx = 1 if side == "Left" else -1
    aim_local(c, f"mixamorig:{side}Arm", (sx * 0.2, -0.75, -0.6)); bpy.context.view_layer.update()
    t = mouth_pt(c, 0.12, 0.0) + Vector((0, 0, 0.03))
    aim_bone(c, f"mixamorig:{side}ForeArm", t - bone_world(c, f"mixamorig:{side}ForeArm"))
    aim_local(c, f"mixamorig:{side}Hand", (-sx * 0.8, -0.3, 0.4))


def vsign(c, up=1.0, side="Left"):
    """Two fingers raised high ('twice'); up=0 → hand on lap."""
    sx = 1 if side == "Left" else -1
    a0, a1 = Vector((sx * 0.12, -0.35, -1)), Vector((sx * 0.55, -0.2, 0.75))
    f0, f1 = Vector((sx * -0.15, -1, -0.15)), Vector((sx * -0.15, -0.3, 1))
    aim_local(c, f"mixamorig:{side}Arm", a0.lerp(a1, up)); aim_local(c, f"mixamorig:{side}ForeArm", f0.lerp(f1, up))
    aim_local(c, f"mixamorig:{side}Hand", Vector((0, -1, -0.2)).lerp(Vector((sx * 0.05, -0.15, 1)), up))
    if up > 0.3: curl(c, side, ("Ring", "Pinky", "Thumb"), 80, ("Index", "Middle"))


def overhead(c, e, sway=6.0, tilt=12.0, hz=0.9):
    """Both arms straight up, chair held by its legs above the head."""
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(c, f"mixamorig:{side}Arm", (sx * 0.28, -0.05, 1))
        aim_local(c, f"mixamorig:{side}ForeArm", (sx * 0.05, -0.05, 1))
        aim_local(c, f"mixamorig:{side}Hand", (0, 0.05, 1))
    bpy.context.view_layer.update()
    q = c["root"].matrix_world.to_quaternion()
    p = (hand_pt(c, "Left") + hand_pt(c, "Right")) / 2
    a = tilt + sway * math.sin(2 * math.pi * hz * FRAME / 30)
    R = q @ Quaternion((0, 1, 0), math.radians(a))
    e.rotation_mode = "QUATERNION"; e.rotation_quaternion = R
    e.location = p + R @ Vector((0, 0, 0.02))


def squeak_lines(c0, f_on, f_off, n=6):
    """White cartoon motion dashes round the chair legs, flickering between f_on and f_off."""
    m = flat_mat("sq", (1, 1, 1), 0.3, emit=(1, 1, 1), strength=3)
    D = []
    for k in range(n):
        a = math.radians(-60 + k * (120 / (n - 1)) + (180 if k % 2 else 0))
        sx = -1 if k % 2 else 1
        p = Vector(c0) + Vector((sx * (0.3 + 0.06 * (k % 3)), -0.25, 0.08 + 0.1 * (k // 2)))
        d = box(f"sq{k}", (0.012, 0.012, 0.09), (0, 0, 0), m)
        d.location = p; d.rotation_euler = (0, sx * math.radians(35 + 15 * (k % 2)), 0)
        D.append(d)
    def upd(f, u):
        for k, d in enumerate(D):
            on = f_on <= f <= f_off and ((f + k * 2) // 3) % 2 == 0
            d.scale = (1, 1, 1) if on else (0.001, 0.001, 0.001)
    return upd


def chain(*fns):
    fns = [f for f in fns if f]
    def g(f, u):
        for h in fns: h(f, u)
    return g


# ---------------- WAITING ROOM ----------------
def frame0_v():
    waiting_room(); P = cast()
    v, e = P["valdir"]; j = P["jefferson"][0]
    def vf(c):
        rock(e, 2.5, 3.0, 12, 40)
        if FRAME < 16: lap_arms(c)
        else:
            u = ramp(16, 24); q = c["root"].matrix_world.to_quaternion(); hp = bone_world(c, "mixamorig:Hips")
            for side, sx in (("Left", 1), ("Right", -1)):
                t = hp + q @ Vector((sx * (0.2 + 0.14 * u), -0.38, 0.12 + 0.12 * u))
                hand_to(c, side, t, (sx * 0.5, -1, 0.15 * u))
    ride(v, e); keep(v, vf)
    keep(j, lambda c: head_yaw(c, 25 * ramp(30, 44)))
    globals()["UPDATE"] = squeak_lines((0, ROW_Y, 0), 16, 44)
    camera((0.03, -1.85, 0.98), (0.03, ROW_Y, 0.9), lens=35, dof=2.15, fstop=5.6)
    globals()["PUSH"] = 0.05
    return P


def shot_v01():
    """FRAME 0: 'Se você faz a cadeira ranger': Valdir on the red chair, the chair squeaks (motion dashes), hands fly off his knees."""
    frame0_v(); render(OUT)


def shot_v02():
    """'e parece que você peidou': low angle along the row from Valdir's side, everyone staring at him, Jefferson's hand over his nose."""
    waiting_room(); P = cast()
    j = P["jefferson"][0]; keep(j, lambda c: (nose(c), head_yaw(c, 30)))
    for n, deg in (("seu_jorge_priest", 38), ("bruna", 42), ("dona_cida", 45)):
        keep(P[n][0], lambda c, d=deg: head_yaw(c, d, -4))
    keep(P["valdir"][0], lambda c: head_yaw(c, -12))
    camera((-0.35, -0.8, 0.66), (2.2, 0.55, 1.15), lens=24, dof=1.6, fstop=4)
    globals()["PUSH"] = 0.04
    render(OUT)


def shot_v03():
    """'a maioria das pessoas range de novo pra provar. / Erro.': Valdir rocks the red chair side to side gripping the seat; Jefferson covers his nose; stops dead on 'Erro.'."""
    waiting_room(); P = cast(vfc=dict(DEADPAN, browInnerUp=0.4))
    v, e = P["valdir"]; j = P["jefferson"][0]
    ride(v, e)
    keep(v, lambda c: (rock(e, 5.0, 1.6, 0, 76), grip_seat(c, e), head_yaw(c, -30 * ramp(84, 96))))
    keep(j, lambda c: (nose(c), head_yaw(c, 22 + 10 * math.sin(FRAME / 9))))
    camera((-0.15, -1.95, 1.0), (0.3, ROW_Y, 0.82), lens=35, dof=2.3, fstop=5.6)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_v04():
    """'Veja bem: agora foram duas vezes.': camera trucks along the row (tourist → wig → suit), each head turns; lands on Jefferson raising two fingers."""
    waiting_room(); P = cast()
    for n, f0 in (("dona_cida", 2), ("bruna", 14), ("seu_jorge_priest", 26)):
        keep(P[n][0], lambda c, a=f0: head_yaw(c, 50 * ramp(a, a + 6), -5))
    keep(P["jefferson"][0], lambda c: (vsign(c, ramp(46, 54)), head_yaw(c, 30 * (1 - ramp(46, 54)))))
    cam = camera((2.48, -0.95, 1.02), (2.48, ROW_Y, 0.98), lens=40, dof=1.25, fstop=2.8)
    def upd(f, u):
        s = ramp(4, 40); s = s * s * (3 - 2 * s)
        x = 2.48 + (0.68 - 2.48) * s
        r = ramp(40, 54); cam.location = Vector((x, -0.95 - 0.35 * r, 1.02 + 0.12 * r))
        cam.rotation_euler = (Vector((x, ROW_Y, 0.98 + 0.3 * r)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    globals()["UPDATE"] = upd; globals()["PUSH"] = 0.0
    render(OUT)


def shot_v05():
    """'duas vezes' beat: medium on Valdir + Jefferson, two fingers held high, then the hand drops back to his nose."""
    waiting_room(); P = cast(vfc=DEADPAN)
    def jf(c):
        if FRAME < 22: vsign(c, 1.0)
        else: vsign(c, 1 - ramp(22, 30)); nose(c) if FRAME >= 30 else None
    keep(P["jefferson"][0], jf)
    keep(P["valdir"][0], lambda c: head_yaw(c, -20))
    camera((0.32, -1.75, 1.3), (0.32, ROW_Y, 1.22), lens=35, dof=2.05, fstop=4)
    render(OUT)


def shot_v06():
    """'São três passos. / Primeiro, range de novo.': front wide, Valdir bolt upright, Jefferson covering his nose and turning away; squeak again."""
    waiting_room(); P = cast(vfc=dict(DEADPAN, eyeWideLeft=0.5, eyeWideRight=0.5))
    v, e = P["valdir"]; ride(v, e)
    keep(v, lambda c: (rock(e, 3.5, 3.0, 52, 70), head_yaw(c, -25)))
    keep(P["jefferson"][0], lambda c: (nose(c), head_yaw(c, 25 + 20 * ramp(54, 60), 10 * ramp(54, 60))))
    camera((0.3, -1.95, 0.85), (0.3, ROW_Y, 0.78), lens=35, dof=2.25, fstop=5.6)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_v07():
    """'Mais alto. Não pisque.': close on Valdir staring sideways at Jefferson, unblinking; sign behind."""
    waiting_room(); P = cast(vfc=dict(DEADPAN, eyeWideLeft=0.7, eyeWideRight=0.7, browDownLeft=0.4, browDownRight=0.4))
    v = P["valdir"][0]; keep(v, lambda c: head_yaw(c, -38))
    keep(P["jefferson"][0], nose)
    globals()["LIFE"] = False
    h = head(v)
    camera(h + Vector((-0.3, -1.05, -0.12)), h + Vector((0.1, 0, -0.2)), lens=40, dof=1.1, fstop=2.8)
    globals()["PUSH"] = 0.08
    render(OUT)


# ---------------- STREETS / SHOPS ----------------
def shop_street(night_mode=False):
    """Brick shopfronts with awnings on the right (+X), trees on the left, warm sunset or night sky."""
    global EXPO, VT
    if night_mode:
        night(-0.1, (2.5, 7, 0.35))
        sky_backdrop(world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.15), top=(0.01, 0.02, 0.12), horizon=(0.06, 0.08, 0.32), strength=1.0)
    else:
        EXPO = -0.6; VT = "AgX"
        sky_backdrop(world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.5), top=(0.55, 0.5, 0.8), horizon=(1.0, 0.62, 0.38), strength=1.5)
    plane("street", (30, 90), (0, 30, 0), mat=tex_mat("pave", "cobblestone_floor_001", 0.6, tint=(0.62, 0.45, 0.32) if not night_mode else (0.35, 0.28, 0.25)))
    for i in range(10):
        y = -2 + i * 4.2
        box(f"shopb{i}", (0.5, 4.2, 5.6), (3.05, y, 2.8), flat_mat(f"shb{i}", (0.45, 0.25, 0.18), 0.8))
        c = card(f"shop{i}", f"{T21}/shop{'n' if night_mode else 'd'}{i % 4}.png", 4.0, (2.78, y, 2.8), (0, 0, 0), emit=0.6 if night_mode else 0.15)
        face_to(c, (0, y, 2.8))
    for i in range(6):
        model("island_tree_01", (-2.6, 1 + i * 7, 0), i * 0.9, 1.15)
        box(f"lb{i}", (4, 6, 7 + (i % 3) * 2), (-7.5, 2 + i * 7, 3.5), flat_mat(f"lbm{i}", (0.55, 0.32, 0.25) if i % 2 else (0.7, 0.5, 0.4), 0.8))
    if night_mode:
        city = card("city", f"{T21}/citynight.png", 60, (0, 60, 10), (math.pi / 2, 0, 0), emit=1.0)
        for y in (2.0, 13.0, 24.0): lamppost(-1.4, y, 4.5)
        light("AREA", (0, -3.5, 2.5), 140, (0.6, 0.65, 1.0), target=(0, 2, 1.2), size=4)
    else:
        light("SUN", (-3, 20, 3), 3.0, (1.0, 0.62, 0.38), target=(0, 0, 0), size=3)
        light("AREA", (0, -4, 2.5), 200, (1.0, 0.85, 0.75), target=(0, 2, 1.2), size=5)


def chair_walk(night_mode=False):
    shop_street(night_mode)
    j = walker("jefferson", 8, (-0.45, 1.3, 0), 0, fc=DEADPAN)
    v = walker("valdir", 20, (0.5, 2.9, 0), 0, fc=DEADPAN)
    e = wchair("carry", CH_RED)
    keep(v, lambda c: overhead(c, e, 5, 14, 1.8))
    if night_mode: glow_eyes(v, 70)
    camera((0.05, -1.9, 1.05), (0.12, 2.0, 1.55), lens=30, dof=3.2, fstop=5.6); cam_track((0, -0.9, 0))
    globals()["PUSH"] = 0.0
    return j, v


def shot_v08():
    """'Segundo, leve a cadeira.': sunset shopping street, Jefferson walks at camera, Valdir behind with the red chair over his head."""
    chair_walk(False); render(OUT)


def store():
    global EXPO, VT; EXPO = -0.75; VT = "AgX"
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.3)
    fl = img_mat("tiles", f"{T21}/tiles.png", 0, 0.35)
    plane("sfloor", (10, 10), (0, 0, 0), mat=fl)
    wm = flat_mat("swall", (0.9, 0.9, 0.88), 0.7)
    box("sback", (10, 0.05, 3.2), (0, 2.2, 1.6), wm); box("sside", (0.05, 10, 3.2), (-2.2, 0, 1.6), wm)
    box("stripe", (10, 0.06, 0.22), (0, 2.16, 2.3), flat_mat("sred", (0.85, 0.06, 0.08), 0.5))
    box("stripe2", (0.06, 10, 0.22), (-2.16, 0, 2.3), flat_mat("sred", (0.85, 0.06, 0.08), 0.5))
    box("sceil", (10, 10, 0.05), (0, 0, 3.2), flat_mat("sceilm", (0.85, 0.85, 0.83), 0.8))
    box("tube", (2.4, 0.25, 0.04), (0, 0.6, 3.15), flat_mat("tube", (1, 1, 1), 0.2, emit=(1, 1, 1), strength=8))
    card("prices", f"{T21}/prices.png", 0.8, (1.25, 2.16, 1.85), (math.pi / 2, 0, 0), emit=1.2)
    box("fridge", (0.7, 0.6, 2.0), (1.9, 1.4, 1.0), flat_mat("fridge", (0.12, 0.12, 0.14), 0.3))
    light("AREA", (0, 0.6, 3.0), 450, (1, 1, 0.98), target=(0, 0.6, 0), size=3)
    light("AREA", (0, -2.5, 1.6), 120, (1, 0.98, 0.95), target=(0, 0.6, 1.0), size=3)


def shot_v09():
    """'Aonde ele for,': convenience store, Jefferson standing, Valdir sat on the red chair beside him, leaning back, staring up at him."""
    store()
    j = person("jefferson", "Idle", 30, (-0.42, 0.55, 0), math.radians(65), fc=DEADPAN)
    v, e = sit_on("valdir", 0.32, 0.65, math.radians(-35), rgb=CH_RED, fc=WIDE)
    keep(v, lambda c: (rot_bone(c, "mixamorig:Spine1", (1, 0, 0), -10), head_yaw(c, 0, -22)))
    keep(j, lambda c: head_yaw(c, -15, 8))
    camera((0.25, -1.7, 1.3), (0.0, 0.6, 1.0), lens=30, dof=2.3, fstop=5.6)
    render(OUT)


def toyshop():
    night(-0.05, (2.5, 7, 0.35))
    sky_backdrop(world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.2), top=(0.1, 0.1, 0.35), horizon=(0.4, 0.35, 0.7), strength=1.0)
    plane("tsw", (14, 10), (0, 0, 0), mat=tex_mat("tpave", "cobblestone_floor_001", 0.5, tint=(0.6, 0.55, 0.55)))
    box("tupper", (8, 0.3, 4.0), (0, 2.0, 4.6), flat_mat("tpurple", (0.38, 0.33, 0.62), 0.8))
    for x in (-2.6, -1.0, 0.6, 2.2):
        box("twin", (0.9, 0.05, 1.0), (x + 0.2, 1.83, 4.4), flat_mat("twl", (1, 0.85, 0.5), 0.3, emit=(1, 0.8, 0.45), strength=0.4))
    box("tband", (8, 0.35, 0.8), (0, 1.95, 2.6), flat_mat("tred", (0.85, 0.08, 0.1), 0.5))
    card("toys", f"{T21}/toys.png", 1.75, (0, 1.76, 2.6), (math.pi / 2, 0, 0), emit=0.6)
    card("shelves", f"{T21}/shelves.png", 4.0, (0, 1.95, 1.1), (math.pi / 2, 0, 0), emit=0.5)
    box("tbase", (8, 0.35, 0.12), (0, 1.95, 0.06), flat_mat("tred", (0.85, 0.08, 0.1), 0.5))
    pole = flat_mat("tpole", (0.15, 0.3, 0.75), 0.4)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=2.9, location=(0.62, 1.0, 1.45)); bpy.context.object.data.materials.append(pole)
    box("tsign", (0.14, 0.04, 0.5), (0.62, 0.97, 2.5), flat_mat("tsgn", (0.85, 0.1, 0.1), 0.5))
    light("AREA", (0, -2.2, 2.6), 260, (1, 0.92, 0.85), target=(0, 0.8, 1.0), size=4)
    light("AREA", (0, 1.4, 3.0), 60, (1, 0.9, 0.8), target=(0, 0.5, 0), size=3)


def shot_v10():
    """'range.': toy shop front at dusk, Valdir sat on the red chair with glowing eyes, Jefferson standing next to him, both face camera."""
    toyshop()
    v, e = sit_on("valdir", -0.6, 0.55, 0, rgb=CH_RED, fc=WIDE); glow_eyes(v, 70)
    j = person("jefferson", "Idle", 30, (0.42, 0.7, 0), 0, fc=DEADPAN)
    eye_lights(v, (-0.6, -1, 1.1))
    camera((-0.05, -3.0, 1.3), (-0.05, 0.9, 1.65), lens=28, dof=3.6, fstop=5.6)
    render(OUT)


def shot_v11():
    """'Terceiro, siga ele até em casa.': night street, Jefferson walks home, Valdir behind, chair overhead, eyes glowing."""
    chair_walk(True); render(OUT)


# ---------------- BEDROOM ----------------
def shot_v12():
    """'Sente do lado da cama': dark blue bedroom, Valdir stands holding the red chair up over his head, swaying, eyes glowing."""
    night(-0.1, (2.5, 7, 0.35)); L = bedroom(valdir=False)
    for o in list(bpy.data.objects):
        if o.name.startswith(("wall_front", "win_glass", "mull", "tran")): bpy.data.objects.remove(o)
    v = person("valdir", "Idle", 30, (1.25, L["y0"] + 0.2, 0), 0, fc=WIDE); glow_eyes(v, 70)
    e = wchair("carry", CH_RED)
    keep(v, lambda c: (overhead(c, e, 9, 10, 0.8), rot_bone(c, "mixamorig:Spine", (0, 1, 0), 5 * math.sin(2 * math.pi * 0.8 * FRAME / 30))))
    light("AREA", (0.3, -1.6, 2.4), 70, (1.0, 0.75, 0.45), target=(1.25, 0.2, 1.3), size=1.5)
    eye_lights(v, (1.25, -2, 1.6))
    camera((1.1, -2.6, 1.05), (1.2, 0.4, 1.55), lens=24, dof=2.95, fstop=5.6)
    render(OUT)


def bed_scene():
    night(-0.1, (2.5, 7, 0.35)); L = bedroom(valdir=False)
    for o in bpy.data.objects:
        if o.name.startswith("blanket"):
            o.data.materials.clear(); o.data.materials.append(img_mat("xadrez", f"{T4}/xadrez.png", 0))
    cx, hy, top = L["cx"], L["head_y"], L["top"]
    j = person("jefferson", "SittingChair", 30, (cx + 0.05, hy - 0.4, 0), 0, down=False, shirt_rgb=STRIPE, fc=dict(DEADPAN, eyeWideLeft=0.5, eyeWideRight=0.5))
    sit_at(j, (cx + 0.05, hy - 0.35, top + 0.02))
    def jlegs(c):
        for side, sx in (("Left", 1), ("Right", -1)):
            aim_local(c, f"mixamorig:{side}UpLeg", (sx * 0.1, -1, 0.02)); aim_local(c, f"mixamorig:{side}Leg", (sx * 0.02, -1, 0.0))
            aim_local(c, f"mixamorig:{side}Foot", (0, -0.2, 1))
        rot_bone(c, "mixamorig:Spine", (1, 0, 0), 8)
    keep(j, jlegs)
    pm = flat_mat("pil", (0.95, 0.94, 0.9), 0.8)
    pil = soft_box("jpil", (0.42, 0.1, 0.26), (0, 0, 0), pm, 0.06, 2)
    def hold(c):
        bpy.context.view_layer.update()
        q = c["root"].matrix_world.to_quaternion(); u = ramp(22, 32)
        p = (head(c) + q @ Vector((0, -0.2, -0.06))).lerp(bone_world(c, "mixamorig:Spine2") + q @ Vector((0, -0.3, -0.1)), u)
        pil.location = p; pil.rotation_euler = q.to_euler()
        for side, sx in (("Left", 1), ("Right", -1)):
            hand_to(c, side, p + q @ Vector((sx * 0.24, 0.02, 0)), (0, -0.3, 1))
        head_yaw(c, 28 * ramp(30, 40))
    keep(j, hold)
    v, e = sit_on("valdir", L["cx"] - L["W"] / 2 - 0.55, hy - 0.75, math.radians(55), rgb=CH_RED, fc=WIDE); glow_eyes(v, 70)
    keep(v, lambda c: head_yaw(c, -15))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.13, depth=0.22, location=(L["cx"] - L["W"] / 2 - 0.35, 1.2, 0.85))
    bpy.context.object.data.materials.append(flat_mat("shade", (1, 0.85, 0.6), 0.5, emit=(1, 0.7, 0.35), strength=6))
    light("POINT", (L["cx"] - L["W"] / 2 - 0.35, 1.1, 1.0), 60, (1.0, 0.7, 0.4))
    eye_lights(v, (cx, hy - 0.5, 0.9))
    return L, j, v


def shot_v13():
    """'Uma hora ele acredita, porque…': Valdir sat on the red chair by the bed, eyes glowing; Jefferson sits up, lowers the pillow from his face and looks at him."""
    L, j, v = bed_scene()
    camera((L["cx"] + 0.1, L["y0"] - 0.9, 2.05), (L["cx"] - 0.3, L["head_y"] - 0.45, 0.85), lens=24, dof=2.3, fstop=4)
    globals()["PUSH"] = 0.06
    render(OUT)
