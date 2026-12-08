# EP27 "bebê no ônibus": copy of ref DgrnwXoAGvq scene by scene. Shots shot_o01..o16.
# Bus interior: aisle along Y, front of bus at -Y. Seated people face -Y (rot 0). Valdir = hero.
# Parents = bruna + jefferson; headphones guy = seu_jorge. Baby = blanket bundle prop.
PINK27 = (0.85, 0.2, 0.35)
BLUE27 = (0.1, 0.25, 0.55)
GREEN27 = (0.2, 0.42, 0.18)
CRY = dict(UPSIDE, jawOpen=0.55, eyeSquintLeft=1.0, eyeSquintRight=1.0, browInnerUp=1.0)


def baby(loc, rot_z=0.0, crying=True):
    """Swaddled baby: blanket bundle + head; mouth open when crying."""
    e = bpy.data.objects.new("baby", None); scn.collection.objects.link(e)
    skin = flat_mat("babyskin", (0.62, 0.42, 0.3), 0.55)
    parts = [soft_box("swaddle", (0.2, 0.36, 0.17), (0, 0.04, 0), flat_mat("swaddle", (0.95, 0.75, 0.82), 0.9), 0.08, 2)]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.085, location=(0, -0.17, 0.05)); h = bpy.context.object
    h.data.materials.append(skin); bpy.ops.object.shade_smooth(); parts.append(h)
    if crying:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.025, location=(0, -0.245, 0.03)); m = bpy.context.object
        m.scale = (1, 0.4, 1.3); m.data.materials.append(flat_mat("babymouth", (0.25, 0.04, 0.05), 0.5)); parts.append(m)
    for p in parts: p.parent = e
    e.location = loc; e.rotation_euler.z = rot_z
    return e


def bus_inside(rows=6):
    """Night city-bus interior: grey floor, beige walls, dark windows, yellow grab poles, two seat columns."""
    night(-0.1, (2.5, 6, 0.3)); globals()["PUSH"] = 0.32
    wall = flat_mat("buswall", (0.55, 0.45, 0.34), 0.6)
    plane("busfloor", (2.6, 13), (0, 2, 0), mat=flat_mat("busfloor", (0.62, 0.56, 0.48), 0.7))
    plane("busceil", (2.6, 13), (0, 2, 2.25), rot=(math.pi, 0, 0), mat=flat_mat("busceil", (0.7, 0.64, 0.56), 0.8))
    for sx in (-1, 1):
        box(f"buslow{sx}", (0.06, 13, 0.85), (sx * 1.3, 2, 0.42), wall)
        box(f"bushigh{sx}", (0.06, 13, 0.3), (sx * 1.3, 2, 2.1), wall)
        box(f"buswin{sx}", (0.04, 13, 1.1), (sx * 1.31, 2, 1.4), flat_mat("buswin", (0.02, 0.02, 0.022), 0.05))
        for k in range(7):
            box("winpost", (0.08, 0.07, 1.1), (sx * 1.28, -4 + k * 2, 1.4), wall)
            box("pole", (0.035, 0.035, 2.25), (sx * 0.42, -4 + k * 2, 1.12), flat_mat("pole", (0.95, 0.78, 0.1), 0.35))
        box(f"rail{sx}", (0.035, 13, 0.035), (sx * 0.42, 2, 2.0), flat_mat("pole", (0.95, 0.78, 0.1), 0.35))
        for k in range(12): box("strap", (0.03, 0.03, 0.32), (sx * 0.42, -4 + k * 1.0 + 0.5, 1.84), flat_mat("pole", (0.95, 0.78, 0.1), 0.35), rot=(0.15 * ((k % 3) - 1), 0, 0))
    for k in range(5):
        light("AREA", (0, -4 + k * 3, 2.15), 160, (1.0, 0.8, 0.55), target=(0, -4 + k * 3, 0), size=1.2)


def bus_people():
    """Valdir front-right, parents+baby directly behind him, Seu Jorge across the aisle, extras."""
    v = seat_side("valdir", 0.75, 0.0, 0, rgb=GREEN27)
    b = seat_side("bruna", 0.25, 0.95, 0, rgb=PINK27, fc=SHOCK)
    j = seat_side("jefferson", 0.75, 0.95, 0, rgb=(0.9, 0.9, 0.88))
    s = seat_side("seu_jorge", -0.75, 0.3, 0, rgb=BLUE27)
    lap = hands_mid(b)
    kid = person("jefferson", "SittingChair", 30, (lap.x, lap.y - 0.05, lap.z - 0.05), 0, down=False, shirt_rgb=(1.0, 0.93, 0.6), fc=CRY)
    def tiny(ch):
        ch["root"].scale = (0.4, 0.4, 0.4); ch["root"].location = Vector((lap.x, lap.y - 0.02, lap.z - 0.02)); bpy.context.view_layer.update()
    keep(kid, tiny); tiny(kid)
    for x, y, n in ((-0.25, 0.3, "dona_cida"), (-0.75, 1.3, "jefferson"), (0.75, 2.0, "seu_jorge")):
        seat_side(n, x, y, 0, rgb=(0.5, 0.45, 0.6))
    for cm in [m for m in bpy.data.materials if m.name.startswith("chairblue")]:
        cm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.72, 0.62, 0.5, 1)
    for o in [o for o in bpy.data.objects if o.name.startswith("chair") and o.type == "EMPTY"]:
        hb_ = soft_box("hiback", (0.46, 0.06, 0.3), (0, 0.24, 0.92), cm, 0.03, 1) if (cm := bpy.data.materials.get("chairblue")) else None
        if hb_: hb_.parent = o
    return v, b, j, s, kid


def headphones(ch):
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_bone(ch, f"mixamorig:{side}Arm", (sx * 0.75, -0.2, 0.35)); aim_bone(ch, f"mixamorig:{side}ForeArm", (-sx * 0.85, -0.1, 0.25))
    bpy.context.view_layer.update()
    h = head(ch); m = flat_mat("phones", (0.03, 0.03, 0.035), 0.25)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=0.08, location=(h.x + sx * 0.13, h.y - 0.01, h.z - 0.1), rotation=(0, math.pi / 2, 0))
        bpy.context.object.data.materials.append(m)
    box("band", (0.28, 0.05, 0.05), (h.x, h.y + 0.01, h.z + 0.05), m)


def look_back(ch, deg=150):
    rot_bone(ch, "mixamorig:Spine2", (0, 1, 0), deg * 0.35)
    rot_bone(ch, "mixamorig:Neck", (0, 1, 0), deg * 0.3)
    rot_bone(ch, "mixamorig:Head", (0, 1, 0), deg * 0.35)
    bpy.context.view_layer.update()


def shot_o01():
    """'Se você pega ônibus com bebê chorando': selfie close-up, Valdir pained, baby screaming right behind him."""
    bus_inside(); v, b, j, s, kid = bus_people(); face(v, DEADPAN)
    h = head(v); camera(h + Vector((0.05, -0.7, 0.1)), h + Vector((-0.3, 0.4, -0.05)), lens=20, dof=0.7, fstop=4)
    render(OUT)


def shot_o02():
    """'a maioria põe o fone': across the aisle, Seu Jorge slides headphones on, eyes shut, blissful."""
    bus_inside(); v, b, j, s, kid = bus_people(); headphones(s); face(s, {"eyeBlinkLeft": 1, "eyeBlinkRight": 1, "mouthSmileLeft": 0.4, "mouthSmileRight": 0.4})
    h = head(s); camera(h + Vector((0.7, -1.3, 0.1)), h + Vector((0, 0, -0.2)), lens=30, dof=1.5, fstop=3.5)
    render(OUT)


def shot_o03():
    """'ERRO!': hard push into Valdir, dead stare to lens. (B&W)"""
    bus_inside(); v, b, j, s, kid = bus_people(); face(v, STARE)
    h = head(v); camera(h + Vector((0, -0.55, 0)), h + Vector((0, 0, -0.03)), lens=35, dof=0.55, fstop=2.8)
    render(OUT)


def shot_o04():
    """'Você é educado demais': B&W close-up, smug grin to lens."""
    bus_inside(); v, b, j, s, kid = bus_people(); face(v, GRIN)
    h = head(v); camera(h + Vector((-0.2, -0.75, 0.08)), h + Vector((0, 0, -0.05)), lens=30, dof=0.75, fstop=3)
    render(OUT)


def shot_o05():
    """'Sorri pro bebê!': B&W wide from the aisle; Valdir twisted round over his seat, waving at the baby, parents frozen."""
    bus_inside(); v, b, j, s, kid = bus_people(); look_back(v); keep(v, wave_local); face(v, CREEPY)
    camera((-0.6, -1.2, 1.45), (0.6, 0.6, 1.05), lens=24, dof=1.8, fstop=5)
    render(OUT)


def shot_o06():
    """'A viagem inteira!': B&W, the lit bus rolls past at night, outside."""
    night_street(); bb = bus(y=8, night_lights=True); mover(bb, (0, -6, 0))
    light("AREA", (1.5, 2, 4), 250, (1.0, 0.85, 0.6), target=(-2.6, 5, 1), size=4)
    light("AREA", (-2.6, 5, 4.5), 60, (1, 1, 0.9), target=(-2.6, 5, 0), size=8)
    camera((2.2, 1.0, 1.1), (-2.6, 5, 1.8), lens=24, dof=6, fstop=8)
    render(OUT)


def shot_o07():
    """'Quarenta pontos!': B&W extreme close-up, eyes slide sideways, creepy smile."""
    bus_inside(); v, b, j, s, kid = bus_people(); face(v, CREEPY); eyes_side(v)
    h = head(v); camera(h + Vector((-0.05, -0.38, 0.0)), h + Vector((0, 0, -0.04)), lens=40, dof=0.38, fstop=2.4)
    render(OUT)


def shot_o08():
    """'Aí decide: a culpa é dos pais': colour back; over Valdir's bald head, Bruna + baby and Jefferson stare at him."""
    bus_inside(); v, b, j, s, kid = bus_people(); look_back(v, 170); face(j, SHOCK)
    camera((1.2, -0.25, 1.38), head(b) + Vector((0, 0, -0.2)), lens=24, dof=1.0, fstop=3.5)
    render(OUT)


def shot_o09():
    """'Quando eles descem': night stop, bus pulls away, parents walk off with the baby."""
    night_street(); bb = bus(y=-2, night_lights=True); mover(bb, (0, -4, 0), 3)
    b = walker("bruna", 0, (0.2, 2.0, 0), 0, rgb=PINK27); j = walker("jefferson", 6, (-0.35, 2.3, 0), 0, rgb=(0.9, 0.9, 0.88))
    hp = hands_mid(b); kid = baby((hp.x, hp.y, hp.z + 0.1), 0, crying=False); kid.parent = b["root"]; kid.matrix_parent_inverse = b["root"].matrix_world.inverted()
    camera((2.6, -5.5, 1.5), (-1.5, 2, 1.2), lens=26, dof=6, fstop=8)
    render(OUT)


def shot_o10():
    """'você vai atrás!': from behind, Valdir tails the couple down the dark street at a creepy distance."""
    night_street()
    walker("bruna", 0, (0.2, -6, 0), 0, rgb=PINK27); walker("jefferson", 6, (-0.35, -5.7, 0), 0, rgb=(0.9, 0.9, 0.88))
    walker("valdir", 12, (0.0, 0.0, 0), 0, rgb=GREEN27)
    globals()["CAMVEL"] = (0, -0.9, 0)
    camera((0.4, 3.2, 1.6), (0, -6, 1.2), lens=30, dof=7, fstop=8)
    render(OUT)


def nursery(door_open=1.0, doorway_light=False):
    """Lilac nursery: crib against the back wall, mobile, window at -X, door at +X. Returns crib centre."""
    night(-0.4, (2.0, 5, 0.3))
    wallm = tex_mat("plaster", "painted_plaster_wall", 0.6, tint=(0.55, 0.55, 0.9))
    plane("floor", (6, 6), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.7, 0.6, 0.55)))
    plane("ceil", (6, 6), (0, 0, 2.6), rot=(math.pi, 0, 0), mat=flat_mat("ceil", (0.5, 0.5, 0.7), 0.9))
    plane("wall_back", (6, 2.6), (0, 1.6, 1.3), rot=(math.pi / 2, 0, 0), mat=wallm)
    plane("wall_left", (6, 2.6), (-1.8, 0, 1.3), rot=(math.pi / 2, 0, math.pi / 2), mat=wallm)
    box("wall_r1", (0.1, 2.0, 2.6), (1.8, 0.6, 1.3), wallm); box("wall_r2", (0.1, 2.0, 2.6), (1.8, -2.4, 1.3), wallm)
    box("wall_r3", (0.1, 1.0, 0.5), (1.8, -0.9, 2.35), wallm)
    d = box("door", (0.04, 0.9, 2.1), (1.8, -0.45, 1.05), flat_mat("door", (0.95, 0.95, 0.95), 0.5))
    d.location = (1.8 + 0.45 * math.sin(door_open * 1.4), -1.35 + 0.45 * math.cos(door_open * 1.4), 1.05); d.rotation_euler.z = door_open * 1.4
    if doorway_light: light("AREA", (2.6, -0.9, 1.6), 400, (1.0, 0.8, 0.55), target=(0.5, -0.5, 1), size=1.2)
    wood = flat_mat("crib", (0.85, 0.7, 0.5), 0.5)
    cx, cy = 0.0, 1.05
    soft_box("cribmat", (2.0, 0.7, 0.12), (cx, cy, 0.45), flat_mat("cribsheet", (0.96, 0.96, 0.98), 0.9), 0.04)
    for sy in (-0.37, 0.37): box("rail", (2.1, 0.05, 0.05), (cx, cy + sy, 0.95), wood)
    for sx in (-1.05, 1.05): box("endp", (0.06, 0.8, 0.95), (cx + sx, cy, 0.48), wood)
    for k in range(20):
        for sy in (-0.37, 0.37): box("slat", (0.03, 0.03, 0.55), (cx - 0.95 + k * 0.1, cy + sy, 0.68), wood)
    box("mobile_arm", (0.03, 0.03, 0.7), (cx, cy, 1.9), wood)
    for k, c in enumerate(((0.6, 0.3, 0.8), (0.3, 0.5, 0.9), (0.9, 0.6, 0.2))):
        a = k * 2.1; bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(cx + 0.2 * math.cos(a), cy + 0.2 * math.sin(a), 1.65))
        bpy.context.object.data.materials.append(flat_mat(f"mob{k}", c, 0.5))
    light("AREA", (-1.0, -1.0, 2.4), 60, (0.55, 0.6, 1.0), target=(0, 1, 0.5), size=2)
    return Vector((cx, cy, 0.5))


def shot_o11():
    """'Três da manhã': alarm clock 03:00 on the windowsill; Valdir's face rises in the dark window behind it."""
    nursery()
    box("sill", (0.4, 1.2, 0.06), (-1.6, -0.3, 0.95), flat_mat("sill", (0.7, 0.55, 0.4), 0.6))
    bpy.data.objects["wall_left"].hide_render = True
    wm = tex_mat("plaster", "painted_plaster_wall", 0.6, tint=(0.55, 0.55, 0.9))
    box("wl1", (0.1, 2.5, 2.6), (-1.85, -2.05, 1.3), wm); box("wl2", (0.1, 2.5, 2.6), (-1.85, 1.45, 1.3), wm)
    box("wl3", (0.1, 1.0, 0.98), (-1.85, -0.3, 0.49), wm); box("wl4", (0.1, 1.0, 0.6), (-1.85, -0.3, 2.3), wm)
    box("nightbg", (0.05, 6, 3), (-3.2, 0, 1.5), flat_mat("nightbg", (0.01, 0.02, 0.06), 0.9))
    light("AREA", (-1.6, -0.3, 1.0), 25, (0.5, 0.6, 1.0), target=(-2.3, -0.3, 1.5), size=0.6)
    box("clock", (0.12, 0.22, 0.12), (-1.5, -0.3, 1.04), flat_mat("clockbody", (0.9, 0.2, 0.2), 0.4))
    bpy.ops.object.text_add(location=(-1.435, -0.38, 1.0), rotation=(math.pi / 2, 0, math.pi / 2)); t = bpy.context.object
    t.data.body = "03:00"; t.data.size = 0.06; t.data.materials.append(flat_mat("digits", (1, 0.2, 0.1), 0.3, emit=(1, 0.15, 0.05), strength=12))
    v = person("valdir", "Idle", 30, (-2.15, -0.3, -0.25), math.pi / 2, shirt_rgb=GREEN27, fc=CREEPY)
    camera((-0.9, -0.5, 1.15), (-1.7, -0.3, 1.25), lens=35, dof=0.6, fstop=2.8)
    render(OUT)


def shot_o12():
    """'entra no quarto': through the crib bars, the door swings open and Valdir creeps in on tiptoe."""
    nursery(door_open=1.0)
    walker("valdir", 4, (1.5, -0.9, 0), math.pi / 2 + 0.4, rgb=GREEN27, fc=CREEPY)
    camera((-0.3, 1.35, 0.7), (1.5, -0.8, 1.1), lens=24, dof=2.2, fstop=4)
    render(OUT)


def shot_o13():
    """'deita no berço': he swings a leg over the crib rail."""
    c = nursery()
    v = person("valdir", "Idle", 30, (c.x + 0.1, c.y - 0.55, 0), 0, shirt_rgb=GREEN27, fc=CREEPY)
    p0 = v["root"].location.copy()
    def climb(ch):
        k = ease(min(1, FRAME / 24))
        ch["root"].location = p0 + Vector((0, 0.35 * k, 0.12 * k))
        aim_local(ch, "mixamorig:RightUpLeg", (0.1, -0.2 - 0.8 * k, -1 + 0.85 * k)); aim_local(ch, "mixamorig:RightLeg", (0.1, 0.2, -1))
        aim_local(ch, "mixamorig:LeftArm", (0.3, -0.5, -0.6)); bpy.context.view_layer.update()
    keep(v, climb)
    camera((1.6, -1.4, 1.3), (c.x, c.y - 0.3, 0.9), lens=26, dof=2.4, fstop=4)
    render(OUT)


def shot_o14():
    """'e chora...': top-down into the crib, Valdir curled on the mattress, bawling."""
    c = nursery()
    v = person("valdir", "Idle", 30, (c.x + 0.85, c.y, 0.62), rot=(-math.pi / 2, 0, math.pi / 2), shirt_rgb=GREEN27, fc=CRY)
    h = head(v); camera(h + Vector((0, -0.1, 1.5)), h + Vector((0, 0, 0)), lens=28, dof=1.5, fstop=4)
    render(OUT)


def shot_o15():
    """'até te ninarem...': Bruna and Jefferson in the lit doorway, sleepy, staring."""
    nursery(door_open=1.0, doorway_light=True)
    person("bruna", "Idle", 30, (2.2, -1.0, 0), math.pi / 2, shirt_rgb=PINK27, fc=SHOCK)
    person("jefferson", "Idle", 30, (2.3, -0.5, 0), math.pi / 2, shirt_rgb=(0.9, 0.9, 0.88), fc=SHOCK)
    camera((0.0, 0.6, 1.2), (2.2, -0.8, 1.3), lens=26, dof=2.5, fstop=4)
    render(OUT)


def shot_o16():
    """'porque': parents rock the crib; Valdir asleep inside, sucking his thumb. Hard cut at the end (loop)."""
    c = nursery()
    v = person("valdir", "Idle", 30, (c.x + 0.85, c.y, 0.62), rot=(-math.pi / 2, 0, math.pi / 2), shirt_rgb=GREEN27, fc={"eyeBlinkLeft": 1, "eyeBlinkRight": 1, "mouthPucker": 0.8})
    person("bruna", "Idle", 30, (c.x - 0.4, c.y - 0.75, 0), math.pi, shirt_rgb=PINK27)
    person("jefferson", "Idle", 30, (c.x + 0.4, c.y - 0.75, 0), math.pi, shirt_rgb=(0.9, 0.9, 0.88))
    rock = [o for o in bpy.data.objects if o.name.split(".")[0] in ("cribmat", "rail", "endp", "slat")] + [v["root"]]
    base = {o.name: o.location.copy() for o in rock}
    def upd(f, u):
        dy = 0.07 * math.sin(2 * math.pi * 0.9 * f / 30)
        for o in rock: o.location = base[o.name] + Vector((0, dy, 0))
    globals()["UPDATE"] = upd
    camera((1.35, -0.9, 2.2), (c.x - 0.3, c.y, 0.55), lens=26, dof=2.6, fstop=5)
    render(OUT)
