# EP06 "telefone": copy of DgJ1VD-BxCM shot by shot. exec'd by shot.py after ep05.py.
T6 = ROOT + "/ep06_telefone/tex"


def red_phone(ch, side="Right"):
    bpy.ops.mesh.primitive_cube_add(size=1)
    p = bpy.context.object; p.name = "redphone"; p.scale = (0.065, 0.14, 0.014)
    bpy.ops.object.transform_apply(scale=True)
    p.data.materials.append(flat_mat("redphone", (0.85, 0.04, 0.04), 0.3, emit=(0.9, 0.05, 0.05), strength=0.6))
    ch.setdefault("phones", []).append(p)
    return p


_REACH = {}
def reach(c, side, target_local, key, pole=(0, -1, 0)):
    """Put the hand ON a point near the head (target_local = offset from the Head bone in the character frame).
    Brute-force the upper-arm direction (cached per character+pose) so hand tip lands on the target."""
    sx = -1 if side == "Right" else 1
    q = c["root"].matrix_world.to_quaternion()
    def tgt():
        bpy.context.view_layer.update()
        return bone_world(c, "mixamorig:Head") + q @ Vector(target_local)
    def place(d):
        aim_local(c, f"mixamorig:{side}Arm", d)
        bpy.context.view_layer.update()
        t = tgt()
        aim_bone(c, f"mixamorig:{side}ForeArm", t - bone_world(c, f"mixamorig:{side}ForeArm"))
        bpy.context.view_layer.update()
        aim_bone(c, f"mixamorig:{side}Hand", t - bone_world(c, f"mixamorig:{side}Hand"))
        bpy.context.view_layer.update()
        pb = c["arm"].pose.bones[f"mixamorig:{side}Hand"]
        tip = c["arm"].matrix_world @ pb.tail
        return (tip - t).length
    k = (c["arm"].name, key)
    if k not in _REACH:
        best = None
        for ox in (0.2, 0.45, 0.7, 0.95):
            for oy in (-1.0, -0.75, -0.5, -0.3):
                for oz in (-0.9, -0.6, -0.35, -0.1):
                    d = (sx * ox, oy, oz); e = place(d)
                    if best is None or e < best[0]: best = (e, d)
        _REACH[k] = best[1]
    place(_REACH[k])
    for pb in c["arm"].pose.bones:
        if f"{side}Hand" in pb.name and not pb.name.endswith("Hand"): pb.rotation_quaternion = (1, 0, 0, 0)


def receiver(ch, side="Right"):
    """Cream landline handset (ear + mouth cups) in the hand."""
    m = flat_mat("handset", (0.9, 0.85, 0.7), 0.4)
    bpy.ops.mesh.primitive_cube_add(size=1); h = bpy.context.object; h.scale = (0.05, 0.2, 0.04)
    bpy.ops.object.transform_apply(scale=True); h.data.materials.append(m)
    for y in (-0.09, 0.09):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.035, depth=0.04, location=(0, y, 0.03)); c = bpy.context.object; c.data.materials.append(m); c.parent = h
    ch.setdefault("phones", []).append(h)
    return h


def phone_ear(c):
    """Right hand holding the phone ON the right ear (reach solver)."""
    reach(c, "Right", (-0.095, -0.01, 0.11), "ear2")
    q = c["root"].matrix_world.to_quaternion()
    ear = bone_world(c, "mixamorig:Head") + q @ Vector((-0.115, -0.02, 0.1))
    for ph in c.get("phones", []):
        L = ph.dimensions.y
        d = q @ Vector((0, -0.45, -0.9)).normalized()
        ph.location = ear + d * (L * 0.5 - 0.03)
        ph.rotation_euler = (q @ Quaternion((1, 0, 0), math.radians(-116))).to_euler()


def cough(c):
    """Fist ON the mouth, little cough bob."""
    reach(c, "Right", (0.0, -0.13, 0.04), "mouth2")
    rot_bone(c, "mixamorig:Head", (1, 0, 0), 6 * math.sin(2 * math.pi * 3 * FRAME / 30))


def hey_hand(c):
    aim_local(c, "mixamorig:RightArm", (-0.7, -0.4, 0.15)); aim_local(c, "mixamorig:RightForeArm", (-0.1, -0.3, 1))
    aim_local(c, "mixamorig:RightHand", (-0.1, -0.35, 1))
    rot_bone(c, "mixamorig:RightForeArm", (0, 0, 1), 14 * math.sin(2 * math.pi * 2 * FRAME / 30))


def shop_street():
    day_street()
    for i in range(6):
        y = -2 + i * 4.2
        box(f"shop{i}", (0.4, 4.0, 3.2), (3.0, y, 1.6), flat_mat(f"shopw{i}", (0.85, 0.8, 0.72), 0.7))
        c = card(f"loja{i}", f"{T6}/loja{i}.png", 3.6, (2.78, y, 1.6), (0, 0, 0), emit=0.3); face_to(c, (0, y, 1.6))
    names = [("dona_cida", (0.85, 0.2, 0.25)), ("seu_jorge", (0.2, 0.35, 0.6)), ("bruna", (0.95, 0.8, 0.1))]
    for k, (x, y, r) in enumerate([(1.2, 7.5, 0), (-0.6, 10.0, math.pi), (0.8, 13.0, 0), (-1.0, 15.5, 0), (1.5, 18.0, math.pi)]):
        n, rgb = names[k % 3]
        walker(n, 5 + 9 * k, (x, y, 0), r, rgb=rgb)


def jeff_phone(loc, rot):
    j = walker("jefferson", 8, loc, rot, fc=DEADPAN)
    keep(j, phone_ear); red_phone(j)
    return j


# ---------------- STREET (0–15.5 s) ----------------
def shot_p01():
    """FRAME 0 HOOK: Valdir big and front-on, toothy grin, walking straight at the camera waving 'e aí, tudo bem?'."""
    shop_street()
    j = jeff_phone((0.55, 0.6, 0), math.pi)
    v = walker("valdir", 18, (-0.2, 3.0, 0), 0, fc=MEGA); keep(v, hey_hand)
    h = head(v)
    light("AREA", (-0.2, 1.4, 2.2), 160, (1, 0.93, 0.85), target=h, size=1.5)
    camera((-0.15, 2.15, 1.5), h + Vector((0.05, 0, -0.22)), lens=24, dof=0.88, fstop=3.2); cam_track((0, -0.9, 0))
    render(OUT)


def shot_p02():
    """'e você responde': Valdir closer, answering with his hand up; Jefferson's back on the right."""
    shop_street()
    j = jeff_phone((0.45, 0.4, 0), math.pi)
    v = walker("valdir", 4, (-0.4, 3.0, 0), 0, fc=GRIN); keep(v, hey_hand)
    camera((0.2, -1.0, 1.35), (-0.2, 3.0, 1.45), lens=26, dof=1.6, fstop=5.6); cam_track((0, 0.9, 0))
    render(OUT)


def shot_p03():
    """'mas a pessoa tava no telefone': close on Jefferson, red phone at his ear, Valdir behind."""
    shop_street()
    j = person("jefferson", "Idle", 30, (0.0, 1.0, 0), math.radians(-60), fc=DEADPAN); keep(j, phone_ear); red_phone(j)
    v = person("valdir", "Idle", 30, (-0.5, 2.0, 0), math.radians(20), fc=GRIN)
    h = head(j)
    camera(h + Vector((0.2, -0.85, -0.25)), h + Vector((0, 0, -0.15)), lens=26, dof=0.9, fstop=4)
    render(OUT)


def shot_p04():
    """'a maioria das pessoas': Valdir mid shot, hand still half up, starting to drop."""
    shop_street()
    v = person("valdir", "Idle", 30, (0.0, 1.5, 0), 0, fc={"mouthPressLeft": 0.2, "mouthPressRight": 0.2}); keep(v, hey_hand)
    h = head(v)
    camera(h + Vector((0.05, -1.2, -0.35)), h + Vector((0, 0, -0.3)), lens=26, dof=1.25, fstop=4)
    render(OUT)


def shot_p05():
    """'finge que tossiu': Valdir coughs into his fist."""
    shop_street()
    v = person("valdir", "Idle", 30, (0.0, 1.5, 0), 0, fc={"eyeSquintLeft": 0.4, "eyeSquintRight": 0.4}); keep(v, cough)
    h = head(v)
    camera(h + Vector((0.05, -1.0, -0.3)), h + Vector((0, 0, -0.25)), lens=26, dof=1.05, fstop=4)
    render(OUT)


def shot_p06():
    """'Isso é um erro': tight close-up, fist at mouth."""
    shop_street()
    v = person("valdir", "Idle", 30, (0.0, 1.5, 0), 0, fc={"eyeSquintLeft": 0.3, "eyeSquintRight": 0.3}); keep(v, cough)
    h = head(v)
    camera(h + Vector((0.05, -0.55, -0.08)), h + Vector((0, 0, -0.08)), lens=28, dof=0.56, fstop=2.8)
    render(OUT)


def shot_p07():
    """'Veja bem, você já disse': high wide from behind Valdir, the busy street ahead."""
    shop_street()
    v = person("valdir", "Idle", 30, (0.0, 1.0, 0), math.pi, fc=DEADPAN)
    camera((0.3, -1.6, 3.2), (0.0, 6.0, 0.5), lens=24, dof=3.5, fstop=8)
    render(OUT)


def shot_p08():
    """'tudo, e você?': Valdir waves, grinning, trees behind."""
    shop_street()
    v = person("valdir", "Idle", 30, (0.0, 1.5, 0), 0, fc=GRIN); keep(v, wave_local)
    h = head(v)
    camera(h + Vector((0.3, -1.15, -0.4)), h + Vector((-0.1, 0, -0.2)), lens=26, dof=1.2, fstop=4)
    render(OUT)


def shot_p09():
    """'São três passos': Valdir close-up, dead straight."""
    shop_street()
    v = person("valdir", "Idle", 30, (0.0, 1.5, 0), 0, fc=DEADPAN)
    h = head(v)
    camera(h + Vector((0.0, -0.8, -0.2)), h + Vector((0, 0, -0.2)), lens=26, dof=0.82, fstop=4)
    render(OUT)


def megaphone(c):
    """Both hands up holding a megaphone to the mouth, pointed at Jefferson."""
    aim_local(c, "mixamorig:RightArm", (-0.3, -0.8, -0.3)); aim_local(c, "mixamorig:RightForeArm", (0.3, -1, 0.35))
    aim_local(c, "mixamorig:LeftArm", (0.3, -0.8, -0.3)); aim_local(c, "mixamorig:LeftForeArm", (-0.3, -1, 0.2))


def shot_p10():
    """'Primeiro, termine a conversa': side view, Jefferson on the phone, Valdir right beside him talking."""
    shop_street()
    j = person("jefferson", "Idle", 30, (-0.35, 1.5, 0), math.radians(-90), fc=DEADPAN); keep(j, phone_ear); red_phone(j)
    v = person("valdir", "Idle", 30, (0.35, 1.5, 0), math.radians(90), fc={"jawOpen": 0.25})
    global UPDATE
    def upd(f, u): face(v, {"jawOpen": 0.1 + 0.2 * abs(math.sin(f * 0.7))})
    UPDATE = upd
    camera((0.1, -1.4, 1.3), (0, 1.5, 1.3), lens=26, dof=2.9, fstop=5.6)
    render(OUT)


def shot_p11():
    """'Mais alto': Valdir shouts into a megaphone at Jefferson's phone ear."""
    shop_street()
    j = person("jefferson", "Idle", 30, (-0.38, 1.5, 0), math.radians(-90), fc=DEADPAN); keep(j, phone_ear); red_phone(j)
    v = person("valdir", "Idle", 30, (0.4, 1.5, 0), math.radians(90), fc={"jawOpen": 0.4})
    keep(v, megaphone)
    bpy.context.view_layer.update()
    mp = head(v) + v["root"].matrix_world.to_quaternion() @ Vector((0, -0.3, -0.12))
    bpy.ops.mesh.primitive_cone_add(radius1=0.16, radius2=0.04, depth=0.42, location=mp, rotation=(0, math.radians(90), 0))
    bpy.context.object.data.materials.append(flat_mat("mega", (0.95, 0.95, 0.95), 0.3))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.155, minor_radius=0.02, location=mp + Vector((-0.21, 0, 0)), rotation=(0, math.radians(90), 0))
    bpy.context.object.data.materials.append(flat_mat("megared", (0.8, 0.05, 0.05), 0.3))
    camera((0.05, -1.25, 1.45), (0, 1.5, 1.45), lens=26, dof=2.75, fstop=5.6)
    render(OUT)


# ---------------- FOLLOW / SOFA (15.5–19.1 s) ----------------
def shot_p12():
    """'Segundo, siga ele': golden-hour street, Jefferson on the phone walking at camera, Valdir behind waving."""
    shop_street()
    light("SUN", (-5, 6, 2), 3.0, (1.0, 0.6, 0.3), target=(0, 0, 0))
    j = jeff_phone((0.35, 1.2, 0), 0)
    v = walker("valdir", 20, (-0.35, 2.2, 0), 0, fc=GRIN); keep(v, hey_hand)
    camera((0.05, -1.3, 1.2), (0, 1.6, 1.45), lens=24, dof=2.6, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def shot_p13():
    """'Responda tudo que ele fala': on a sofa, Valdir and Jefferson side by side, Jefferson on the phone."""
    night(0.1, None)
    wallm = tex_mat("lwall", "painted_plaster_wall", 0.6, tint=(0.75, 0.7, 0.62))
    plane("floor", (8, 8), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.6, 0.5, 0.4)))
    plane("wall", (8, 3), (0, 0.8, 1.5), rot=(math.pi / 2, 0, math.pi), mat=wallm)
    sofa = flat_mat("sofa", (0.25, 0.28, 0.4), 0.8)
    soft_box("sofa_seat", (2.0, 0.8, 0.42), (0, 0.15, 0.21), sofa, 0.05, 2)
    soft_box("sofa_back", (2.0, 0.25, 0.5), (0, 0.55, 0.65), sofa, 0.05, 2)
    for x in (-0.55, 0.55):
        box("frame", (0.5, 0.03, 0.4), (x, 0.78, 1.65), flat_mat("pframe", (0.8, 0.75, 0.6), 0.5))
    light("POINT", (0, -1.0, 2.2), 150, (1.0, 0.85, 0.65))
    j = person("jefferson", "SittingChair", 30, (0.33, 0.1, 0), 0, down=False, fc=DEADPAN); sit_at(j, (0.33, 0.1, 0.42))
    lap_arms(j); keep(j, phone_ear); red_phone(j)
    v = person("valdir", "SittingChair", 30, (-0.33, 0.1, 0), 0, down=False, fc={"jawOpen": 0.2}); sit_at(v, (-0.33, 0.1, 0.42)); lap_arms(v)
    rot_bone(v, "mixamorig:Head", (0, 0, 1), -25)
    global UPDATE
    def upd(f, u): face(v, {"jawOpen": 0.08 + 0.18 * abs(math.sin(f * 0.6))})
    UPDATE = upd
    camera((0.0, -1.5, 1.0), (0, 0.2, 0.95), lens=26, dof=1.55, fstop=4)
    render(OUT)


# ---------------- NIGHT: who was he calling (19.1–27.3 s) ----------------
def shot_p14():
    """'Terceiro, descubra pra quem ele tava ligando': night street, Jefferson looks at the phone, Valdir over his shoulder."""
    night_street(); lamppost(-1.0, 2.5, 4.5)
    j = person("jefferson", "Idle", 30, (0.0, 1.0, 0), 0, fc=DEADPAN)
    def look(c):
        aim_local(c, "mixamorig:RightArm", (-0.1, -0.5, -0.8)); aim_local(c, "mixamorig:RightForeArm", (0.4, -1, 0.5))
        rot_bone(c, "mixamorig:Head", (1, 0, 0), 25)
    keep(j, look); red_phone(j)
    v = person("valdir", "Idle", 30, (0.45, 1.35, 0), math.radians(-20), fc=DEADPAN)
    rot_bone(v, "mixamorig:Head", (1, 0, 0), 20)
    light("POINT", head(j) + Vector((0, -0.35, -0.25)), 3, (1, 0.4, 0.4))
    camera((0.1, -0.15, 1.45), (0.1, 1.2, 1.4), lens=26, dof=1.3, fstop=4)
    render(OUT)


def shot_p15():
    """'pra quem': the phone screen, MÃE calling."""
    night(0.2, None)
    c = card("tela", f"{T6}/tela_mae.png", 0.12, (0, 0, 1.0), (0, 0, 0), emit=2.0); face_to(c, (0, -1, 1.0))
    box("hand", (0.14, 0.05, 0.22), (0.01, 0.03, 0.93), flat_mat("handskin", (0.2, 0.12, 0.08), 0.6))
    box("shirt", (1.0, 0.1, 0.6), (0, 0.4, 0.7), flat_mat("ybg", (0.95, 0.7, 0.15), 0.8))
    global PUSH; PUSH = 0.25
    camera((0.04, -0.35, 1.05), (0, 0, 1.0), lens=30, dof=0.35, fstop=2.8)
    render(OUT)


def garden_night():
    night(-0.1, (2.0, 7, 0.5))
    plane("grass", (30, 30), (0, 5, 0), mat=tex_mat("grass", "sparse_grass", 0.5, tint=(0.3, 0.5, 0.35)))
    box("hedgeback", (8, 0.6, 1.4), (0, 4.5, 0.7), flat_mat("hedgeb", (0.05, 0.25, 0.08), 0.9))
    for x in (-1.6, 1.5):
        bpy.ops.mesh.primitive_ico_sphere_add(radius=0.4, location=(x, 2.6, 0.4))
        bpy.context.object.data.materials.append(flat_mat("bush", (0.15, 0.55, 0.15), 0.8))
    light("AREA", (0, -2, 3), 120, (0.45, 0.5, 1.0), target=(0, 1.5, 1.0), size=4)


def shot_p16():
    """'Vá até lá': night garden, Valdir walks at camera with glowing eyes, hand up."""
    garden_night()
    v = walker("valdir", 12, (0.0, 2.2, 0), 0, fc=DEADPAN); glow_eyes(v, 60); keep(v, hey_hand)
    v["root"].location.y = 1.2
    light("AREA", (0.3, -1.0, 2.0), 60, (0.6, 0.7, 1.0), target=(0, 1.2, 1.3), size=2)
    camera((0.05, -0.9, 1.05), (0, 1.2, 1.4), lens=24, dof=2.1, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def mum_room():
    night(0.15, (2.0, 7, 0.4))
    wallm = tex_mat("mwall", "painted_plaster_wall", 0.6, tint=(0.75, 0.6, 0.45))
    plane("floor", (8, 8), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.55, 0.4, 0.3)))
    plane("wall", (8, 3), (0, 0.9, 1.5), rot=(math.pi / 2, 0, math.pi), mat=wallm)
    box("frame", (0.6, 0.03, 0.45), (0.6, 0.88, 1.7), flat_mat("pframe2", (0.6, 0.5, 0.35), 0.5))
    chairm = flat_mat("armchair", (0.35, 0.22, 0.15), 0.8)
    soft_box("arm_seat", (1.5, 0.8, 0.45), (0, 0.15, 0.22), chairm, 0.06, 2)
    soft_box("arm_back", (1.5, 0.25, 0.6), (0, 0.55, 0.7), chairm, 0.06, 2)
    light("POINT", (-0.8, -0.8, 2.0), 140, (1.0, 0.8, 0.55))
    m = person("dona_cida", "SittingChair", 30, (-0.25, 0.1, 0), 0, down=False, shirt_rgb=(0.9, 0.35, 0.65), fc=DEADPAN)
    sit_at(m, (-0.25, 0.1, 0.45)); lap_arms(m)
    keep(m, phone_ear); receiver(m)
    keep(m, lambda c: (aim_local(c, "mixamorig:Neck", (0, 0.2, 1)), aim_local(c, "mixamorig:Head", (0.05, 0.55, 1))))
    bpy.context.view_layer.update()
    hr = bone_world(m, "mixamorig:Head"); q = m["root"].matrix_world.to_quaternion() @ m["arm"].pose.bones["mixamorig:Head"].matrix.to_quaternion()
    for k in range(5):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.03, minor_radius=0.014, location=hr + q @ Vector((-0.08 + k * 0.04, 0.17, 0.02)))
        o = bpy.context.object; o.data.materials.append(flat_mat("roller", (0.95, 0.45, 0.7), 0.4))
        mw = o.matrix_world.copy(); o.parent = m["arm"]; o.parent_type = "BONE"; o.parent_bone = "mixamorig:Head"; o.matrix_world = mw
    box("landline", (0.22, 0.16, 0.08), (-0.25, -0.15, 0.55), flat_mat("landline", (0.9, 0.85, 0.7), 0.4))
    return m


def shot_p17():
    """'Pegue o telefone': the mum in pink with hair rollers on her armchair, on the landline."""
    m = mum_room()
    h = head(m)
    camera(h + Vector((0.2, -1.3, -0.1)), h + Vector((0, 0, -0.3)), lens=26, dof=1.3, fstop=4)
    render(OUT)


def shot_p18():
    """'Agora ele tá falando com você de verdade': Jefferson close-up at night, phone at his ear."""
    night_street(); lamppost(-1.0, 2.5, 4.5)
    j = person("jefferson", "Idle", 30, (0.0, 1.0, 0), 0, fc=DEADPAN); keep(j, phone_ear); red_phone(j)
    h = head(j)
    light("AREA", h + Vector((0.35, -0.8, 0.25)), 50, (1, 0.9, 0.75), target=h, size=0.8)
    light("AREA", h + Vector((-0.5, -0.4, 0.0)), 25, (0.6, 0.7, 1.0), target=h, size=0.6)
    camera(h + Vector((0.05, -0.55, -0.12)), h + Vector((0, 0, -0.1)), lens=28, dof=0.57, fstop=2.8)
    render(OUT)


def shot_p19():
    """'porque…': Valdir has the landline at his ear beside the mum on the armchair, glowing eyes, waving. Hard cut."""
    m = mum_room()
    v = person("valdir", "SittingChair", 30, (0.38, 0.1, 0), 0, down=False, fc=GRIN); sit_at(v, (0.38, 0.1, 0.45))
    glow_eyes(v, 60); keep(v, phone_ear); receiver(v); keep(v, lambda c: (aim_local(c, "mixamorig:LeftArm", (0.7, -0.3, 0.3)), aim_local(c, "mixamorig:LeftForeArm", (0.1, -0.3, 1))))
    camera((0.05, -1.6, 1.15), (0.05, 0.2, 1.0), lens=26, dof=1.7, fstop=4)
    render(OUT)
