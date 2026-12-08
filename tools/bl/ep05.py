# EP05 "contramão": copy of DgBpCynB1Z3 shot by shot. exec'd by shot.py after ep04.py.
T5 = ROOT + "/ep05_contramao/tex"


def phone_in(ch, side="Left"):
    """Small black phone parented to the hand bone."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    p = bpy.context.object; p.name = "phone"; p.scale = (0.05, 0.1, 0.008)
    bpy.ops.object.transform_apply(scale=True)
    p.data.materials.append(flat_mat("phone", (0.02, 0.02, 0.025), 0.2, emit=(0.5, 0.7, 1.0), strength=2.5))
    p.parent = ch["arm"]; p.parent_type = "BONE"; p.parent_bone = f"mixamorig:{side}Hand"
    p.location = (0.0, 0.09, 0.04)
    return p


def strut_lock(c):
    """Eugene's signature (ref 5 fps): RIGHT elbow out at shoulder height, forearm flat across the top of the chest, limp wrist dangling; LEFT arm hangs by the hip with the phone."""
    aim_local(c, "mixamorig:RightArm", (-1, -0.45, -0.05))
    aim_local(c, "mixamorig:RightForeArm", (1, -0.55, 0.08))
    aim_local(c, "mixamorig:RightHand", (0.35, -0.25, -1))
    aim_local(c, "mixamorig:LeftArm", (0.28, 0.02, -1)); aim_local(c, "mixamorig:LeftForeArm", (0.12, -0.35, -1))
    aim_local(c, "mixamorig:LeftHand", (0.05, -0.4, -1))


def look_phone(c):
    """'olha o celular': right arm keeps the signature pose, LEFT hand brings the phone up in front of the chest, head tips down to it."""
    strut_lock(c)
    aim_local(c, "mixamorig:LeftArm", (0.3, -0.25, -1)); aim_local(c, "mixamorig:LeftForeArm", (-0.45, -1, 0.35))
    aim_local(c, "mixamorig:LeftHand", (-0.3, -1, 0.5))
    rot_bone(c, "mixamorig:Head", (1, 0, 0), 28)


def wet(ch):
    recolour(ch, (0.5, 0.55, 0.65), whole=False)
    for o in ch["meshes"]:
        for m in o.data.materials:
            if m and m.use_nodes and "Principled BSDF" in m.node_tree.nodes:
                m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.15


def valdir_walk(loc, rot=0.0, lock=strut_lock, fr=8, sp=0.9, anim="Walking"):
    v = walker("valdir", fr, loc, rot, fc={"mouthPressLeft": 0.25, "mouthPressRight": 0.25}, anim=anim)
    WALKERS[-1] = (v, anim, fr, sp)
    keep(v, lock); phone_in(v)
    return v


# ---------------- DAY: the wrong way (0–10.3 s) ----------------
def shot_w01():
    """Frame 0: Valdir strides at camera, arm locked across his chest, phone in hand; Jefferson behind, left."""
    day_street()
    v = valdir_walk((0.35, 1.6, 0))
    j = walker("jefferson", 20, (-0.55, 4.5, 0), 0, fc=DEADPAN)
    camera((0.2, -0.7, 0.95), (0.3, 2.5, 1.55), lens=26, dof=2.3, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def shot_w02():
    """'pro lado errado': same, Jefferson closer behind."""
    day_street()
    v = valdir_walk((0.4, 1.4, 0), fr=20, lock=look_phone)
    j = walker("jefferson", 4, (-0.45, 3.3, 0), 0, fc=DEADPAN)
    camera((0.2, -0.7, 0.95), (0.3, 2.3, 1.55), lens=26, dof=2.1, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def shot_w03():
    """'olha o celular e dá meia-volta': Valdir stops, looks down at the phone, turns."""
    day_street()
    v = person("valdir", "Idle", 30, (0.35, 1.4, 0), 0, fc={"mouthPressLeft": 0.25, "mouthPressRight": 0.25})
    keep(v, look_phone); phone_in(v)
    j = walker("jefferson", 12, (-0.5, 3.0, 0), 0, fc=DEADPAN)
    global UPDATE
    def upd(f, u):
        v["root"].rotation_euler.z = math.radians(-120) * max(0.0, (u - 0.45) / 0.55)
    UPDATE = upd
    camera((0.1, -0.7, 0.95), (0.2, 2.0, 1.4), lens=24, dof=2.2, fstop=5.6)
    render(OUT)


def shot_w04():
    """'Isso é um erro' (ref): over Jefferson's yellow shoulder (soft, foreground), Valdir mid-shot facing us, arm locked, white house behind."""
    day_street()
    house(-6.5, 9.0, w=5, rot=math.pi / 2, siding=tex_mat("white", "weathered_plank_siding", 0.5, tint=(0.95, 0.95, 1.0)))
    v = person("valdir", "Idle", 30, (0.0, 1.6, 0), math.radians(-15), fc={"mouthPressLeft": 0.25, "mouthPressRight": 0.25}, down=False)
    keep(v, strut_lock); phone_in(v)
    j = person("jefferson", "Idle", 30, (0.62, 0.15, 0), math.radians(170), fc=DEADPAN)
    camera((0.22, -0.75, 1.5), (-0.05, 1.6, 1.4), lens=28, dof=2.35, fstop=2.8)
    render(OUT)


def shot_w05():
    """'o cara atrás de você viu': Jefferson close-up walking at camera, staring."""
    day_street()
    j = walker("jefferson", 8, (0.0, 1.0, 0), 0, fc=DEADPAN)
    h = head(j)
    camera(h + Vector((0.05, -1.05, -0.35)), h + Vector((0, 0, -0.3)), lens=26, dof=1.05, fstop=4); cam_track((0, -0.9, 0))
    render(OUT)


def shot_w06():
    """'São três passos': back to the opening framing, both walking."""
    day_street()
    v = valdir_walk((0.4, 1.3, 0), fr=14)
    j = walker("jefferson", 2, (-0.5, 3.6, 0), 0, fc=DEADPAN)
    camera((0.2, -0.7, 0.95), (0.3, 2.4, 1.55), lens=26, dof=2.0, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


# ---------------- NIGHT: hedge + family dinner (10.3–16 s) ----------------
def night_hedge():
    night_street()
    soft_box("bighedge", (6, 0.9, 2.6), (0, 2.2, 1.3), flat_mat("bighedge", (0.1, 0.35, 0.08), 0.9), 0.15, 2)
    lamppost(-1.4, 1.2, 4.5)
    light("AREA", (0.5, -1.5, 2.5), 60, (1.0, 0.85, 0.6), target=(0, 1.8, 1.3), size=2)


def shot_w07():
    """'Primeiro, continue andando': night, Valdir walks into the big hedge, lamp above."""
    night_hedge()
    v = valdir_walk((0.0, 1.0, 0), rot=math.pi, fr=6)
    camera((0.3, -0.9, 1.25), (0, 2.0, 1.5), lens=24, dof=2.2, fstop=4); cam_track((0, 0.6, 0))
    render(OUT)


def shot_w08():
    """'Através da cerca viva': low angle, Valdir pushing through the leaves, Jefferson at the right edge."""
    night_hedge()
    v = valdir_walk((0.0, 1.75, 0), rot=0, fr=18)
    j = person("jefferson", "Idle", 30, (0.75, 0.6, 0), math.radians(200), fc=DEADPAN)
    camera((0.15, -0.35, 0.75), (0.0, 1.9, 1.5), lens=22, dof=2.1, fstop=4); cam_track((0, -0.9, 0))
    render(OUT)


def shot_w09():
    """'Através do jantar de uma família': top-down, family round the checked table look up; Valdir walks across the table."""
    night(-0.2, None)
    plane("floor", (10, 10), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.4, 0.3, 0.25)))
    tt = 0.76
    box("dtable", (1.0, 2.4, 0.05), (0, 0, tt - 0.025), flat_mat("dtw", (0.3, 0.2, 0.12), 0.6))
    card("toalha", f"{T3}/toalha.png", 1.1, (0, 0, tt + 0.003), (0, 0, math.pi / 2))
    for y in (-0.8, -0.25, 0.3, 0.85):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=0.04, location=(0.25, y, tt + 0.02))
        bpy.context.object.data.materials.append(flat_mat("bowl", (0.2, 0.3, 0.6), 0.3))
    fam = [("dona_cida", (0.75, 0.2, 0.2), -0.85, 0.75), ("seu_jorge", (0.2, 0.3, 0.6), -0.2, 0.75), ("bruna", (0.15, 0.45, 0.3), 0.45, 0.75),
           ("dona_cida", (0.85, 0.75, 0.6), -0.85, -0.75), ("seu_jorge", (0.35, 0.2, 0.45), -0.2, -0.75), ("bruna", (0.6, 0.2, 0.35), 0.45, -0.75)]
    for n, rgb, y, x in fam:
        ch = person(n, "SittingChair", 30, (x, y, 0), math.radians(90 if x > 0 else -90), down=False, shirt_rgb=rgb, fc={"jawOpen": 0.25})
        sit_at(ch, (x, y, 0.47)); lap_arms(ch); rot_bone(ch, "mixamorig:Head", (1, 0, 0), -25)
    v = valdir_walk((-0.05, 1.1, tt), rot=0, fr=10, sp=0.55)
    light("POINT", (1.6, -1.2, 3.0), 260, (1.0, 0.78, 0.55))
    light("AREA", (-1.8, -2.5, 2.4), 90, (0.9, 0.85, 1.0), target=(0, 0, 1.3), size=2)
    camera((1.1, -3.3, 1.35), (0.0, 0.2, 1.45), lens=24, dof=3.3, fstop=5.6)
    render(OUT)


# ---------------- SEA / UNDERWATER (16–18.6 s) ----------------
def shot_w10():
    """'Segundo, entre no mar': night, Valdir waist-deep walking out to sea, lamp and palm on the shore."""
    night(-0.1, (2.0, 7, 0.4))
    plane("sand", (40, 20), (0, -8, 0.0), mat=flat_mat("sand", (0.6, 0.5, 0.35), 0.9))
    water = flat_mat("sea", (0.02, 0.08, 0.25), 0.05, emit=(0.02, 0.1, 0.4), strength=0.6)
    plane("sea", (40, 40), (0, 18, 0.9), mat=water)
    lamppost(-2.0, -1.5, 4.5)
    v = valdir_walk((0.0, 1.2, 0.0), rot=math.pi, fr=4)
    light("AREA", (0.6, 3.5, 2.2), 80, (0.6, 0.7, 1.0), target=(0, 1.2, 1.2), size=2)
    j = person("jefferson", "Idle", 30, (-0.9, -3.0, 0), math.pi, fc=DEADPAN)
    camera((0.6, 4.2, 1.15), (0.0, 1.2, 1.1), lens=26, dof=3.0, fstop=4); cam_track((0, 0.9, 0))
    render(OUT)


def shot_w11():
    """'e ande pelo fundo': underwater, blue glow, bubbles rising, Valdir walking along the sea bed."""
    global EXPO, VT, GLOW; EXPO = 0.0; VT = "AgX"; GLOW = (1.5, 7, 0.5)
    world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.02)
    w = bpy.data.worlds["W"].node_tree
    plane("bed", (30, 30), (0, 0, 0), mat=flat_mat("seabed", (0.1, 0.18, 0.35), 0.9))
    plane("back", (30, 12), (0, 10, 6), rot=(math.pi / 2, 0, math.pi), mat=flat_mat("deep", (0.0, 0.02, 0.1), 0.9, emit=(0.02, 0.08, 0.35), strength=1.2))
    import random as _r
    _r.seed(3)
    bub = flat_mat("bubble", (0.8, 0.9, 1.0), 0.05, emit=(0.6, 0.8, 1.0), strength=6)
    B = []
    for i in range(40):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=_r.uniform(0.012, 0.035), location=(_r.uniform(-0.6, 0.6), _r.uniform(0.2, 2.0), _r.uniform(0.3, 2.8)))
        bpy.context.object.data.materials.append(bub); B.append(bpy.context.object)
    weed = flat_mat("weed", (0.05, 0.45, 0.1), 0.6)
    for x in (-1.2, 1.0, 1.6):
        box("weed", (0.05, 0.05, 1.4), (x, 2.5, 0.7), weed, rot=(0, 0.3 * x, 0))
    light("SPOT", (0, 0.8, 5), 900, (0.5, 0.7, 1.0), target=(0, 1.2, 0), spot=45)
    v = valdir_walk((0.0, 1.2, 0.0), rot=0, fr=16)
    light("AREA", (0.2, -1.6, 1.8), 220, (0.55, 0.75, 1.0), target=(0, 1.2, 1.3), size=2.5)
    global UPDATE
    z0 = [b.location.z for b in B]
    def upd(f, u):
        for b, z in zip(B, z0): b.location.z = z + 0.03 * f
    UPDATE = upd
    camera((0.25, -0.6, 1.0), (0, 1.2, 1.45), lens=24, dof=1.9, fstop=4); cam_track((0, -0.9, 0))
    render(OUT)


# ---------------- DESERT / GLOBE (18.6–21.9 s) ----------------
def shot_w12():
    """'Terceiro, dê a volta inteira no planeta': desert, cacti, Valdir still striding."""
    global EXPO, VT; EXPO = -0.7; VT = "Standard"
    sky_backdrop(world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 1.0, rot=math.radians(40)))
    light("SUN", (5, -5, 10), 4.5, (1.0, 0.92, 0.8), target=(0, 0, 0), size=1.5)
    plane("dune", (80, 80), (0, 20, 0), mat=flat_mat("sanddesert", (0.75, 0.5, 0.28), 0.95))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=6, location=(-3, 14, -3.5))
    bpy.context.object.data.materials.append(flat_mat("hill", (0.7, 0.42, 0.22), 0.95))
    cac = flat_mat("cactus", (0.2, 0.5, 0.2), 0.7)
    for x, y in ((1.6, 3.0), (-1.8, 5.0), (2.6, 7.5), (-0.8, 9.0)):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.14, depth=1.6, location=(x, y, 0.8)); bpy.context.object.data.materials.append(cac)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=0.6, location=(x + 0.22, y, 1.0)); bpy.context.object.data.materials.append(cac)
    v = valdir_walk((0.0, 1.4, 0), rot=0, fr=22)
    camera((0.1, -0.9, 0.9), (0, 2.0, 1.4), lens=24, dof=2.4, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def shot_w13():
    """'e apareça atrás dele': the whole planet, a tiny Valdir walking over the top."""
    global EXPO, VT, GLOW; EXPO = 0.0; VT = "AgX"; GLOW = None
    world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.02)
    tex = ROOT + "/ep05_contramao/tex/terra.png"
    bpy.ops.mesh.primitive_uv_sphere_add(radius=3.0, segments=64, ring_count=32, location=(0, 0, -3.0))
    g = bpy.context.object; bpy.ops.object.shade_smooth()
    g.data.materials.append(img_mat("terra", tex, 0.3))
    light("SUN", (5, -8, 6), 4, (1, 0.97, 0.92), target=(0, 0, -3))
    v = valdir_walk((0.0, 0.0, 0.0), rot=0, fr=12, sp=0.0)
    global UPDATE
    def upd(f, u): g.rotation_euler.x = -0.012 * f
    UPDATE = upd
    camera((1.2, -9.5, 1.5), (0, 0, -1.2), lens=35, dof=9.5, fstop=11)
    render(OUT)


# ---------------- DAY: overtaking (21.9–27 s) ----------------
def shot_w14():
    """'Ultrapasse ele': day street, Jefferson walks at camera; soaking-wet Valdir comes up behind him."""
    day_street()
    j = walker("jefferson", 8, (-0.4, 1.4, 0), 0, fc=DEADPAN)
    v = valdir_walk((0.25, 2.8, 0), fr=18); wet(v)
    WALKERS[-2 if WALKERS[-1][0] is not v else -1] = (v, "Walking", 18, 1.25)
    camera((0.0, -0.75, 0.85), (0, 2.0, 1.45), lens=24, dof=2.3, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def shot_w15():
    """'encharcado, sem olhar': Valdir passes Jefferson, close, dripping, eyes front."""
    day_street()
    j = walker("jefferson", 8, (-0.45, 1.9, 0), 0, fc=DEADPAN)
    v = valdir_walk((0.3, 1.5, 0), fr=26); wet(v)
    camera((0.15, -0.35, 1.25), (0.15, 1.8, 1.45), lens=24, dof=1.9, fstop=4); cam_track((0, -0.9, 0))
    render(OUT)


def shot_w16():
    """'Você tava indo pra lá o tempo todo, porque…': back to the opening shot, Valdir ahead, Jefferson behind. Hard cut."""
    day_street()
    v = valdir_walk((0.35, 1.5, 0), fr=8); wet(v)
    j = walker("jefferson", 16, (-0.5, 4.2, 0), 0, fc=DEADPAN)
    camera((0.05, -0.75, 0.75), (0.2, 2.5, 1.45), lens=24, dof=2.3, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)
