# EP10 "escorregar": copy of DgPEnWzBafT (slip on ice) scene for scene, moved to a Brazilian shopping mall.
# exec'd by shot.py after ep09.py. Shots shot_m01..; in-place Mixamo clips via PLAYERS.
T10 = ROOT + "/ep10_escorregar/tex"


def mall(x_shops=2.6, n=7, people=True):
    """Bright mall corridor along +Y: glossy cream floor, shop fronts both sides with lit signs, ceiling light strips."""
    global EXPO, VT; EXPO = -1.3; VT = "AgX"
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.25)
    fl = flat_mat("mallfloor", (0.86, 0.82, 0.74), 0.12)
    plane("floor", (12, 80), (0, 30, 0), mat=fl)
    # tile grout lines (thin darker strips) so the floor reads as tiles
    gm = flat_mat("grout", (0.62, 0.58, 0.52), 0.4)
    for i in range(-5, 6):
        plane(f"gx{i}", (0.012, 80), (i * 0.6, 30, 0.001), mat=gm)
    for j in range(0, 60):
        plane(f"gy{j}", (12, 0.012), (0, -4 + j * 0.6, 0.001), mat=gm)
    plane("ceil", (12, 80), (0, 30, 4.2), rot=(math.pi, 0, 0), mat=flat_mat("mallceil", (0.92, 0.92, 0.9), 0.8))
    em = flat_mat("strip", (1, 1, 1), 0.5, emit=(1, 0.97, 0.9), strength=3)
    for j in range(10):
        box(f"strip{j}", (1.6, 0.25, 0.04), (0, -2 + j * 4, 4.15), em)
    wall = flat_mat("mallwall", (0.95, 0.93, 0.88), 0.6)
    glass = flat_mat("glass", (0.15, 0.2, 0.25), 0.05, emit=(0.9, 0.85, 0.7), strength=0.35)
    for side in (-1, 1):
        for i in range(n):
            y = -2 + i * 4.0
            k = (i + (0 if side > 0 else 3)) % 6
            box(f"pier{side}{i}", (0.5, 0.5, 4.2), (side * (x_shops + 0.25), y - 2.0, 2.1), wall)
            box(f"glass{side}{i}", (0.06, 3.5, 2.6), (side * (x_shops + 0.3), y, 1.3), glass)
            box(f"fascia{side}{i}", (0.3, 3.5, 1.1), (side * (x_shops + 0.2), y, 3.2), wall)
            c = card(f"sg{side}{i}", f"{T10}/loja{k}.png", 3.0, (side * (x_shops + 0.04), y, 3.2), (0, 0, 0), emit=0.9)
            face_to(c, (0, y, 3.2))
    for j in range(6):
        l = light("AREA", (0, -1 + j * 5, 4.0), 260, (1, 0.96, 0.9), target=(0, -1 + j * 5, 0), size=3); l.data.specular_factor = 0.1
    if people:
        names = [("dona_cida", (0.85, 0.2, 0.25)), ("seu_jorge", (0.2, 0.35, 0.6)), ("bruna", (0.95, 0.8, 0.1))]
        for k, (x, y, r) in enumerate([(1.4, 8.5, 0), (-1.2, 11.0, math.pi), (0.9, 15.0, 0), (-1.5, 18.5, math.pi)]):
            n, rgb = names[k % 3]
            walker(n, 5 + 9 * k, (x, y, 0), r, rgb=rgb)


def puddle(loc=(0, 0.6), sx=1.3, sy=0.9, seed=1):
    """Wet patch: mirror-like water blobs a hair above the floor."""
    import random as _r; R = _r.Random(seed)
    wm = flat_mat("water", (0.55, 0.62, 0.7), 0.02)
    wm.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.3
    for k in range(7):
        bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=1, depth=0.002,
                                            location=(loc[0] + R.uniform(-sx, sx) * 0.45, loc[1] + R.uniform(-sy, sy) * 0.45, 0.003 + k * 0.0002))
        o = bpy.context.object; o.scale = (R.uniform(0.3, 0.6) * sx, R.uniform(0.3, 0.6) * sy, 1)
        o.data.materials.append(wm)


def wet_sign(loc=(0.9, 0.9), rot=-0.5):
    """Yellow A-frame CUIDADO PISO MOLHADO sign; the printed face looks toward -Y before `rot`."""
    ym = flat_mat("ysign", (1.0, 0.75, 0.0), 0.4)
    par = bpy.data.objects.new("wsrig", None); bpy.context.collection.objects.link(par)
    parts = []
    for s_ in (-1, 1):
        o = box(f"aframe{s_}", (0.34, 0.012, 0.64), (0, s_ * 0.065, 0.31), ym); o.rotation_euler = (-s_ * 0.2, 0, 0); parts.append(o)
    c = card("wsface", f"{T10}/piso_molhado.png", 0.3, (0, -0.13, 0.31), (0, 0, 0)); face_to(c, (0, -5, 0.31 + 5 * 0.2)); parts.append(c)
    for o in parts: o.parent = par
    par.location = (loc[0], loc[1], 0); par.rotation_euler = (0, 0, rot)
    return par


def clip(name, anim, f0, loc, rot_z, rate=1.0, fc=None):
    """Character playing a Mixamo clip in place (PLAYERS), no walk cycle."""
    ch = person(name, anim, f0, loc, rot_z, down=False, fc=fc)
    PLAYERS.append((ch, anim, f0, rate))
    return ch


def shot_mtest():
    """Diagnostic: Valdir doing ANIM at frame FR in the mall."""
    mall(people=False); puddle(); wet_sign()
    anim = os.environ.get("ANIM", "SlipRegain"); fr = int(os.environ.get("FR", "10"))
    v = clip("valdir", anim, fr, (0, 0.6, 0), 0, fc=GRIN); print("RANGE", anim, SRC[anim][1:])
    camera((0, -2.6, 1.3), (0, 0.6, 0.95), lens=28)
    render(OUT)


# ---------------- shots (cuts on the original's: 0 1.5 2.37 5.87 8.27 9.53 13.13 16.03 18.7 23.53 | 27.24) ----------------
SLIP_F0 = 9        # SlipStomach: legs fly out from ~f9, wildest at f20-28, on the floor by ~f45


def shot_m01():
    """FRAME 0 HOOK: Valdir big and front-on, mid-slip on the wet floor, legs flying, mega grin; the yellow sign beside him."""
    mall(); puddle((0, 0.9)); wet_sign((0.5, 0.8), 0.1)
    v = clip("valdir", "SlipStomach", SLIP_F0 + 2, (0, 1.2, 0), 0, rate=0.42, fc=MEGA)
    h = head(v)
    light("AREA", (0.3, -0.6, 2.0), 120, (1, 0.95, 0.88), target=h, size=1.2)
    camera((0.05, -0.75, 0.85), (0, 1.2, 1.1), lens=22, dof=1.95, fstop=4)
    render(OUT)


def shot_m02():
    """'na frente de alguém': side-low angle, the flail peaks; Jefferson behind him stops and stares."""
    mall(); puddle((0, 0.9)); wet_sign((-0.7, 1.3), 0.4)
    v = clip("valdir", "SlipStomach", SLIP_F0 + 9, (0, 0.9, 0), 0, rate=0.38, fc=MEGA)
    j = person("jefferson", "Idle", 30, (1.1, 3.4, 0), math.radians(200), fc=DEADPAN)
    camera((-1.9, -0.6, 0.45), (0, 1.1, 0.9), lens=24, dof=2.3, fstop=4)
    render(OUT)


def shot_m03():
    """'a maioria das pessoas transforma numa dancinha. Isso é um erro.': he turns it into SAMBA, front-on, slow push-in."""
    mall(); puddle((0, 0.9)); wet_sign((0.85, 0.7), -0.35)
    v = clip("valdir", "SambaPocoto", 10, (0, 1.0, 0), 0, fc=MEGA)
    j = person("jefferson", "Idle", 30, (1.2, 3.6, 0), math.radians(200), fc=DEADPAN)
    globals()["PUSH"] = 0.45
    camera((0, -1.7, 1.15), (0, 1.0, 1.15), lens=24, dof=2.7, fstop=4)
    render(OUT)


def shot_m04():
    """'Veja bem, o piso sabe o que fez': camera ON the floor by the puddle; Valdir looms, staring down at it, reflection below."""
    mall(people=False); puddle((0, 0.2), 1.6, 1.2)
    v = person("valdir", "Idle", 30, (0, 0.9, 0), 0, fc=DEADPAN)
    keep(v, lambda c: aim_local(c, "mixamorig:Head", (0, -0.75, 1)))
    camera((0.05, -0.95, 0.1), (0, 0.9, 1.3), lens=18, dof=1.9, fstop=4)
    render(OUT)


def shot_m05():
    """'São três passos': Valdir struts at camera, arm locked across his chest (the gag walk)."""
    mall()
    v = walker("valdir", 6, (0.1, 2.2, 0), 0, fc=GRIN); keep(v, strut_lock)
    camera((0.15, -0.7, 0.95), (0.1, 2.5, 1.5), lens=24, dof=2.6, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def shot_m06():
    """'Primeiro, volte. Escorregue de novo. Encare ele.': he walks back to the puddle (away from us), slips again on purpose,
    then stands in a T-pose staring down at the floor."""
    mall(); puddle((0, 3.2)); wet_sign((0.9, 3.0), -0.3)
    v = person("valdir", "Walking", 8, (0, 1.0, 0), math.pi, down=False, fc=GRIN)
    keep(v, lambda c: None)
    p0 = v["root"].location.copy()
    def tpose(c):
        aim_local(c, "mixamorig:LeftArm", (1, 0, 0)); aim_local(c, "mixamorig:RightArm", (-1, 0, 0))
        aim_local(c, "mixamorig:LeftForeArm", (1, 0, 0)); aim_local(c, "mixamorig:RightForeArm", (-1, 0, 0))
        aim_local(c, "mixamorig:Head", (0, -0.7, -1))
    global UPDATE
    def upd(f, u):
        if f < 42:                      # 'volte': walk back to the puddle
            retarget(v, "Walking", 8 + f); v["root"].location = p0 + Vector((0, 0.9 * f / 30, 0))
            walk_arms(v, Vector((0, 1, 0))); strut_lock(v)
        elif f < 75:                    # 'escorregue de novo'
            v["root"].rotation_euler.z = 0
            retarget(v, "SlipStomach", SLIP_F0 + (f - 42) * 0.6)
        else:                           # 'encare ele'
            retarget(v, "Idle", 30); tpose(v)
    UPDATE = upd
    upd(0, 0)
    camera((0.25, -1.4, 1.2), (0, 3.0, 0.9), lens=26, dof=4.2, fstop=5.6)
    render(OUT)


def shot_m07():
    """'Segundo, fique com ele. O dia todo.': top-down, Valdir lying face down on the wet floor, shoppers walking round him."""
    mall(people=False); puddle((0, 0.0), 1.8, 1.4); wet_sign((0.9, 0.6), 0.2)
    v = clip("valdir", "SlipStomach", 60, (0.3, -0.2, 0), 0, rate=0.0, fc=GRIN)
    names = [("dona_cida", (0.85, 0.2, 0.25)), ("seu_jorge", (0.2, 0.35, 0.6)), ("bruna", (0.95, 0.8, 0.1)), ("jefferson", None)]
    for k, (x, y, r) in enumerate([(1.0, -2.2, 0), (-1.1, 2.4, math.pi), (1.3, 1.5, math.pi), (-0.9, -1.6, 0)]):
        n, rgb = names[k]
        walker(n, 4 + 7 * k, (x, y, 0), r, rgb=rgb)
    camera((0.0, -0.05, 3.95), (0.0, 0.0, 0), lens=18, dof=None)
    render(OUT)


def shot_m08():
    """'Durma nele. Sussurre pra ele.': floor-level close-up, his cheek on the wet tiles, glowing eyes, lips moving."""
    mall(people=False); puddle((0, 0.3), 1.8, 1.4)
    v = clip("valdir", "SlipStomach", 60, (0, 0.6, 0), 0, rate=0.0, fc=GRIN)
    glow_eyes(v, 60)
    global UPDATE
    def upd(f, u): face(v, {"jawOpen": 0.05 + 0.12 * abs(math.sin(f * 0.55)), "mouthPucker": 0.4})
    UPDATE = upd
    h = head(v)
    camera(h + Vector((-0.5, 0.05, -0.1)), h + Vector((0, 0, -0.08)), lens=30, dof=0.5, fstop=2.8)
    render(OUT)


def rodo(ch):
    """Squeegee: a stick from her hands down to a rubber bar on the floor in front of her."""
    hm = (bone_world(ch, "mixamorig:LeftHand") + bone_world(ch, "mixamorig:RightHand")) / 2
    q = ch["root"].matrix_world.to_quaternion()
    foot = Vector((ch["root"].location.x, ch["root"].location.y, 0)) + q @ Vector((0, -0.75, 0.03))
    d = hm - foot
    bpy.ops.mesh.primitive_cylinder_add(radius=0.015, depth=d.length, location=(hm + foot) / 2)
    st = bpy.context.object; st.rotation_mode = "QUATERNION"; st.rotation_quaternion = d.to_track_quat("Z", "Y")
    st.data.materials.append(flat_mat("stick", (0.85, 0.2, 0.2), 0.5))
    b = box("rodobar", (0.6, 0.05, 0.06), foot, flat_mat("rubber", (0.05, 0.05, 0.05), 0.6)); b.rotation_euler = (0, 0, ch["root"].rotation_euler.z)
    for o in (st, b):
        mw = o.matrix_world.copy(); o.parent = ch["root"]; o.matrix_world = mw


def water_stream(pts, w=0.12):
    wm = flat_mat("stream", (0.55, 0.65, 0.75), 0.02)
    wm.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.3
    for a, b in zip(pts, pts[1:]):
        a, b = Vector((a[0], a[1], 0)), Vector((b[0], b[1], 0)); d = b - a
        o = box("strm", (w, d.length + 0.05, 0.002), ((a + b) / 2).to_tuple(), wm); o.location.z = 0.004
        o.rotation_euler = (0, 0, math.atan2(-d.x, d.y))


def drain(loc):
    g = box("drain", (0.34, 0.34, 0.006), (loc[0], loc[1], 0.003), flat_mat("drainm", (0.25, 0.25, 0.27), 0.4))
    sm = flat_mat("slot", (0.01, 0.01, 0.01), 0.9)
    for k in range(6): box(f"slot{k}", (0.28, 0.022, 0.008), (loc[0], loc[1] - 0.13 + k * 0.052, 0.004), sm)


def shot_m09():
    """'Terceiro, vem a faxineira. Passa o rodo. Siga a água. Pro ralo.': Dona Cida squeegees the puddle behind;
    Valdir crawls at camera on all fours, glowing eyes, following the stream to the drain by the lens."""
    mall(people=False)
    c = walker("dona_cida", 10, (0.2, 3.6, 0), math.pi, rgb=(0.3, 0.55, 0.85)); keep(c, lambda ch: (aim_local(ch, "mixamorig:LeftArm", (0.3, -0.8, -0.6)), aim_local(ch, "mixamorig:RightArm", (-0.3, -0.8, -0.6)), aim_local(ch, "mixamorig:LeftForeArm", (0.1, -1, -0.3)), aim_local(ch, "mixamorig:RightForeArm", (-0.1, -1, -0.3))))
    WALKERS[-1] = (c, "Walking", 10, 0.35)
    rodo(c)
    puddle((0.2, 2.8), 1.4, 1.0)
    water_stream([(0.2, 2.4), (0.1, 1.6), (-0.1, 0.8), (0.0, 0.2), (0.0, -0.05)])
    drain((0.0, -0.12))
    v = clip("valdir", "Crawl", 1, (0.0, 0.75, 0), 0, fc=GRIN); glow_eyes(v, 50)
    keep(v, lambda ch: aim_local(ch, "mixamorig:Head", (0, 0.2, 1)))
    global UPDATE
    p0 = v["root"].location.copy()
    def upd(f, u): v["root"].location = p0 + Vector((0, -0.2 * f / 30, 0))
    UPDATE = upd
    camera((0.05, -0.95, 0.5), (0, 0.6, 0.4), lens=24, dof=1.6, fstop=4); cam_track((0, -0.2, 0))
    render(OUT)


def beach_sunset():
    global EXPO, VT; EXPO = -1.0; VT = "AgX"
    nt = world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.5)
    sky_backdrop(nt, top=(0.32, 0.28, 0.72), horizon=(1.0, 0.62, 0.42), strength=1.4)
    light("SUN", (-6, 20, 3), 3.0, (1.0, 0.7, 0.45), target=(0, 0, 1), size=2)
    sea = flat_mat("seab", (0.05, 0.18, 0.35), 0.05, emit=(0.5, 0.35, 0.4), strength=0.25)
    plane("sea", (120, 120), (0, 55, 0.0), mat=sea)
    plane("sand", (60, 8), (0, -6, 0.02), mat=flat_mat("sand", (0.85, 0.72, 0.52), 0.9))
    rock = flat_mat("rock", (0.08, 0.06, 0.1), 0.9)
    for (x, y, sx, sz) in ((-18, 70, 6, 14), (-11, 72, 4, 7), (16, 75, 9, 6)):   # Pão de Açúcar-ish silhouettes
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(x, y, 0)); o = bpy.context.object; o.scale = (sx, 4, sz)
        o.data.materials.append(rock)


def shot_m10():
    """'Pro mar. Ele ainda tá lá embaixo, porque…': sunset in Rio, Valdir waist-deep in the sea waving, glowing eyes; someone on the sand behind. Hard cut."""
    beach_sunset()
    v = clip("valdir", "Waving", 10, (0.0, 2.2, -0.62), math.radians(0), fc=GRIN); glow_eyes(v, 50)
    j = person("jefferson", "Idle", 30, (-1.4, 5.2, -0.5), 0, fc=DEADPAN)
    h = head(v)
    camera((0.1, 0.55, 0.95), (0.0, 2.2, 0.85), lens=26, dof=1.7, fstop=4)
    render(OUT)
