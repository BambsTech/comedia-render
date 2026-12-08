# EP22 "faixa": exact scene-by-scene copy of animate_cloud DgTx3wIhz0B (trip on the crosswalk). exec'd by shot.py after ep21.py.
# Shots shot_y01..y12. Cuts: 0 2.13 4.2 8.1 10.6 13.73 14.73 16.53 21.23 23.63 25.67 26.47 | 28.65
# World: road along Y (x -4..4), crosswalk at y=0 across it, sidewalks at |x|>4, houses at |x|~13.
CARCOL = [(0.2, 0.55, 0.75), (0.35, 0.45, 0.3), (0.95, 0.8, 0.15), (0.75, 0.75, 0.78), (0.8, 0.1, 0.12)]


def street22(night_mode=False, crosswalk=True):
    if night_mode:
        night(-0.1, (2.5, 7, 0.35))
        sky_backdrop(world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.15), top=(0.02, 0.03, 0.2), horizon=(0.15, 0.2, 0.55), strength=1.0)
    else:
        bright(-1.45)
    plane("road", (8, 140), (0, 30, 0), mat=flat_mat("asph22", (0.2, 0.2, 0.22) if not night_mode else (0.1, 0.1, 0.12), 0.85))
    lm = flat_mat("lane22", (0.95, 0.95, 0.92), 0.6)
    for k in range(-8, 30): box("dash", (0.12, 1.6, 0.01), (0, k * 4 + 2.5, 0.006), lm)
    if crosswalk:
        for k in range(8): box("zebra", (0.55, 3.0, 0.012), (-3.5 + k * 1.0, 0, 0.007), lm)
    side = flat_mat("side22", (0.72, 0.7, 0.68) if not night_mode else (0.35, 0.34, 0.38), 0.8)
    grass = flat_mat("grass22", (0.25, 0.55, 0.2) if not night_mode else (0.06, 0.14, 0.08), 0.9)
    for sx in (-1, 1):
        box("curb", (2.0, 140, 0.15), (sx * 5.0, 30, 0.075), side)
        plane("lawn", (14, 140), (sx * 13, 30, 0.01), mat=grass)
        soft_box("hedge", (0.6, 140, 0.8), (sx * 6.4, 30, 0.4), flat_mat("hedge22", (0.12, 0.35, 0.1) if not night_mode else (0.04, 0.1, 0.04), 0.9), 0.1, 1)
        for i in range(5):
            tint = [(0.7, 0.85, 1.0), (1.0, 0.92, 0.8), (0.75, 0.75, 0.95), (0.85, 1.0, 0.85)][(i + (sx > 0)) % 4]
            if night_mode: tint = tuple(c * 0.45 for c in tint)
            house(sx * 13.5, -14 + i * 12, rot=(-math.pi / 2 if sx > 0 else math.pi / 2), siding=tex_mat(f"sid22{sx}{i}", "weathered_plank_siding", 0.5, tint=tint))
            model("island_tree_01", (sx * 8.0, -10 + i * 12, 0), i * 0.7, 1.0)
            model("street_lamp_01", (sx * 4.4, -6 + i * 12, 0), math.pi / 2 if sx < 0 else -math.pi / 2, 1.0)
    if night_mode:
        for i in range(4):
            for sx in (-1, 1):
                light("POINT", (sx * 3.6, -6 + i * 12, 4.2), 250, (1.0, 0.8, 0.5))
        light("AREA", (0, -6, 4), 120, (0.5, 0.6, 1.0), target=(0, 2, 0), size=8)


def paint(name, rgb):
    m = flat_mat(name, rgb, 0.18); b = m.node_tree.nodes["Principled BSDF"]
    for k, v in (("Coat Weight", 1.0), ("Coat Roughness", 0.05), ("Metallic", 0.35)):
        try: b.inputs[k].default_value = v
        except Exception: pass
    return m


def car22(x, y, rgb, rot=0.0, name="car"):
    """Sedan: low glossy body, sloped bonnet + boot, glass greenhouse with pillars, rims, lights, bumpers. Front = -Y."""
    root = bpy.data.objects.new(name, None); scn.collection.objects.link(root)
    body = paint(name + "p", rgb); tyre = flat_mat("tyre22", (0.02, 0.02, 0.02), 0.85)
    rim = flat_mat("rim22", (0.75, 0.76, 0.78), 0.25); trim = flat_mat("trim22", (0.04, 0.04, 0.045), 0.4)
    glass = flat_mat("glass22", (0.06, 0.08, 0.1), 0.05)
    head = flat_mat("head22", (1, 0.97, 0.9), 0.1, emit=(1, 0.95, 0.85), strength=4)
    tail = flat_mat("tail22", (0.8, 0.02, 0.02), 0.2, emit=(1, 0.05, 0.02), strength=3)
    P = [soft_box(name + "low", (1.8, 4.3, 0.5), (0, 0, 0.55), body, 0.18, 2),
         soft_box(name + "bonnet", (1.74, 1.3, 0.16), (0, -1.45, 0.82), body, 0.08, 2),
         soft_box(name + "boot", (1.74, 0.9, 0.18), (0, 1.65, 0.83), body, 0.08, 2),
         soft_box(name + "glass", (1.6, 2.05, 0.52), (0, 0.15, 1.08), glass, 0.2, 2),
         soft_box(name + "roof", (1.5, 1.35, 0.07), (0, 0.2, 1.36), body, 0.03, 2),
         soft_box(name + "fbump", (1.84, 0.18, 0.2), (0, -2.15, 0.42), trim, 0.06, 1),
         soft_box(name + "rbump", (1.84, 0.18, 0.2), (0, 2.15, 0.42), trim, 0.06, 1),
         soft_box(name + "grille", (0.9, 0.05, 0.14), (0, -2.16, 0.62), trim, 0.03, 1),
         soft_box(name + "plate", (0.5, 0.03, 0.12), (0, 2.25, 0.5), flat_mat("plate22", (0.95, 0.95, 0.9), 0.4), 0.01, 0)]
    for sx in (-1, 1):
        P.append(soft_box(name + "pil", (0.06, 0.06, 0.5), (sx * 0.78, -0.82, 1.1), body, 0.02, 0))
        P.append(soft_box(name + "hl", (0.38, 0.05, 0.12), (sx * 0.62, -2.17, 0.7), head, 0.03, 1))
        P.append(soft_box(name + "tl", (0.36, 0.05, 0.12), (sx * 0.62, 2.17, 0.7), tail, 0.03, 1))
        P.append(soft_box(name + "mir", (0.18, 0.08, 0.1), (sx * 0.98, -0.7, 0.98), body, 0.03, 1))
        for wy in (-1.35, 1.35):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.34, depth=0.24, vertices=32, location=(sx * 0.86, wy, 0.34), rotation=(0, math.pi / 2, 0))
            w = bpy.context.object; w.data.materials.append(tyre); bpy.ops.object.shade_smooth(); P.append(w)
            bpy.ops.mesh.primitive_cylinder_add(radius=0.21, depth=0.03, vertices=24, location=(sx * 0.985, wy, 0.34), rotation=(0, math.pi / 2, 0))
            r = bpy.context.object; r.data.materials.append(rim); P.append(r)
    for o in P: o.parent = root
    root.location = (x, y, 0); root.rotation_euler.z = rot
    return root


def ground(c, sole=0.045):
    """Pin the lower foot to the road every frame (Mixamo clips float above the zebra)."""
    r = c["root"]; r.location.z = 0.0; bpy.context.view_layer.update()
    z = min(bone_world(c, f"mixamorig:{s}ToeBase").z for s in ("Left", "Right"))
    r.location.z = sole - z


def queue(lane_x=-2.0, ys=(4.0, 9.5, 15.0), rot=0.0, k0=0):
    return [car22(lane_x, y, CARCOL[(k0 + i) % len(CARCOL)], rot, f"q{k0}{i}") for i, y in enumerate(ys)]


def laugh(c, amp=1.0):
    t = FRAME / 30
    face(c, dict(MEGA, jawOpen=0.3 + 0.12 * abs(math.sin(2 * math.pi * 3.2 * t)) * amp))
    head_yaw(c, 6 * math.sin(2 * math.pi * 1.1 * t) * amp, -10 - 6 * abs(math.sin(2 * math.pi * 3.2 * t)) * amp)
    rot_bone(c, "mixamorig:Spine1", (1, 0, 0), 5 * abs(math.sin(2 * math.pi * 3.2 * t)) * amp)


def in_car(cx=-2.0, cy=4.0):
    """Driver's seat of the first queued car (facing -Y): open cabin so the camera can sit inside / in front."""
    seat = flat_mat("cseat22", (0.12, 0.12, 0.14), 0.7)
    box("fseat", (0.5, 0.5, 0.12), (cx - 0.38, cy + 0.1, 0.5), seat); box("fback", (0.5, 0.1, 0.75), (cx - 0.38, cy + 0.4, 0.88), seat)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.17, minor_radius=0.022, location=(cx - 0.38, cy - 0.28, 0.92), rotation=(math.radians(60), 0, 0))
    bpy.context.object.data.materials.append(seat)
    j = person("jefferson", "SittingChair", 30, (cx - 0.38, cy + 0.1, 0), 0, down=False, fc=MEGA)
    sit_at(j, (cx - 0.38, cy + 0.12, 0.56))
    keep(j, lambda c: (hand_to(c, "Left", Vector((cx - 0.24, cy - 0.3, 0.95))), hand_to(c, "Right", Vector((cx - 0.52, cy - 0.3, 0.95))), laugh(c)))
    return j


def cabin_car(cx, cy, rgb):
    """A car with no roof/cab glass on the driver side, so we can film Jefferson through the 'windscreen'."""
    body = paint("mycar22", rgb)
    box("cfloor", (1.75, 4.0, 0.5), (cx, cy, 0.4), body)
    for sx in (-1, 1): box("cdoor", (0.08, 2.0, 0.45), (cx + sx * 0.84, cy + 0.2, 0.85), body)
    box("chood", (1.75, 1.2, 0.2), (cx, cy - 1.4, 0.72), body)
    box("roof", (1.75, 1.6, 0.06), (cx, cy + 0.4, 1.62), body)
    for sx in (-1, 1): box("pillar", (0.06, 0.06, 0.8), (cx + sx * 0.84, cy - 0.45, 1.22), body)
    box("frame", (1.75, 0.06, 0.08), (cx, cy - 0.45, 1.6), body)
    box("dash", (1.6, 0.4, 0.25), (cx, cy - 0.55, 0.85), flat_mat("dash22", (0.08, 0.08, 0.09), 0.6))


def crossed(c):
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(c, f"mixamorig:{side}Arm", (sx * 0.25, -0.45, -0.85))
        aim_local(c, f"mixamorig:{side}ForeArm", (-sx * 1.0, -0.25, 0.12 if side == "Left" else 0.02))
        aim_local(c, f"mixamorig:{side}Hand", (-sx * 1.0, 0.0, 0.0))


def glow_ramp(ch, f0, f1, top=70):
    """Eyes start normal and light up between f0 and f1."""
    m = flat_mat("glow22", (1, 1, 1), emit=(1, 1, 1), strength=0)
    for o in ch["meshes"]:
        if "high-poly" in o.name: o.data.materials.clear(); o.data.materials.append(m)
    p = m.node_tree.nodes["Principled BSDF"]
    def upd(f, u): p.inputs["Emission Strength"].default_value = top * max(0.0, min(1.0, (f - f0) / max(1, f1 - f0)))
    if not NFR: upd(f1, 1)
    return upd


def traffic_light(x, y, h=4.6):
    pole = flat_mat("tlpole", (0.12, 0.12, 0.13), 0.4)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=h, location=(x, y, h / 2)); bpy.context.object.data.materials.append(pole)
    box("tlarm", (3.0, 0.1, 0.1), (x - 1.5, y, h), pole)
    box("tlbox", (0.36, 0.3, 0.95), (x - 2.6, y, h - 0.45), flat_mat("tlb", (0.85, 0.6, 0.1), 0.5))
    red = flat_mat("tlred", (1, 0.1, 0.05), 0.3, emit=(1, 0.1, 0.05), strength=0)
    grn = flat_mat("tlgrn", (0.1, 1, 0.3), 0.3, emit=(0.1, 1, 0.3), strength=0)
    for z, m in ((h - 0.2, red), (h - 0.72, grn)):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=0.05, location=(x - 2.6, y - 0.16, z), rotation=(math.pi / 2, 0, 0))
        bpy.context.object.data.materials.append(m)
    card("elm", f"{T22}/rua.png", 0.9, (x - 1.2, y - 0.07, h + 0.25), (math.pi / 2, 0, 0), emit=0.3)
    R, G = red.node_tree.nodes["Principled BSDF"], grn.node_tree.nodes["Principled BSDF"]
    def set_(f):
        # ref: red, green ~0.9 s, red ~1.6 s, green ~3.2 s
        g = (27 <= f < 48) or f >= 96
        R.inputs["Emission Strength"].default_value = 0 if g else 25
        G.inputs["Emission Strength"].default_value = 25 if g else 0
    set_(0)
    return set_


T22 = ROOT + "/ep22_faixa/tex"


# ---------------- DAY ----------------
def shot_y01():
    """FRAME 0: 'Se você tropeça no meio da faixa': Valdir crossing at camera on the zebra, trips, arm flies up, recovers; cars queued behind."""
    street22(); queue(-2.0, (3.6, 9.0, 14.5)); queue(2.0, (-3.6, -9.0), math.pi, 3)
    v = clip("valdir", "SlipRegain", 10, (0.2, 0.3, 0), 0, fc=dict(DEADPAN, eyeWideLeft=0.8, eyeWideRight=0.8, jawOpen=0.1))
    keep(v, ground)
    camera((0.3, -3.4, 1.15), (0.2, 0.5, 1.05), lens=35, dof=3.7, fstop=8)
    globals()["PUSH"] = 0.03
    render(OUT)


def windscreen(dist=-2.1, lens=35):
    street22(); queue(-2.0, (9.5, 15.0), 0.0, 1)
    cabin_car(-2.0, 4.0, CARCOL[0])
    j = in_car(-2.0, 4.0)
    light("AREA", (-2.2, 1.6, 1.8), 120, (1, 0.98, 0.95), target=(-2.38, 4.1, 1.2), size=2)
    return j


def shot_y02():
    """'na frente de todos os carros,': through the windscreen, Jefferson at the wheel cracking up."""
    windscreen()
    camera((-2.38, 2.45, 1.32), (-2.38, 4.2, 1.18), lens=30, dof=1.8, fstop=4)
    globals()["PUSH"] = 0.04
    render(OUT)


def shot_y03():
    """'a maioria dá uma corridinha, como se fosse de propósito. / Erro.': side-on, Valdir jogs off across the zebra like he meant it; queue behind."""
    street22(); queue(-2.0, (3.6, 9.0, 14.5)); queue(2.0, (-8.0, -13.5), math.pi, 3)
    v = clip("valdir", "Jogging", 4, (1.6, 0.0, 0), math.radians(-90), rate=0.8, fc=DEADPAN)
    x0 = v["root"].location.copy()
    keep(v, ground)
    globals()["UPDATE"] = lambda f, u: setattr(v["root"].location, "x", x0.x - 0.55 * f / 30)
    camera((1.6, -4.4, 1.2), (1.6, 0.5, 1.05), lens=32, dof=4.6, fstop=8); cam_track((-0.55, 0, 0))
    globals()["PUSH"] = 0.0
    render(OUT)


def shot_y04():
    """'Veja bem: o primeiro motorista riu.': over Jefferson's shoulder in the car, pointing and laughing at Valdir out on the crossing."""
    j = windscreen()
    keep(j, lambda c: point_at(c, Vector((0.0, -1.0, 1.4)), "Right") if FRAME % 60 < 40 else None)
    v = clip("valdir", "Jogging", 20, (0.4, -0.3, 0), math.radians(-90), rate=0.6, fc=DEADPAN)
    keep(v, ground)
    camera((-2.05, 5.0, 1.45), (-1.2, 0.0, 1.0), lens=24, dof=1.0, fstop=4)
    globals()["PUSH"] = 0.0
    render(OUT)


def shot_y05():
    """'São três passos. / Primeiro, volte.': low on the road, Valdir walks back toward camera along the lane, houses + trees."""
    street22(crosswalk=True)
    walker("valdir", 6, (1.2, 2.8, 0), 0, fc=DEADPAN)
    camera((1.5, -1.6, 0.55), (1.2, 3.0, 1.2), lens=26, dof=3.6, fstop=8); cam_track((0, -0.9, 0))
    globals()["PUSH"] = 0.0
    render(OUT)


def shot_y06():
    """'Tropece de novo.': in front of the first car on the zebra, Valdir trips and slams face-down onto the hood."""
    street22(); queue(-2.0, (9.0, 14.5))
    car22(-2.0, 3.0, CARCOL[0], 0.0, "hero")
    v = person("valdir", "Idle", 30, (-2.0, 0.55, 0), math.pi, fc=dict(STARE, jawOpen=0.2))
    piv = v["root"].location.copy()
    def fall(c):
        a = 72 * ramp(4, 12) ** 2
        c["root"].rotation_euler = (math.radians(-a), 0, math.pi)
        c["root"].location = piv
        for side, sx in (("Left", 1), ("Right", -1)):
            aim_local(c, f"mixamorig:{side}Arm", (sx * 0.4, -0.6, 0.6)); aim_local(c, f"mixamorig:{side}ForeArm", (sx * 0.3, -1, 0.3))
    keep(v, fall)
    camera((-2.0, -2.6, 1.0), (-2.0, 1.3, 0.9), lens=30, dof=3.0, fstop=8)
    globals()["PUSH"] = 0.0
    render(OUT)


def shot_y07():
    """'Olhe nos olhos.': extreme close-up, Valdir dead-eyed straight into the lens."""
    street22()
    v = person("valdir", "Idle", 30, (0, 0, 0), 0, fc=dict(STARE, eyeWideLeft=0.9, eyeWideRight=0.9, jawOpen=0.0, mouthPressLeft=0.4, mouthPressRight=0.4))
    globals()["LIFE"] = False
    h = head(v)
    camera(h + Vector((0, -0.62, -0.05)), h + Vector((0, 0, -0.08)), lens=50, dof=0.6, fstop=2.8)
    light("AREA", h + Vector((0, -1.2, 0.3)), 40, (1, 0.98, 0.95), target=h, size=1.5)
    globals()["PUSH"] = 0.1
    render(OUT)


def shot_y08():
    """'Segundo, não atravesse. Fique na rua. Deixe o sinal mudar.': Valdir planted mid-road, arms crossed; the light flips red/green; day turns to sunset; eyes light up."""
    street22(crosswalk=True)
    tl = traffic_light(3.6, -1.0)
    v = person("valdir", "Idle", 30, (0.0, 1.2, 0), 0, fc=DEADPAN); keep(v, crossed)
    gl = glow_ramp(v, 100, 112)
    sun = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"][0]
    bg = None
    for n in bpy.data.worlds["W"].node_tree.nodes:
        if n.type == "VALTORGB": bg = n
    def upd(f, u):
        tl(f); gl(f, u)
        s = max(0.0, min(1.0, (f - 40) / 90))
        sun.data.color = (1.0, 0.96 - 0.35 * s, 0.9 - 0.55 * s); sun.data.energy = 4.0 - 2.4 * s
        if bg:
            bg.color_ramp.elements[0].color = (0.75 + 0.25 * s, 0.86 - 0.2 * s, 1.0 - 0.25 * s, 1)
            bg.color_ramp.elements[1].color = (0.18 + 0.5 * s, 0.42 - 0.02 * s, 0.95 - 0.2 * s, 1)
    globals()["UPDATE"] = upd
    camera((0.0, -6.5, 1.0), (0.0, 1.2, 2.3), lens=26, dof=7.7, fstop=8)
    globals()["PUSH"] = 0.22
    render(OUT)


# ---------------- NIGHT ----------------
def shot_y09():
    """'Terceiro, siga ele até em casa.': night street, Jefferson's car pulls away (tail lights), Valdir strides after it, eyes glowing."""
    street22(night_mode=True, crosswalk=False)
    c = car22(-1.6, 8.0, CARCOL[0], math.pi, "jcar")
    tm = flat_mat("tail", (1, 0.05, 0.05), 0.3, emit=(1, 0.05, 0.02), strength=30)
    for sx in (-0.6, 0.6):
        t = box("tail", (0.3, 0.05, 0.12), (sx, -2.2, 0.7), tm); t.parent = c
    light("POINT", (-1.6, 10.2, 0.6), 30, (1, 0.1, 0.05))
    c0 = c.location.copy()
    v = walker("valdir", 8, (0.6, 4.0, 0), math.pi, fc=DEADPAN); glow_eyes(v, 70)
    globals()["UPDATE"] = lambda f, u: setattr(c, "location", c0 + Vector((0, 2.2 * f / 30, 0)))
    camera((1.0, 0.4, 1.4), (0.2, 7.0, 1.2), lens=28, dof=3.7, fstop=5.6); cam_track((0, 0.9, 0))
    globals()["PUSH"] = 0.0
    render(OUT)


def driveway():
    street22(night_mode=True, crosswalk=False)
    plane("drive", (3.6, 9), (8.6, 4.0, 0.02), mat=flat_mat("drivem", (0.7, 0.68, 0.66), 0.8))
    c = car22(8.6, 6.2, CARCOL[0], 0.0, "jcar")
    for sx in (-0.55, 0.55):
        h = box("head", (0.32, 0.05, 0.14), (8.6 + sx, 4.18, 0.62), flat_mat("headl", (1, 1, 0.95), 0.2, emit=(1, 1, 0.9), strength=40))
    light("SPOT", (8.6, 3.9, 0.7), 900, (1, 0.97, 0.9), target=(8.6, -6, 0.5), spot=70)
    return c


def shot_y10():
    """'Deite na garagem dele.': night driveway, Jefferson walks away from his car toward camera; Valdir behind, glowing eyes."""
    driveway()
    walker("jefferson", 10, (8.2, 3.6, 0), 0, fc=DEADPAN)
    v = walker("valdir", 22, (9.3, 5.6, 0), 0, fc=DEADPAN); glow_eyes(v, 70)
    camera((8.5, -1.2, 1.25), (8.7, 4.6, 1.2), lens=32, dof=4.6, fstop=5.6); cam_track((0, -0.9, 0))
    globals()["PUSH"] = 0.0
    render(OUT)


def lying(x, y):
    v = load_char("valdir")
    place(v, (x, y, 0.12), rot=(-math.pi / 2, 0, 0))
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_bone(v, f"mixamorig:{side}Arm", (sx * 0.12, -1, -0.05))
        aim_bone(v, f"mixamorig:{side}ForeArm", (sx * 0.02, -1, -0.1))
    shirt(v, WHITE); face(v, dict(STARE, eyeWideLeft=0.8, eyeWideRight=0.8))
    glow_eyes(v, 70)
    return v


def shot_y11():
    """'Espere.': top-down, Valdir flat on his back on the driveway behind the car's back bumper."""
    driveway()
    v = lying(8.6, 8.5)
    camera((8.6, 9.6, 3.2), (8.6, 9.55, 0.0), lens=28, dof=3.1, fstop=5.6)
    light("AREA", (8.6, 9.6, 3.0), 60, (0.8, 0.85, 1.0), target=(8.6, 9.6, 0), size=2)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_y12():
    """'Uma hora ele tem que dar ré, porque…': low behind the car, reverse lights flick on over Valdir lying there."""
    c = driveway()
    rv = flat_mat("rev", (1, 1, 1), 0.2, emit=(1, 1, 1), strength=0)
    tl = flat_mat("tail12", (1, 0.05, 0.05), 0.3, emit=(1, 0.05, 0.02), strength=25)
    for sx in (-0.6, 0.6):
        box("tail", (0.3, 0.05, 0.12), (8.6 + sx, 8.4, 0.7), tl); box("rev", (0.18, 0.05, 0.1), (8.6 + sx * 0.3, 8.4, 0.5), rv)
    rl = light("SPOT", (8.6, 8.5, 0.5), 0, (1, 1, 1), target=(8.6, 12, 0), spot=80)
    v = lying(8.6, 8.45)
    P = rv.node_tree.nodes["Principled BSDF"]
    def upd(f, u):
        on = 1.0 if f >= 8 else 0.0
        P.inputs["Emission Strength"].default_value = 40 * on; rl.data.energy = 600 * on
    globals()["UPDATE"] = upd
    if not NFR: upd(20, 1)
    camera((8.85, 11.6, 0.35), (8.6, 8.4, 0.75), lens=24, dof=2.8, fstop=4)
    globals()["PUSH"] = 0.06
    render(OUT)
