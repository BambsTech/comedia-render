# EP18 "barbeiro": the barber ruins your cut and you say "ficou top". Rival look (RIVAL.md), reuses ep17 helpers
# (bright, head_yaw, ramp, tower, city, car). exec'd by shot.py after ep17.py. Shots shot_r01..r15.
T18 = ROOT + "/ep18_barbeiro/tex"
HAIR = (0.22, 0.12, 0.05)
SKIN = (0.93, 0.72, 0.6)
PATCH_X = float(os.environ.get("PATCH_X", "0.1"))
BARBER_SHIRT = (0.08, 0.08, 0.1)


def mirror_mat():
    m = bpy.data.materials.new("mirror"); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (0.9, 0.92, 0.95, 1); p.inputs["Metallic"].default_value = 1.0; p.inputs["Roughness"].default_value = 0.02
    return m


def hair_cap(c, patch=True, long=0.0):
    """Brown hair on bald Valdir (follows the head every frame). patch = crooked bald hole at the back; long = hair hanging down his back (m)."""
    hm = flat_mat("hair", HAIR, 0.8); sk = flat_mat("patch", SKIN, 0.55)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.105, location=(0, 0, 0)); cap = bpy.context.object; cap.data.materials.append(hm)
    cap.scale = (1.0, 0.78, 1.12)
    parts = [(cap, Vector((0, 0.01, 0.035)))]
    if patch:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(0, 0, 0)); p = bpy.context.object; p.data.materials.append(sk)
        p.scale = (1.15, 0.9, 0.6); parts.append((p, Vector((0.0, PATCH_X, 0.03))))
    if long:
        bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0)); L = bpy.context.object; L.data.materials.append(hm)
        L.scale = (0.2, long, 0.05); parts.append((L, Vector((0, 0.11, -long / 2 + 0.05))))
    def fn(ch):
        bpy.context.view_layer.update()
        arm = ch["arm"]; pb = arm.pose.bones["mixamorig:Head"]; M = arm.matrix_world @ pb.matrix
        q = M.to_quaternion()
        for o, off in parts:
            o.location = M @ Vector((0, 0.1, 0)) + q @ Vector((off.x, off.z, -off.y))
            o.rotation_euler = q.to_euler()
    keep(c, fn); fn(c)
    return parts


def thumbs_up(c, side="Right"):
    sx = -1 if side == "Right" else 1
    aim_local(c, f"mixamorig:{side}Arm", (sx * 0.35, -0.5, -0.55)); aim_local(c, f"mixamorig:{side}ForeArm", (sx * 0.05, -0.6, 0.8))
    aim_local(c, f"mixamorig:{side}Hand", (sx * 0.05, -0.3, 1))


def barber_chair(x, y, rot=0.0):
    red = flat_mat("bcred", (0.8, 0.06, 0.08), 0.35); chrome = flat_mat("bcchrome", (0.8, 0.8, 0.82), 0.15)
    e = bpy.data.objects.new("bchair", None); scn.collection.objects.link(e)
    parts = [soft_box("bcs", (0.55, 0.55, 0.12), (0, 0, 0.58), red, 0.04, 1), soft_box("bcb", (0.55, 0.12, 0.75), (0, 0.3, 1.0), red, 0.04, 1),
             box("bcp", (0.12, 0.12, 0.5), (0, 0, 0.27), chrome), box("bcbase", (0.6, 0.6, 0.04), (0, 0, 0.02), chrome)]
    for sx in (-1, 1): parts.append(soft_box("bca", (0.08, 0.5, 0.06), (sx * 0.3, 0.0, 0.8), red, 0.02, 1))
    for p in parts: p.parent = e
    e.location = (x, y, 0); e.rotation_euler.z = rot
    return e


def barbershop(customers=True, mirror=True, poster=False):
    """Bright barbearia: black & white tiles, mint walls, mirror wall at -Y... customers face the mirror (+Y wall)."""
    bright(-1.55)
    a = flat_mat("tileA", (0.95, 0.95, 0.95), 0.3); b = flat_mat("tileB", (0.06, 0.06, 0.07), 0.3)
    for i in range(-5, 6):
        for j in range(-4, 6):
            box("tile", (0.6, 0.6, 0.01), (i * 0.6, j * 0.6, 0.005), a if (i + j) % 2 else b)
    wall = flat_mat("bwall", (0.6, 0.88, 0.82), 0.7)
    box("bback", (7, 0.1, 3.0), (0, 2.6, 1.5), wall)
    for sx in (-1, 1): box("bside", (0.1, 6, 3.0), (sx * 3.3, 0.0, 1.5), wall)
    box("bceil", (7, 6, 0.1), (0, 0, 3.0), flat_mat("bce", (0.97, 0.97, 0.97), 0.8))
    if mirror:
        mm = mirror_mat()
        box("wmirror", (4.2, 0.03, 1.2), (0, 2.53, 1.55), mm)
        box("mframe", (4.35, 0.04, 1.35), (0, 2.55, 1.55), flat_mat("mfr", (0.15, 0.1, 0.06), 0.4))
    box("counter", (4.4, 0.4, 0.9), (0, 2.3, 0.45), flat_mat("bcnt", (0.98, 0.98, 0.98), 0.4))
    card("sign", f"{T18}/sign.png", 3.0, (0, 2.53, 2.55), (math.pi / 2, 0, 0), emit=0.3)
    card("clock", f"{T18}/clock.png", 0.4, (-2.4, 2.53, 2.45), (math.pi / 2, 0, 0))
    box("bfront", (7, 0.1, 3.0), (0, -2.6, 1.5), wall)
    box("bwin", (2.4, 0.12, 1.4), (-1.6, -2.6, 1.6), flat_mat("bwinm", (0.6, 0.8, 1.0), 0.1, emit=(0.7, 0.85, 1.0), strength=0.8))
    if poster: card("poster", f"{T18}/poster.png", 0.9, (1.4, -2.54, 1.6), (math.pi / 2, 0, math.pi), emit=0.3)
    # barber pole
    for k in range(8):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=0.12, location=(3.15, 1.8, 1.2 + k * 0.12))
        bpy.context.object.data.materials.append(flat_mat("pole" + str(k % 3), [(0.85, 0.05, 0.08), (0.97, 0.97, 0.97), (0.1, 0.2, 0.75)][k % 3], 0.3))
    for x in (-1.3, 0.0, 1.3): barber_chair(x, 1.3, math.pi)
    box("wbench", (2.4, 0.45, 0.45), (0, -1.9, 0.23), flat_mat("bench", (0.1, 0.2, 0.75), 0.4))
    light("AREA", (0, 0.0, 2.9), 300, (1, 0.98, 0.95), target=(0, 0.5, 0), size=4)
    light("AREA", (0, -2.2, 2.0), 140, (1, 0.98, 0.95), target=(0, 1.3, 1.0), size=3)
    P = {}
    if customers:
        P["c1"] = person("seu_jorge", "SittingChair", 30, (-0.6, -2.0, 0), 0, down=False, shirt_rgb=(0.45, 0.65, 0.95), fc=STARE)
        sit_at(P["c1"], (-0.6, -1.95, 0.47)); lap_arms(P["c1"])
        P["c2"] = person("bruna", "SittingChair", 30, (0.6, -2.0, 0), 0, down=False, fc=STARE)
        sit_at(P["c2"], (0.6, -1.95, 0.47)); lap_arms(P["c2"])
    return P


def chair_legs(c):
    """Thighs forward over the seat, shins hanging down in front of it, feet flat."""
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(c, f"mixamorig:{side}UpLeg", (sx * 0.12, -1, -0.05))
        aim_local(c, f"mixamorig:{side}Leg", (sx * 0.05, -0.15, -1))
        aim_local(c, f"mixamorig:{side}Foot", (0, -1, -0.3))


def valdir_chair(fc=None, patch=True):
    """Valdir in the middle chair facing the mirror (+Y)."""
    v = person("valdir", "SittingChair", 30, (0, 1.3, 0), math.pi, down=False, fc=fc or GRIN)
    sit_at(v, (0, 1.32, 0.64)); lap_arms(v)
    keep(v, chair_legs)
    hair_cap(v, patch)
    return v


def barber(loc=(0.45, 0.6, 0), rot=math.pi * 0.85, fc=None):
    j = person("jefferson", None, 30, loc, rot, shirt_rgb=BARBER_SHIRT, fc=fc or dict(GRIN, jawOpen=0.05))
    return j


def hand_mirror(j, side="Left"):
    mm = mirror_mat()
    bpy.ops.mesh.primitive_cylinder_add(radius=0.13, depth=0.02, location=(0, 0, 0)); m = bpy.context.object; m.data.materials.append(mm)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.14, depth=0.015, location=(0, 0, 0)); rim = bpy.context.object; rim.data.materials.append(flat_mat("hrim", (0.1, 0.08, 0.06), 0.4))
    def fn(c):
        bpy.context.view_layer.update(); h = bone_world(c, f"mixamorig:{side}Hand")
        for o, dz in ((m, 0.0), (rim, -0.006)):
            o.location = h + Vector((0, 0, 0.12 + dz)); o.rotation_euler = (math.radians(80), 0, math.pi)
    keep(j, fn)


# cuts: 0 3.33 4.74 6.19 6.79 8.23 9.9 11.73 13.91 15.92 17.8 19.46 21.94 22.87 24.92 | 25.6
def frame0_r(full=False):
    P = barbershop()
    v = valdir_chair(dict(GRIN, jawOpen=0.1))
    keep(v, thumbs_up)
    j = barber((-0.75, 1.0, 0), math.pi * 0.75)
    keep(j, lambda c: point_at(c, head(v) + Vector((0, -0.05, 0.05)), "Left"))
    # camera behind Valdir's head: the crooked bald patch big in frame, his grin + thumbs up in the wall mirror
    camera((0.32, 0.5, 1.55), (-0.15, 2.5, 1.3), lens=28, dof=0.85, fstop=6)
    globals()["PUSH"] = 0.08
    return v


def shot_r01():
    """FRAME 0 HOOK: back of Valdir's head, crooked bald patch in the brown hair; barber holds the hand mirror; Valdir grins thumbs-up in the wall mirror."""
    frame0_r(); render(OUT)


def shot_r02():
    """'a maioria das pessoas fala': front, Valdir in the chair, cape on, small grin."""
    barbershop(customers=False, mirror=False)
    v = valdir_chair(dict(GRIN, jawOpen=0.05))
    box("cape", (0.6, 0.35, 0.55), (0, 1.15, 0.95), flat_mat("capem", (0.1, 0.2, 0.75), 0.6))
    camera((0.0, 2.35, 1.35), (0.0, 1.3, 1.15), lens=40, dof=1.05, fstop=4)
    render(OUT)


def shot_r03():
    """'ficou top, valeu': big thumbs up, mega grin, barber proud behind."""
    barbershop(customers=False, mirror=False)
    v = valdir_chair(MEGA); keep(v, thumbs_up)
    j = barber((0.45, 0.85, 0), 0.4, dict(GRIN, jawOpen=0.1))
    camera((0.0, 2.4, 1.4), (0.1, 1.2, 1.25), lens=35, dof=1.15, fstop=4)
    render(OUT)


def shot_r04():
    """'Erro.': big face straight-on, deadpan."""
    barbershop(customers=False, mirror=False)
    v = valdir_chair(DEADPAN)
    h = head(v); camera(h + Vector((0, 0.9, 0.02)), h + Vector((0, 0, -0.03)), lens=50, dof=0.9, fstop=2.8)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_r05():
    """'Agora ele vai fazer de novo.': the barber grinning, clippers up, heading for the next customer."""
    barbershop(customers=True, mirror=False)
    j = barber((0.0, -0.6, 0), math.pi, dict(GRIN, jawOpen=0.12))
    clip_ = box("clippers", (0.06, 0.04, 0.16), (0, 0, 0), flat_mat("clipm", (0.1, 0.1, 0.1), 0.3))
    def fn(c):
        aim_local(c, "mixamorig:RightArm", (-0.3, -0.5, -0.1)); aim_local(c, "mixamorig:RightForeArm", (-0.05, -0.3, 1))
        bpy.context.view_layer.update(); clip_.location = bone_world(c, "mixamorig:RightHand") + Vector((0, 0, 0.1))
    keep(j, fn)
    camera((0.0, 0.8, 1.45), (0.0, -0.6, 1.4), lens=38, dof=1.4, fstop=4)
    render(OUT)


def shot_r06():
    """'A solução tem três etapas.': Valdir centred in the chair, straight-on wide, the whole shop around him."""
    barbershop(customers=True)
    v = valdir_chair(DEADPAN)
    camera((0.0, 2.3, 1.3), (0.0, 0.6, 1.05), lens=24, dof=1.0, fstop=5)
    # from behind he faces the mirror; use the mirror: we see him reflected straight-on
    render(OUT)


def shot_r07():
    """'Primeiro, não saia da cadeira.': gripping both armrests, deadpan, the barber pointing at the door."""
    barbershop(customers=False, mirror=False)
    v = valdir_chair(dict(DEADPAN, browDownLeft=0.5, browDownRight=0.5))
    keep(v, lambda c: (hand_to(c, "Left", Vector((0.3, 1.3, 0.83)), (0, -0.5, -1)), hand_to(c, "Right", Vector((-0.3, 1.3, 0.83)), (0, -0.5, -1))))
    j = barber((0.75, 0.6, 0), math.pi * 0.8, STARE)
    keep(j, lambda c: point_at(c, Vector((3, -3, 1.3)), "Right"))
    camera((0.0, 2.6, 1.4), (0.2, 1.1, 1.15), lens=32, dof=1.5, fstop=4)
    render(OUT)


def shot_r08():
    """'fique sentado nos próximos nove clientes': wide, Valdir in the middle chair still there while the barber cuts customers either side; clock behind."""
    barbershop(customers=False, mirror=False)
    v = valdir_chair(DEADPAN)
    for x, n, rgb in ((-1.3, "seu_jorge", (0.45, 0.65, 0.95)), (1.3, "bruna", None)):
        c = person(n, "SittingChair", 30, (x, 1.3, 0), math.pi, down=False, shirt_rgb=rgb, fc=STARE); sit_at(c, (x, 1.32, 0.64)); lap_arms(c)
        keep(c, lambda c_, s=(1 if x < 0 else -1): head_yaw(c_, s * 50))
    j = barber((-1.3, 0.75, 0), math.pi * 0.85)
    camera((0.0, 2.35, 1.55), (0.0, 0.5, 1.0), lens=20, dof=1.4, fstop=6)
    render(OUT)


def shot_r09():
    """'Segundo, leve o cabelo pra casa. Todo.': Valdir walking out hugging a giant pile of hair, everyone staring."""
    barbershop(customers=True, mirror=False)
    v = person("valdir", None, 30, (0.0, -0.4, 0), 0, fc=DEADPAN)
    hair_cap(v)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.38, location=(0.0, -0.62, 1.05)); pile = bpy.context.object
    pile.scale = (1.25, 0.8, 0.9); pile.data.materials.append(flat_mat("pile", HAIR, 0.95))
    keep(v, lambda c: (hand_to(c, "Left", Vector((0.25, -0.75, 1.0)), (0, -0.5, 0)), hand_to(c, "Right", Vector((-0.25, -0.75, 1.0)), (0, -0.5, 0))))
    camera((0.0, -2.4, 1.4), (0.0, -0.4, 1.15), lens=26, dof=1.9, fstop=5)
    render(OUT)


def shot_r10():
    """'Cole fio por fio.': home bathroom mirror, Valdir sticking single hairs on, the bag beside him."""
    bright(-1.5)
    plane("hfloor", (8, 8), (0, 0, 0), mat=flat_mat("hfl", (0.85, 0.9, 0.95), 0.4))
    box("hwall", (6, 0.1, 3), (0, 1.2, 1.5), flat_mat("hwl", (1.0, 0.85, 0.6), 0.7))
    box("hsink", (0.8, 0.5, 0.85), (0, 0.9, 0.43), flat_mat("sink", (0.97, 0.97, 0.97), 0.3))
    box("hmirror", (0.9, 0.03, 0.9), (0, 1.14, 1.6), mirror_mat())
    v = person("valdir", None, 30, (0.0, 0.3, 0), math.pi, fc=dict(DEADPAN, browDownLeft=0.4, browDownRight=0.4))
    hair_cap(v)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.25, location=(0.5, 0.85, 1.0)); bag = bpy.context.object
    bag.scale = (1, 0.8, 0.8); bag.data.materials.append(flat_mat("pile", HAIR, 0.95))
    keep(v, lambda c: hand_to(c, "Right", head(c) + Vector((0.08, 0.02, 0.02)), (0, 0.3, 1)))
    camera((0.35, -1.1, 1.65), (0.0, 1.1, 1.55), lens=40, dof=2.3, fstop=4)
    render(OUT)


def shot_r11():
    """'Terceiro, deixe crescer.': Valdir centred on the street with enormous hair down to the ground and beyond."""
    city(); v = person("valdir", None, 30, (0, 0, 0), 0, fc=DEADPAN)
    hair_cap(v, patch=False, long=1.6)
    hair_trail((0.0, 0.12), 7, 0.45)
    camera((2.6, -2.6, 1.5), (0.0, 1.2, 0.9), lens=30, dof=3.8, fstop=6)
    render(OUT)


def hair_trail(start, length, width=0.5):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(start[0], start[1] + length / 2, 0.08))
    t = bpy.context.object; t.scale = (width, length, 0.16); t.data.materials.append(flat_mat("trail", HAIR, 0.9))
    return t


def shot_r12():
    """'Atravesse a cidade com o cabelo arrastando pela avenida.': aerial, Valdir walking down the avenue, a brown hair river behind him for blocks."""
    city()
    v = walker("valdir", 6, (10.0, -30.0, 0), 0, fc=DEADPAN)
    hair_cap(v, patch=False, long=1.2)
    tr = hair_trail((10.0, -29.6), 90, 1.0)
    def follow(c):
        bpy.context.view_layer.update(); h = bone_world(c, "mixamorig:Head")
        tr.location = (h.x, h.y + 0.15 + 45, 0.08)          # front end glued behind his head, 90 m of hair behind him
    keep(v, follow)
    camera((15.0, -40.0, 7.5), (10.0, -28.0, 0.8), lens=30, dof=None)
    cam_track((0, -0.9, 0))
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_r13():
    """'Pare o trânsito.': street level, a line of colourful cars stopped at the hair river, drivers staring."""
    city()
    bpy.ops.mesh.primitive_cube_add(size=1, location=(10.0, -4.0, 0.1)); t = bpy.context.object
    t.scale = (40, 1.4, 0.2); t.data.materials.append(flat_mat("trail", HAIR, 0.9))
    cols = [SAT["red"], SAT["yellow"], SAT["blue"], SAT["green"], SAT["teal"], SAT["orange"]]
    for k in range(6): car(8.6, -7.2 - k * 4.6, cols[k], 0, f"tc{k}")
    for k in range(6): car(11.4, -7.2 - k * 4.6, cols[(k + 3) % 6], 0, f"td{k}")
    camera((15.5, 1.5, 5.5), (9.5, -9.0, 0.3), lens=28, dof=None)
    render(OUT)


def shot_r14():
    """'Agora a barbearia inteira pede o seu corte,': the shop full, every customer with Valdir's crooked patch, the CORTE DO VALDIR poster."""
    barbershop(customers=False, mirror=False, poster=True)
    v = person("valdir", None, 30, (1.5, -0.6, 0), math.pi * 1.05, fc=MEGA); hair_cap(v); keep(v, thumbs_up)
    for x, n, rgb in ((-1.3, "seu_jorge", (0.45, 0.65, 0.95)), (0.0, "bruna", SAT["green"]), (1.3, "dona_cida", SAT["teal"])):
        c = person(n, "SittingChair", 30, (x, 1.3, 0), math.pi, down=False, shirt_rgb=rgb, fc=GRIN); sit_at(c, (x, 1.32, 0.64)); lap_arms(c)
        keep(c, thumbs_up)
    camera((0.4, 2.35, 1.6), (0.6, -0.5, 1.05), lens=20, dof=2.0, fstop=6)
    render(OUT)


def shot_r15():
    """'porque…': hard cut back to frame 0 (loop)."""
    frame0_r(); render(OUT)
