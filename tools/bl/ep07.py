# EP07 "curtida": copy of Df_u3AdhAri shot by shot. exec'd by shot.py after ep06.py.
T7 = ROOT + "/ep07_curtida/tex"


def phone_shot(img, finger=True, warm=False):
    """A phone filling the frame: screen card + black body + optional finger tapping."""
    night(0.3, None)
    if warm:
        light("POINT", (-0.4, 0.3, 1.3), 10, (1.0, 0.6, 0.3)); light("POINT", (0.4, 0.3, 0.8), 10, (1.0, 0.6, 0.3))
        plane("bgw", (3, 3), (0, 0.9, 1.0), rot=(math.pi / 2, 0, 0), mat=flat_mat("bgwarm", (0.25, 0.06, 0.04), 0.8))
        fl = flat_mat("bokeh", (1, 0.75, 0.4), 0.2, emit=(1, 0.65, 0.3), strength=25)
        for bx, bz in ((-0.17, 1.12), (0.16, 1.07), (-0.12, 0.86), (0.18, 0.9), (0.0, 1.2), (-0.2, 0.98), (0.11, 0.8)):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.025, location=(bx, 0.55, bz)); bpy.context.object.data.materials.append(fl)
    box("phonebody", (0.085, 0.006, 0.172), (0, 0.004, 1.0), flat_mat("pbody", (0.03, 0.03, 0.035), 0.2))
    c = card("screen", img, 0.078, (0, -0.0005, 1.0), (0, 0, 0), emit=0.9 if warm else 1.6); face_to(c, (0, -1, 1.0))
    F = None
    if finger:
        skin = flat_mat("finger", (0.82, 0.58, 0.44), 0.45)
        nail = flat_mat("nail", (0.93, 0.78, 0.72), 0.15)
        tip = Vector((0.022, -0.016, 0.955)); d = Vector((0.45, -0.32, -0.83)).normalized()
        F = bpy.data.objects.new("fingerrig", None); bpy.context.collection.objects.link(F); F.location = tip
        parts = []
        bpy.ops.mesh.primitive_cylinder_add(radius=0.0085, depth=0.16, vertices=32, location=tip + d * 0.08)
        o = bpy.context.object; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y"); parts.append(o)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.0085, location=tip); parts.append(bpy.context.object)
        for o in parts:
            o.data.materials.append(skin); bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.006, location=tip + d * 0.008 + Vector((0, -0.006, 0)))
        n = bpy.context.object; n.scale = (1, 0.35, 1.3); n.rotation_mode = "QUATERNION"; n.rotation_quaternion = d.to_track_quat("Z", "Y")
        n.data.materials.append(nail); parts.append(n)
        for o in parts:
            mw = o.matrix_world.copy(); o.parent = F; o.matrix_world = mw
        light("AREA", tip + Vector((0.16, -0.1, -0.06)), 0.5, (1, 0.9, 0.8), target=tip + d * 0.04, size=0.12)
    global UPDATE
    if F:
        z0 = F.location.y
        def upd(f, u): F.location.y = z0 - 0.01 * abs(math.sin(2 * math.pi * 1.5 * f / 30))
        UPDATE = upd
    camera((0, -0.2, 1.0), (0, 0, 1.0), lens=35, dof=0.2, fstop=4.0)
    render(OUT)


def face_phone_light(ch, warm=False):
    h = head(ch)
    light("AREA", h + Vector((0, -0.3, -0.3)), 6, (0.75, 0.8, 1.0) if not warm else (1, 0.8, 0.6), target=h, size=0.2)


def shot_l01():
    """Frame 0: the 2014 graduation post, the big heart pops as the thumb taps."""
    phone_shot(f"{T7}/post2014_heart.png")


def bed_valdir_phone(fc):
    night(-0.1, None)
    plane("bedtop", (3, 3), (0, 0.5, 0.0), mat=flat_mat("bedsheet", (0.35, 0.38, 0.55), 0.9))
    v = load_char("valdir")
    place(v, (0, -0.2, 0.15), rot=(-math.pi / 2, 0, 0)); shirt(v, WHITE); face(v, fc)
    light("AREA", (0, -0.6, 1.6), 25, (0.7, 0.75, 1.0), target=(0, -0.6, 0), size=1)
    return v


def face_close(fc, cam_d=0.36, look=(0, 0, 0)):
    """Upright extreme close-up, cool phone glow from below, purple-grey dark behind (ref shots 2-6)."""
    global EXPO, VT; EXPO = -0.1; VT = "AgX"
    world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.02)
    plane("pbg", (4, 4), (0, 1.2, 1.5), rot=(math.pi / 2, 0, math.pi), mat=flat_mat("pbg", (0.45, 0.4, 0.55), 0.9))
    v = person("valdir", "Idle", 30, (0, 0, 0), 0, fc=fc)
    h = head(v)
    light("AREA", h + Vector((0, -0.3, -0.28)), 14, (0.75, 0.8, 1.0), target=h, size=0.25)   # the phone
    light("AREA", h + Vector((0.2, 0.6, 0.6)), 30, (0.7, 0.6, 0.9), target=h, size=1)       # purple rim
    camera(h + Vector((0, -cam_d, -0.02)), h + Vector(look), lens=32, dof=cam_d - 0.08, fstop=4)
    return v


WIDE = {"eyeWideLeft": 1, "eyeWideRight": 1, "browInnerUp": 0.6, "browOuterUpLeft": 0.5, "browOuterUpRight": 0.5, "jawOpen": 0.05}


def shot_l02():
    """'curte uma foto de alguém de 2014': extreme close-up of Valdir's face lit by the phone, eyes huge."""
    face_close(WIDE); render(OUT)


def shot_l03():
    """'a maioria das pessoas descurte': the lock screen notification."""
    phone_shot(f"{T7}/bloqueio.png", finger=False)


def shot_l04():
    """'Isso é um erro': Valdir's face, eyes sliding down, deadpan."""
    face_close({"eyeLookDownLeft": 0.5, "eyeLookDownRight": 0.5, "eyeWideLeft": 0.4, "eyeWideRight": 0.4,
                "mouthPressLeft": 0.3, "mouthPressRight": 0.3}, cam_d=0.42); render(OUT)


def shot_l05():
    """'a pessoa já recebeu a notificação': Jefferson asleep, his phone lights up on the nightstand."""
    L, j = jbed()
    ph = card("nphone", f"{T7}/bloqueio.png", 0.07, (L["cx"] - 0.95, 1.2, 0.62), (0, 0, 0.4), emit=2.0)
    light("POINT", (L["cx"] - 0.95, 1.2, 0.7), 1.5, (0.8, 0.85, 1.0))
    camera((L["cx"] - 1.25, L["head_y"] - 0.9, 1.0), (L["cx"] - 0.4, L["head_y"], 0.55), lens=26, dof=1.1, fstop=2.8)
    render(OUT)


def shot_l06():
    """the notification, closer."""
    phone_shot(f"{T7}/bloqueio.png", finger=False)


def shot_l07():
    """'São três passos': front medium, Valdir in the dark holding the glowing phone at his chest."""
    v = face_close({"mouthPressLeft": 0.3, "mouthPressRight": 0.3}, cam_d=0.95, look=(0, 0, -0.3))
    def hold(c):
        aim_local(c, "mixamorig:RightArm", (-0.15, -0.3, -1)); aim_local(c, "mixamorig:RightForeArm", (0.35, -1, 0.35))
        aim_local(c, "mixamorig:RightHand", (0.3, -0.6, 0.8))
    keep(v, hold); phone_in(v, "Right")
    render(OUT)


def altar():
    """Valdir's shrine: dark red room, the 2014 poster, candles everywhere, a little wooden altar."""
    global EXPO, VT, GLOW; EXPO = 0.2; VT = "AgX"; GLOW = (1.5, 7, 0.5)
    world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.01)
    plane("afloor", (6, 6), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.4, 0.25, 0.2)))
    plane("awall", (6, 3), (0, 1.2, 1.5), rot=(math.pi / 2, 0, math.pi), mat=flat_mat("redwall", (0.3, 0.05, 0.04), 0.8))
    card("poster", f"{T7}/poster2014.png", 0.8, (0, 1.17, 1.85), (math.pi / 2, 0, 0), emit=0.6)
    for i, x in enumerate((-1.1, -0.75, 0.75, 1.1)):
        card(f"pic{i}", f"{T7}/post2014.png", 0.3, (x, 1.17, 1.6 + 0.2 * (i % 2)), (math.pi / 2, 0, 0), emit=0.4)
    box("altar", (0.8, 0.45, 0.9), (0, 0.55, 0.45), flat_mat("altarwood", (0.4, 0.22, 0.1), 0.6))
    flame = flat_mat("aflame", (1, 0.8, 0.4), 0.2, emit=(1, 0.7, 0.3), strength=60)
    wax = flat_mat("wax", (0.95, 0.9, 0.8), 0.5)
    for x, y, h in ((-0.3, 0.45, 0.25), (0.3, 0.45, 0.25), (-0.55, 0.2, 0.4), (0.55, 0.2, 0.4), (-0.15, 0.6, 0.15), (0.15, 0.6, 0.15),
                    (-0.9, 0.3, 0.3), (0.9, 0.3, 0.3)):
        z0 = 0.9 if abs(x) < 0.4 else 0.0
        bpy.ops.mesh.primitive_cylinder_add(radius=0.025, depth=h, location=(x, y, z0 + h / 2)); bpy.context.object.data.materials.append(wax)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.02, location=(x, y, z0 + h + 0.02)); bpy.context.object.data.materials.append(flame)
        light("POINT", (x, y - 0.05, z0 + h + 0.05), 6, (1.0, 0.65, 0.3))
    v = person("valdir", "Idle", 30, (0, 0.95, 0), 0, fc={"mouthPressLeft": 0.3, "mouthPressRight": 0.3})
    recolour(v, (0.55, 0.05, 0.05), whole=True)
    return v


def shot_l08():
    """'Primeiro, curta todas as fotos': Valdir in a red robe behind the candle altar, arms up, poster behind."""
    v = altar(); keep(v, lambda c: both_up(c, 0.35))
    camera((0, -1.15, 1.75), (0, 0.9, 1.4), lens=26, dof=2.1, fstop=4)
    render(OUT)


def shot_l09():
    """'Todas': the phone, Jefferson's post."""
    phone_shot(f"{T7}/post2014.png", warm=True)


def shot_l10():
    """'Faça parecer um ritual': closer, one hand raised, the other pointing down at the phone on the altar."""
    v = altar()
    def ritual(c):
        aim_local(c, "mixamorig:LeftArm", (0.6, -0.1, 0.8)); aim_local(c, "mixamorig:LeftForeArm", (0.1, -0.1, 1))
        aim_local(c, "mixamorig:RightArm", (-0.2, -0.6, -0.6)); aim_local(c, "mixamorig:RightForeArm", (0.0, -0.9, -0.5))
    keep(v, ritual)
    h = head(v)
    camera(h + Vector((0, -1.0, -0.3)), h + Vector((0, 0, -0.3)), lens=26, dof=1.05, fstop=2.8)
    render(OUT)


def shot_l11(): phone_shot(f"{T7}/mae.png", warm=True)
def shot_l12(): phone_shot(f"{T7}/cachorro.png", warm=True)
def shot_l13(): phone_shot(f"{T7}/dentista.png", warm=True)


def shot_l14():
    """'Terceiro, vá na casa dele de noite': night, Valdir walks at camera, glowing eyes, arm locked across his chest, houses behind."""
    night_street()
    house(4, 8, rot=-math.pi / 2, siding=tex_mat("nh", "weathered_plank_siding", 0.5, tint=(0.5, 0.55, 0.9)))
    lamppost(-1.0, 3.0, 4.5)
    v = walker("valdir", 10, (0.0, 1.8, 0), 0, fc=DEADPAN); glow_eyes(v, 60); keep(v, strut_lock)
    camera((0.05, 0.35, 1.0), (0, 1.8, 1.5), lens=22, dof=1.5, fstop=4); cam_track((0, -0.9, 0))
    render(OUT)


def tap(c):
    """Right index finger reaches down to Jefferson's forehead, two taps."""
    aim_local(c, "mixamorig:RightArm", (-0.2, -0.8, -0.6)); aim_local(c, "mixamorig:RightForeArm", (0.0, -0.6, -1))
    k = abs(math.sin(2 * math.pi * 2 * FRAME / 30))
    rot_bone(c, "mixamorig:RightForeArm", (1, 0, 0), -8 * k)


def shot_l15():
    """'Fique em pé do lado da cama e dê dois toques na testa dele': Valdir looms over the sleeping Jefferson, glowing eyes."""
    L, j = jbed(); v = bed_valdir(L, glow=True)
    keep(v, lambda c: (lean_in(c, 30), tap(c)))
    eye_lights(v, (L["cx"], L["head_y"], 0.7))
    camera((L["cx"] - 0.2, L["head_y"] + 0.3, 0.75), head(v), lens=24, dof=1.0, fstop=2.8)
    render(OUT)


def shot_l16():
    """'Dois': close on Jefferson's sleeping face, the finger on his forehead."""
    L, j = jbed(); v = bed_valdir(L, glow=True)
    keep(v, lambda c: (lean_in(c, 30), tap(c)))
    jh = head(j)
    camera(jh + Vector((0.0, -0.45, 0.35)), jh, lens=30, dof=0.57, fstop=2.8)
    render(OUT)


def shot_l17():
    """'Depois vá embora, porque…': Valdir standing in the dark doorway, glowing eyes. Hard cut."""
    L, j = jbed()
    door = flat_mat("doorframe", (0.85, 0.85, 0.9), 0.5)
    box("dl", (0.08, 0.1, 2.1), (-0.5, -1.85, 1.05), door); box("dr", (0.08, 0.1, 2.1), (0.5, -1.85, 1.05), door)
    box("dt", (1.08, 0.1, 0.08), (0, -1.85, 2.1), door)
    v = person("valdir", "Idle", 30, (0, -1.75, 0), 0, fc=DEADPAN); glow_eyes(v, 70); keep(v, strut_lock)
    camera((0.1, 0.9, 1.3), (0, -1.75, 1.2), lens=26, dof=2.65, fstop=4)
    render(OUT)


# ---- the 'photos' inside the mom / dog / dentist posts (rendered, then pasted into the post PNGs) ----
def shot_lmae():
    plain_room((1.0, 0.85, 0.65))
    c = person("dona_cida", "Idle", 30, (0, 0.6, 0), 0, fc=GRIN, shirt_rgb=(0.8, 0.2, 0.22))
    def cake(ch):
        for side, sx in (("Left", 1), ("Right", -1)):
            aim_local(ch, f"mixamorig:{side}Arm", (sx * 0.2, -0.35, -1)); aim_local(ch, f"mixamorig:{side}ForeArm", (sx * -0.35, -1, 0.15))
    keep(c, cake)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.13, depth=0.08, location=(0, 0.25, 1.08)); bpy.context.object.data.materials.append(flat_mat("fuba", (0.9, 0.7, 0.3), 0.6))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.16, depth=0.01, location=(0, 0.25, 1.035)); bpy.context.object.data.materials.append(flat_mat("plt", (0.95, 0.95, 0.95), 0.3))
    h = head(c); camera((0, -0.8, 1.35), h + Vector((0, 0, -0.25)), lens=35, dof=1.3, fstop=4); render(OUT)


def shot_lcao():
    day(); plane("g", (20, 20), (0, 0, 0), mat=tex_mat("grass", "sparse_grass", 0.5, tint=(0.75, 0.95, 0.6)))
    fur = flat_mat("fur", (0.75, 0.45, 0.18), 0.8); dark = flat_mat("nose", (0.05, 0.04, 0.04), 0.3); wht = flat_mat("muzzle", (0.95, 0.9, 0.8), 0.8)
    def blob(r, loc, sc=(1, 1, 1), m=fur):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc); o = bpy.context.object; o.scale = sc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
    blob(0.22, (0, 0.15, 0.4), (0.9, 1.5, 0.85))
    for x in (-0.12, 0.12):
        for y in (-0.12, 0.45): blob(0.06, (x, y, 0.17), (1, 1, 2.6))
    blob(0.15, (0, -0.25, 0.68)); blob(0.08, (0, -0.38, 0.63), (1, 1.2, 0.8), wht); blob(0.03, (0, -0.47, 0.66), m=dark)
    for x in (-0.05, 0.05): blob(0.022, (x, -0.37, 0.74), m=dark)
    for x in (-0.12, 0.12): blob(0.07, (x, -0.2, 0.8), (0.5, 0.8, 1.5))
    t = blob(0.04, (0, 0.5, 0.55), (1, 1, 3)); t.rotation_euler.x = -0.8
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.04, location=(0, -0.4, 0.55)); o = bpy.context.object; o.scale = (1, 1.4, 0.4); o.data.materials.append(flat_mat("tongue", (0.9, 0.35, 0.4), 0.4))
    camera((0.35, -1.3, 0.65), (0, -0.1, 0.5), lens=35, dof=1.3, fstop=4); render(OUT)


def shot_ldent():
    plain_room((0.75, 0.88, 0.95))
    d = person("seu_jorge", "Idle", 30, (0, 0.6, 0), 0, fc=GRIN, shirt_rgb=(0.97, 0.97, 0.97))
    keep(d, lambda ch: (aim_local(ch, "mixamorig:RightArm", (-0.3, -0.3, -1)), aim_local(ch, "mixamorig:RightForeArm", (0.2, -0.6, 1)),
                         aim_local(ch, "mixamorig:RightHand", (0, -0.3, 1)), curl(ch, "Right", ("Index", "Middle", "Ring", "Pinky"), 80, ("Thumb",))))
    h = head(d); camera((0, -0.75, 1.5), h + Vector((0, 0, -0.15)), lens=35, dof=1.1, fstop=4); render(OUT)
