# EP24 "blitz": pulled over at a blitz with no driving licence. Gesture through every step: the pocket-pat.
# exec'd by shot.py after ep23.py. Shots shot_x01..x13. Reuses EP22's night street, car22, cabin_car.
T24 = ROOT + "/ep24_blitz/tex"
CX, CYC = -2.0, 4.0                     # Valdir's car (faces -Y); driver seat at x = CX - 0.38
OFF = (-3.25, 4.05)                     # officer stands at the driver's window, facing +X
NAVY = (0.08, 0.12, 0.3)
NIGHT_SHIRTS = [(0.95, 0.95, 0.95), (0.85, 0.12, 0.12), (0.1, 0.45, 0.85), (0.1, 0.62, 0.3)]


def police_cap(c):
    capm = flat_mat("pcap", NAVY, 0.5); visor = flat_mat("pvisor", (0.02, 0.02, 0.02), 0.2)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.115, depth=0.08, location=(0, 0, 0)); cp = bpy.context.object; cp.data.materials.append(capm)
    vz = box("visor", (0.2, 0.1, 0.012), (0, 0, 0), visor)
    badge = box("badge", (0.04, 0.01, 0.04), (0, 0, 0), flat_mat("gold", (0.9, 0.7, 0.2), 0.3))
    def fn(ch):
        bpy.context.view_layer.update(); q = ch["root"].matrix_world.to_quaternion(); h = head(ch)
        cp.location = h + Vector((0, 0, 0.07)); cp.rotation_euler = ch["root"].matrix_world.to_euler()
        vz.location = h + q @ Vector((0, -0.12, 0.04)); vz.rotation_euler = cp.rotation_euler
        badge.location = h + q @ Vector((0, -0.116, 0.08)); badge.rotation_euler = cp.rotation_euler
    keep(c, fn)


def officer(loc=OFF, rot_z=math.radians(90), fc=None, hand_out=True, anim="Idle"):
    """Seu Jorge as the sargento: navy uniform, cap, flat stare, hand out for the documents."""
    o = clip("seu_jorge", anim, 30, (loc[0], loc[1], 0), rot_z, rate=0.4, fc=fc or dict(DEADPAN, browDownLeft=0.6, browDownRight=0.6))
    shirt(o, NAVY); police_cap(o)
    if hand_out:
        keep(o, lambda c: (aim_local(c, "mixamorig:RightArm", (-0.15, -0.85, -0.35)), aim_local(c, "mixamorig:RightForeArm", (-0.05, -1, 0.15)),
                           aim_local(c, "mixamorig:RightHand", (0, -1, 0.2))))
    return o


def cones(x=-3.9, ys=(-2, 1, 4, 7, 10)):
    org = flat_mat("cone", (1, 0.35, 0.02), 0.5); wht = flat_mat("conew", (0.97, 0.97, 0.97), 0.4, emit=(1, 1, 1), strength=0.6)
    for y in ys:
        bpy.ops.mesh.primitive_cone_add(radius1=0.18, radius2=0.03, depth=0.7, location=(x, y, 0.35)); bpy.context.object.data.materials.append(org)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=0.08, location=(x, y, 0.42)); bpy.context.object.data.materials.append(wht)


def police_car(x=-5.6, y=0.5, rot=math.radians(15)):
    """Black-and-white car with a light bar; returns per-frame flasher."""
    c = car22(x, y, (0.95, 0.95, 0.95), rot, "pcar")
    red = flat_mat("pred", (1, 0.05, 0.05), 0.3, emit=(1, 0.05, 0.05), strength=0)
    blue = flat_mat("pblue", (0.05, 0.2, 1), 0.3, emit=(0.05, 0.25, 1), strength=0)
    r = box("bar_r", (0.5, 0.22, 0.12), (0, 0, 0), red); r.parent = c; r.location = (-0.3, 0.2, 1.48)
    b = box("bar_b", (0.5, 0.22, 0.12), (0, 0, 0), blue); b.parent = c; b.location = (0.3, 0.2, 1.48)
    lr = light("POINT", (x - 0.3, y, 1.9), 0, (1, 0.05, 0.05)); lb = light("POINT", (x + 0.3, y, 1.9), 0, (0.1, 0.3, 1))
    def flash(f, u=None):
        on = (f // 6) % 2 == 0
        red.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 40 if on else 0.5
        blue.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.5 if on else 40
        _set_energy(lr, 900 if on else 0); _set_energy(lb, 0 if on else 900)
    return flash


def _set_energy(l, e):
    (l.data if hasattr(l, "data") else l).energy = e


def blitz_sign():
    card("blitzsign", f"{T24}/blitz.png", 1.3, (-4.6, 6.0, 1.3), (math.pi / 2, 0, math.radians(90)))
    box("signpole", (0.06, 0.06, 1.3), (-4.6, 6.0, 0.6), flat_mat("pole24", (0.3, 0.3, 0.3), 0.4))


def pat(c, speed=1.0, f0=0, side="Right"):
    """The pocket-pat: chest-left, chest-right, trouser, chest-left… hand flat, slow and deliberate."""
    bpy.context.view_layer.update()
    q = c["root"].matrix_world.to_quaternion(); sp = bone_world(c, "mixamorig:Spine2"); hp = bone_world(c, "mixamorig:Hips")
    pts = [sp + q @ Vector((0.09, -0.13, -0.02)), sp + q @ Vector((-0.09, -0.13, -0.02)),
           hp + q @ Vector((-0.17, -0.12, -0.1)), sp + q @ Vector((0.09, -0.13, -0.02))]
    t = max(0.0, (FRAME - f0) * speed / 10.0); k = int(t) % 4; u = t - int(t)
    a, b = pts[k], pts[(k + 1) % 4]
    p = a.lerp(b, min(1, u * 1.6)) + q @ Vector((0, -0.035 * (1 - abs(math.cos(math.pi * u))), 0))   # pat: lift-and-land
    hand_to(c, side, p, tuple(q @ Vector((0, 1, 0.3))))


def valdir_driver(rgb=None, fc=None, patting=True, speed=1.0, look=0.0):
    """Valdir at the wheel of the open cabin car: left hand on the wheel, right hand patting pockets, head turned to the officer."""
    seat = flat_mat("cseat24", (0.12, 0.12, 0.14), 0.7)
    box("fseat", (0.5, 0.5, 0.12), (CX - 0.38, CYC + 0.1, 0.5), seat); box("fback", (0.5, 0.1, 0.75), (CX - 0.38, CYC + 0.4, 0.88), seat)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.17, minor_radius=0.022, location=(CX - 0.38, CYC - 0.28, 0.92), rotation=(math.radians(60), 0, 0))
    bpy.context.object.data.materials.append(seat)
    v = person("valdir", "SittingChair", 30, (CX - 0.38, CYC + 0.1, 0), 0, down=False, fc=fc or DEADPAN, shirt_rgb=rgb)
    sit_at(v, (CX - 0.38, CYC + 0.12, 0.56))
    def fn(c):
        hand_to(c, "Left", Vector((CX - 0.3, CYC - 0.3, 0.95)))
        if patting: pat(c, speed)
        else: hand_to(c, "Right", Vector((CX - 0.46, CYC - 0.3, 0.95)))
        head_yaw(c, look)
    keep(v, fn)
    return v


def blitz_scene(shirt_rgb=None, fc=None, patting=True, speed=1.0, look=-55, officer_fc=None):
    street22(night_mode=True, crosswalk=False)
    cabin_car(CX, CYC, (0.12, 0.16, 0.28))
    v = valdir_driver(shirt_rgb, fc, patting, speed, look)
    o = officer(fc=officer_fc)
    cones(); blitz_sign()
    fl = police_car()
    light("SPOT", (-3.8, 2.6, 2.4), 300, (1, 0.95, 0.85), target=(CX - 0.38, CYC + 0.1, 1.2), size=0.3, spot=math.radians(30))  # torch
    light("AREA", (CX - 0.9, CYC - 1.3, 1.7), 35, (1, 0.85, 0.65), target=(CX - 0.38, CYC + 0.1, 1.2), size=0.6)   # street-lamp key on faces
    light("AREA", (OFF[0] + 0.6, OFF[1] - 1.2, 2.2), 70, (0.8, 0.85, 1.0), target=(OFF[0], OFF[1], 1.6), size=1.0)
    globals()["EXPO"] = EXPO + 0.55
    globals()["UPDATE"] = fl
    return v, o


# ---------------- shots ----------------
def shot_x01():
    """FRAME 0: from the passenger seat: Valdir already patting his pockets, eyes locked on the officer leaning in, lights flashing behind."""
    blitz_scene(look=-35, speed=1.2)
    camera((CX - 1.15, CYC - 1.55, 1.32), (CX - 0.75, CYC + 0.1, 1.25), lens=26, dof=1.75, fstop=4)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_x02():
    """'a maioria abre o porta-luvas e finge procurar': glovebox flies open, papers spill, Valdir rummaging."""
    v, o = blitz_scene(patting=False, look=30)
    box("glovebox", (0.5, 0.05, 0.25), (CX + 0.38, CYC - 0.5, 0.8), flat_mat("gbox", (0.06, 0.06, 0.07), 0.6))
    papers = []
    pm = flat_mat("paper24", (0.96, 0.95, 0.9), 0.8)
    for k in range(9): papers.append(box(f"pp{k}", (0.15, 0.002, 0.2), (CX + 0.38, CYC - 0.55, 0.8), pm))
    keep(v, lambda c: hand_to(c, "Right", Vector((CX + 0.3 + 0.05 * math.sin(FRAME / 2), CYC - 0.48, 0.82))))
    fl = globals()["UPDATE"]
    def upd(f, u):
        fl(f)
        for k, p in enumerate(papers):
            t = max(0, f - 3 - k * 3) / 30
            p.location = (CX + 0.38 + (k - 4) * 0.08 * t * 3, CYC - 0.55 - 0.9 * t, 0.8 + 1.2 * t - 3.5 * t * t if 0.8 + 1.2 * t - 3.5 * t * t > 0.55 else 0.55)
            p.rotation_euler = (2.5 * t * (k % 3 - 1), 3 * t, k * 0.7 * t)
    globals()["UPDATE"] = upd
    camera((CX + 0.1, CYC - 1.6, 1.25), (CX + 0.1, CYC - 0.3, 0.95), lens=28, dof=1.4, fstop=3.5)
    globals()["PUSH"] = 0.06
    render(OUT)


def shot_x03():
    """'Isso é um erro.': the officer's flat stare through the window, cap low, hand still out."""
    blitz_scene(look=-50)
    camera((CX - 0.5, CYC + 0.02, 1.4), (OFF[0], OFF[1], 1.62), lens=45, dof=0.85, fstop=2.8)
    globals()["LIFE"] = False; globals()["PUSH"] = 0.1
    render(OUT)


def shot_x04():
    """'Veja bem: o guarda já conhece esse porta-luvas.': exterior over the officer's shoulder into the car: he tilts his head, unimpressed."""
    v, o = blitz_scene(look=-50, patting=False)
    keep(o, lambda c: head_yaw(c, -10 * ramp(10, 22), -12 * ramp(10, 22)))
    camera((OFF[0] - 0.9, OFF[1] - 0.9, 1.75), (CX - 0.2, CYC - 0.2, 1.0), lens=32, dof=1.6, fstop=4)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_x05():
    """'São três passos.': wide from the front: car, officer at the window, cones, police lights washing the street."""
    blitz_scene(look=-50)
    camera((0.6, -4.2, 1.6), (CX - 0.8, CYC, 1.0), lens=30, dof=6.5, fstop=8)
    globals()["PUSH"] = 0.04
    render(OUT)


def shot_x06():
    """'Primeiro, apalpe os bolsos. Devagar.': through the windscreen, slow deliberate pats."""
    blitz_scene(look=-50, speed=0.6)
    camera((CX - 0.38, CYC - 1.7, 1.25), (CX - 0.38, CYC + 0.1, 1.05), lens=35, dof=1.8, fstop=3.5)
    globals()["PUSH"] = 0.08
    render(OUT)


def shot_x07():
    """'Olhando nos olhos dele.': extreme close-up on Valdir's dead eyes, side-on, the pat still going below frame."""
    blitz_scene(look=-50, speed=0.6, fc=dict(DEADPAN, eyeWideLeft=0.5, eyeWideRight=0.5))
    camera((CX - 0.95, CYC - 0.75, 1.36), (CX - 0.4, CYC + 0.12, 1.36), lens=70, dof=1.0, fstop=2.0)
    globals()["LIFE"] = False; globals()["PUSH"] = 0.15
    render(OUT)


def shot_x08():
    """'Segundo, passe na mesma blitz todo dia.': the car rolls up to the cones again, officer raises his hand."""
    v, o = blitz_scene(look=-20, patting=False)
    car_objs = [ob for ob in bpy.data.objects if ob.location.x > CX - 1.0 and ob.location.x < CX + 1.0 and abs(ob.location.y - CYC) < 2.3 and ob.parent is None and ob.type != "LIGHT"]
    base = {ob: ob.location.copy() for ob in car_objs}
    fl = globals()["UPDATE"]
    def upd(f, u):
        fl(f); d = 4.0 * (1 - ramp(0, 40)) ** 2
        for ob, p in base.items(): ob.location = p + Vector((0, d, 0))
    globals()["UPDATE"] = upd
    camera((-4.6, -1.5, 1.4), (CX - 0.6, CYC + 1.0, 1.0), lens=30, dof=5.0, fstop=6)
    globals()["PUSH"] = 0.0
    render(OUT)


def _night(k):
    blitz_scene(shirt_rgb=NIGHT_SHIRTS[k], look=-35, speed=1.1)
    camera((CX - 1.15, CYC - 1.55, 1.32), (CX - 0.75, CYC + 0.1, 1.25), lens=26, dof=1.75, fstop=4)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_x09(): _night(1)      # 'Mesma hora.'
def shot_x10(): _night(2)      # 'Mesmo guarda.'
def shot_x11(): _night(3)      # 'Mesmo bolso.'


def shot_x12():
    """'Terceiro, na festa de aposentadoria dele, na hora do discurso, apalpe os bolsos.': party hall, banner, sargento at the mic, Valdir front row patting."""
    global EXPO, VT; EXPO = -0.5; VT = "AgX"
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.3)
    plane("floor", (14, 12), (0, 0, 0), mat=tex_mat("wfloor", "wood_floor", 0.7, tint=(0.55, 0.33, 0.2)))
    box("wall", (14, 0.05, 4.0), (0, 3.0, 2.0), flat_mat("hallw", (0.92, 0.88, 0.78), 0.8))
    plane("ceil", (14, 12), (0, 0, 3.6), rot=(math.pi, 0, 0), mat=flat_mat("hallc", (0.95, 0.93, 0.9), 0.9))
    box("wall_l", (0.05, 12, 4.0), (-4.0, 0, 2.0), flat_mat("hallw", (0.92, 0.88, 0.78), 0.8))
    card("banner", f"{T24}/banner.png", 3.4, (0, 2.95, 2.45), (math.pi / 2, 0, 0))
    gold = flat_mat("ball_g", (1, 0.8, 0.1), 0.3); blu = flat_mat("ball_b", (0.1, 0.3, 0.9), 0.3)
    for i in range(10):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16, location=(-2.6 + i * 0.58, 2.85, 2.95 - 0.12 * (i % 2)))
        bpy.context.object.data.materials.append(gold if i % 2 else blu)
    box("stage", (3.0, 1.4, 0.25), (0, 2.1, 0.125), flat_mat("stage", (0.25, 0.12, 0.06), 0.6))
    box("micstand", (0.03, 0.03, 1.3), (0.35, 1.75, 0.9), flat_mat("mic", (0.05, 0.05, 0.05), 0.3))
    o = clip("seu_jorge", "Idle", 30, (0.0, 2.0, 0.25), 0.0, rate=0.4, fc=dict(SAYS if "SAYS" in globals() else DEADPAN))
    shirt(o, NAVY); police_cap(o)
    keep(o, lambda c: face(c, dict(jawOpen=0.25 * abs(math.sin(FRAME / 3)), browInnerUp=0.5)))
    for n, x in (("bruna", -1.3), ("jefferson", -2.0), ("dona_cida", -2.7)):
        c = clip(n, "Idle", 20 + int(x * 6), (x, 0.2, 0), math.pi, rate=0.4, fc=DEADPAN)
        keep(c, lambda ch: (arms_down_local(ch), head_yaw(ch, -30 * ramp(30, 40))))   # turn to look at Valdir
    v = clip("valdir", "Idle", 30, (-0.55, 0.45, 0), math.pi, rate=0.4, fc=DEADPAN)
    keep(v, lambda c: pat(c, 0.8))
    light("AREA", (0, -1.5, 2.9), 400, (1, 0.93, 0.8), target=(0, 1.5, 1.0), size=5)
    light("SPOT", (0, 0.5, 3.0), 400, (1, 0.95, 0.85), target=(0, 2.0, 1.5), size=0.3, spot=math.radians(25))
    camera((2.9, 0.7, 1.65), (-0.6, 1.5, 1.45), lens=24, dof=3.4, fstop=5)
    globals()["PUSH"] = 0.06
    render(OUT)


def shot_x13():
    """'Uma hora ele vai te ensinar a dirigir, porque…': the sargento in the passenger seat, Valdir at the wheel, car lurching (stall)."""
    street22(night_mode=False, crosswalk=False)
    cabin_car(CX, CYC, CARCOL[0])
    v = valdir_driver(fc=dict(DEADPAN, eyeWideLeft=0.6, eyeWideRight=0.6), patting=False, look=0)
    seat = flat_mat("cseat24", (0.12, 0.12, 0.14), 0.7)
    box("pseat", (0.5, 0.5, 0.12), (CX + 0.38, CYC + 0.1, 0.5), seat); box("pback", (0.5, 0.1, 0.75), (CX + 0.38, CYC + 0.4, 0.88), seat)
    o = person("seu_jorge", "SittingChair", 30, (CX + 0.38, CYC + 0.1, 0), 0, down=False, fc=dict(SHOCK if "SHOCK" in globals() else DEADPAN))
    sit_at(o, (CX + 0.38, CYC + 0.12, 0.56)); shirt(o, NAVY); police_cap(o)
    keep(o, lambda c: (hand_to(c, "Right", Vector((CX + 0.55, CYC - 0.35, 1.05))), hand_to(c, "Left", Vector((CX + 0.0, CYC - 0.4, 0.95))), head_yaw(c, 35 * ramp(30, 40))))
    movers = [ob for ob in bpy.data.objects if ob.parent is None and ob.type != "LIGHT" and abs(ob.location.x - CX) < 1.2 and abs(ob.location.y - CYC) < 2.3]
    base = {ob: ob.location.copy() for ob in movers}
    def upd(f, u):
        j = 0.0
        for t0 in (14, 30, 44):
            if f >= t0: j += 0.12 * math.exp(-(f - t0) / 4) * math.sin((f - t0) * 1.6)
        for ob, p in base.items(): ob.location = p + Vector((0, -j, 0))
    globals()["UPDATE"] = upd
    camera((CX, CYC - 1.75, 1.3), (CX, CYC + 0.1, 1.1), lens=30, dof=1.85, fstop=4)
    globals()["PUSH"] = 0.06
    render(OUT)
