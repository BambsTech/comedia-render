import random
# EP16 "peido": you fart on the supino and the whole academia hears. Gym -> every machine -> the personal's birthday (one fart per candle).
# exec'd by shot.py after ep15.py. Shots shot_n01..n13. Reuses party_room (ep08), clip (ep10), point_at (ep11), arms_down/mouth_pos (ep15).
GYM_TEE = (0.15, 0.15, 0.18)
BENCH = (0.0, 0.3)          # bench centre (x, y), runs along Y, head end at +Y
TOP = 0.46                  # bench pad height
PUFFS = []                  # (objs, base_loc, t0, dur) cartoon smell clouds


def gym(people=True, fc=None):
    """Academia: black rubber floor, mirror wall, bench press, squat rack, treadmill, dumbbell rack, posters."""
    global EXPO, VT
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.4); EXPO = -1.0; VT = "AgX"
    plane("gfloor", (10, 10), (0, 0.5, 0), mat=flat_mat("rubber", (0.06, 0.06, 0.07), 0.85))
    for k in range(9): box(f"gtile{k}", (10, 0.01, 0.003), (0, -3.5 + k, 0.001), flat_mat("gtl", (0.12, 0.12, 0.13), 0.8))
    plane("gceil", (10, 10), (0, 0.5, 3.2), rot=(math.pi, 0, 0), mat=flat_mat("gce", (0.2, 0.2, 0.22), 0.9))
    wall = flat_mat("gwall", (0.9, 0.9, 0.88), 0.6); accent = flat_mat("gacc", (0.95, 0.75, 0.05), 0.5)
    box("gback", (10, 0.1, 3.2), (0, 3.0, 1.6), wall); box("gstripe", (10, 0.11, 0.35), (0, 2.99, 2.4), accent)
    box("gleft", (0.1, 10, 3.2), (-3.2, 0.5, 1.6), wall); box("gright", (0.1, 10, 3.2), (3.2, 0.5, 1.6), wall)
    box("gfront", (10, 0.1, 3.2), (0, -3.6, 1.6), wall)
    box("mirror", (0.03, 4.5, 1.9), (3.14, 0.5, 1.25), flat_mat("mirr", (0.75, 0.8, 0.85), 0.02, emit=(0.8, 0.85, 0.9), strength=0.35))
    for k, x in enumerate((-2.2, -0.8, 0.6, 2.0)):
        light("AREA", (x, 0.5, 3.1), 120, (1, 0.97, 0.92), target=(x, 0.5, 0), size=1.2)
        box(f"glamp{k}", (1.1, 0.12, 0.03), (x, 0.5, 3.17), flat_mat("glampm", (1, 1, 1), 0.2, emit=(1, 1, 1), strength=6))
    light("AREA", (0.5, -2.6, 2.4), 140, (1, 0.96, 0.9), target=(0, 0.5, 1.0), size=2.5)
    metal = flat_mat("gmetal", (0.12, 0.12, 0.13), 0.35); chrome = flat_mat("gchrome", (0.8, 0.8, 0.82), 0.15)
    pad = flat_mat("gpad", (0.08, 0.08, 0.09), 0.6)
    bx, by = BENCH
    box("bench", (0.32, 1.2, 0.08), (bx, by, TOP - 0.04), pad); box("benchleg", (0.08, 0.9, TOP - 0.08), (bx, by, (TOP - 0.08) / 2), metal)
    for sx in (-1, 1):
        box(f"upr{sx}", (0.06, 0.06, 1.2), (bx + sx * 0.55, by + 0.55, 0.6), metal)
        box(f"hook{sx}", (0.08, 0.1, 0.04), (bx + sx * 0.55, by + 0.5, 1.12), metal)
    # squat rack + treadmill + dumbbells
    for sx in (-1, 1):
        for sy in (-1, 1): box(f"rack{sx}{sy}", (0.07, 0.07, 2.3), (-2.0 + sx * 0.6, 1.9 + sy * 0.5, 1.15), metal)
    box("rackbar", (1.6, 0.03, 0.03), (-2.0, 1.9, 1.45), chrome)
    box("tread", (0.8, 1.8, 0.18), (2.2, 1.6, 0.09), metal); box("treadbelt", (0.6, 1.6, 0.01), (2.2, 1.6, 0.185), flat_mat("belt", (0.03, 0.03, 0.03), 0.9))
    for sx in (-1, 1): box(f"treadarm{sx}", (0.05, 0.05, 1.1), (2.2 + sx * 0.38, 2.35, 0.7), metal)
    box("treadcons", (0.8, 0.15, 0.3), (2.2, 2.4, 1.3), metal)
    box("dbrack", (1.6, 0.4, 0.7), (0.3, 2.65, 0.35), metal)
    for i in range(7):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.06, depth=0.24, location=(-0.4 + 0.22 * i, 2.62, 0.78), rotation=(0, math.pi / 2, 0))
        bpy.context.object.data.materials.append(chrome if i % 2 else metal)
    P = {}
    if people:
        P["bruna"] = person("bruna", "Idle", 44, (1.1, 1.4, 0), math.radians(-150), shirt_rgb=(0.85, 0.2, 0.45), down=False, fc=fc or STARE)
        P["jeff"] = person("jefferson", "Idle", 36, (-1.3, 1.5, 0), math.radians(150), shirt_rgb=(0.95, 0.75, 0.05), down=False, fc=fc or STARE)
        P["jorge"] = person("seu_jorge", "Idle", 52, (-2.0, 0.2, 0), math.radians(110), shirt_rgb=(0.2, 0.3, 0.6), down=False, fc=fc or STARE)
        for c in P.values(): keep(c, arms_down)
    return P


def barbell(name="bar"):
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.016, depth=1.7, rotation=(0, math.pi / 2, 0)); o = bpy.context.object
    o.data.materials.append(flat_mat("barm", (0.8, 0.8, 0.82), 0.15)); o.parent = root
    for sx in (-1, 1):
        for k, r in enumerate((0.22, 0.17)):
            bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=0.05, location=(sx * (0.62 + 0.06 * k), 0, 0), rotation=(0, math.pi / 2, 0))
            p = bpy.context.object; p.data.materials.append(flat_mat("plate", (0.08, 0.08, 0.09), 0.5)); p.parent = root
    return root


def lifter(fc=MEGA, name="valdir", rgb=GYM_TEE):
    """Someone lying on the bench, face up, head at the uprights."""
    bx, by = BENCH
    v = person(name, None, 30, (bx, by + 0.62 - 1.62, TOP + 0.12), 0, rot=(-math.pi / 2, 0, 0), shirt_rgb=rgb, down=False, fc=fc)
    return v


def press(v, bar, hz=0.55, lo=0.15):
    """Bar goes up and down; both straight-ish arms aim at it; bar rides the hands."""
    def fn(c):
        k = 0.5 + 0.5 * math.cos(2 * math.pi * hz * FRAME / 30)        # 1 = locked out, 0 = on the chest
        bpy.context.view_layer.update()
        for side, sx in (("Left", 1), ("Right", -1)):
            sh = bone_world(c, f"mixamorig:{side}Arm")
            tgt = sh + Vector((sx * 0.12, 0.05 - 0.25 * (1 - k), 0.65 * (lo + (1 - lo) * k)))
            point_at(c, tgt, side)
        bpy.context.view_layer.update()
        bar.location = hands_mid(c) + Vector((0, 0, 0.02)); bar.rotation_euler = (0, 0, 0)
    return fn


def puff(loc, t0=0, dur=40, s=1.0, rgb=(0.55, 0.78, 0.25)):
    """Cartoon smell cloud: a few soft green blobs that swell and drift up from t0."""
    objs = []
    R = random.Random(int(loc[0] * 100 + loc[1] * 37 + t0))
    m = flat_mat("puffm", rgb, 0.9, emit=rgb, strength=0.35)
    for k in range(6):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07 * s, location=loc); o = bpy.context.object; o.data.materials.append(m)
        o["off"] = (R.uniform(-0.12, 0.12) * s, R.uniform(-0.08, 0.08) * s, R.uniform(0.0, 0.12) * s); objs.append(o)
    PUFFS.append((objs, Vector(loc), t0, dur, s))
    return objs


def tick_puffs(c):
    for objs, base, t0, dur, s in PUFFS:
        u = (FRAME - t0) / dur
        for o in objs:
            if u < 0 or u > 1.3: o.scale = (0.001, 0.001, 0.001); continue
            g = min(1.0, u * 3.0) * (1.0 + 0.8 * u)
            o.scale = (g, g, g * 0.8)
            ox, oy, oz = o["off"]
            o.location = base + Vector((ox * (1 + u), oy * (1 + u), oz + 0.35 * u * s))


def cough(c):
    """Fist to the mouth, head down a little."""
    bpy.context.view_layer.update()
    sh = bone_world(c, "mixamorig:RightArm")
    aim_bone(c, "mixamorig:RightArm", Vector((-0.1, -0.35, -0.9)))
    bpy.context.view_layer.update()
    el = bone_world(c, "mixamorig:RightForeArm"); m = mouth_pos(c)
    aim_bone(c, "mixamorig:RightForeArm", m + Vector((0, -0.06, -0.02)) - el)
    aim_local(c, "mixamorig:Head", (0, -0.25, 1))
    for side in ("Left",):
        s2 = bone_world(c, f"mixamorig:{side}Arm"); point_at(c, s2 + Vector((0.12, 0.02, -0.6)), side)


# ---------------- shots ----------------
def shot_n01():
    """FRAME 0 HOOK: Valdir on the bench mid-rep, strained grin, green cloud bursting out under him; the whole gym frozen, staring."""
    P = gym()
    v = lifter(MEGA); bar = barbell(); keep(v, press(v, bar, hz=0.45))
    puff((BENCH[0] + 0.05, BENCH[1] - 0.55, TOP + 0.05), t0=2, dur=36, s=1.3); keep(v, tick_puffs)
    camera((2.5, 1.0, 1.3), (0.0, 0.3, 0.85), lens=24, dof=2.6, fstop=4)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_n02():
    """'e a academia inteira ouve': reverse over the bench, everyone turns to stare (heads turning in)."""
    P = gym()
    v = lifter(STIFF); bar = barbell(); keep(v, press(v, bar, hz=0.0, lo=1.0))
    for c in P.values():
        keep(c, lambda c_, c0=c: aim_local(c_, "mixamorig:Head", (0.0, -0.1 + 0.25 * min(1, FRAME / 20), 1)))
    camera((0.15, 1.6, 1.35), (0.0, -0.2, 1.1), lens=20, dof=2.2, fstop=5)
    render(OUT)


def shot_n03():
    """'a maioria finge uma tosse': Valdir standing by the bench, fist to mouth, fake cough; Bruna staring behind."""
    P = gym()
    v = person("valdir", "Idle", 30, (0.55, -0.2, 0), 0, shirt_rgb=GYM_TEE, down=False, fc=dict(DEADPAN, eyeSquintLeft=0.6, eyeSquintRight=0.6))
    keep(v, cough)
    h = head(v); camera(h + Vector((-0.15, -1.25, -0.1)), h + Vector((0.05, 0, -0.25)), lens=28, dof=1.25, fstop=3.5)
    render(OUT)


def shot_n04():
    """'Isso é um erro.': Valdir points at camera, deadpan, gym behind."""
    P = gym()
    v = person("valdir", "Idle", 30, (0.5, -0.4, 0), 0, shirt_rgb=GYM_TEE, down=False, fc=DEADPAN)
    cam = Vector((0.5, -1.7, 1.5)); keep(v, lambda c: point_at(c, cam))
    h = head(v); camera(cam, h + Vector((0, 0, -0.15)), lens=30, dof=1.2, fstop=2.8)
    render(OUT)


def shot_n05():
    """'Veja bem, o cheiro chegou.': the green cloud drifts into Bruna's face; she freezes, eyes wide."""
    gym(people=False)
    b = person("bruna", "Idle", 44, (0.6, 0.9, 0), math.radians(-160), shirt_rgb=(0.85, 0.2, 0.45), down=False,
               fc=dict(STIFF, noseSneerLeft=0.8, noseSneerRight=0.8, eyeWideLeft=1, eyeWideRight=1)); keep(b, arms_down)
    hb = head(b)
    puff((hb.x + 0.55, hb.y - 0.4, hb.z - 0.35), t0=0, dur=50, s=1.4)
    def drift(c):
        for objs, base, t0, dur, s in PUFFS: base.x = hb.x + 0.55 - 0.5 * min(1, FRAME / 45)
        tick_puffs(c)
    keep(b, drift)
    camera(hb + Vector((0.25, -0.95, -0.05)), hb + Vector((0.12, 0, -0.12)), lens=32, dof=0.95, fstop=2.8)
    render(OUT)


def shot_n06():
    """'São três passos.': Valdir front-on in the gym, grin, the others staring behind."""
    P = gym()
    v = person("valdir", "Idle", 30, (0.4, -0.3, 0), 0, shirt_rgb=GYM_TEE, down=False, fc=GRIN); keep(v, arms_down)
    h = head(v); camera(h + Vector((0.05, -1.45, -0.1)), h + Vector((0, 0, -0.3)), lens=26, dof=1.45, fstop=3.5)
    render(OUT)


def shot_n07():
    """'Primeiro, peide em cada repetição.': side on the bench, full reps, a puff at the bottom of every rep."""
    P = gym()
    v = lifter(dict(DEADPAN, jawOpen=0.1)); bar = barbell(); keep(v, press(v, bar, hz=0.6))
    for k in range(4): puff((BENCH[0] + 0.02, BENCH[1] - 0.55, TOP + 0.05), t0=25 + 50 * k, dur=34, s=1.0)
    keep(v, tick_puffs)
    camera((2.3, -0.2, 1.2), (0.0, 0.3, 0.85), lens=26, dof=2.4, fstop=4)
    render(OUT)


def shot_n08():
    """'E grite. Mais alto.': close on Valdir's face on the bench, mouth wide open, screaming at the ceiling."""
    gym(people=False)
    v = lifter(dict(jawOpen=0.85, mouthStretchLeft=0.8, mouthStretchRight=0.8, browDownLeft=0.6, browDownRight=0.6, eyeSquintLeft=0.7, eyeSquintRight=0.7))
    bar = barbell(); keep(v, press(v, bar, hz=0.0, lo=0.75))
    h = head(v); camera(h + Vector((0.3, 0.45, 0.6)), h + Vector((0, -0.05, 0)), lens=30, dof=0.7, fstop=2.8)
    globals()["PUSH"] = 0.25
    render(OUT)


def shot_n11():
    """'Segundo, peide em todos os aparelhos. Supino. Agachamento.': squat rack, Valdir under the bar, cloud puffing behind."""
    P = gym()
    v = person("valdir", "Idle", 30, (-2.0, 1.75, 0), 0, shirt_rgb=GYM_TEE, down=False, fc=dict(DEADPAN, jawOpen=0.15))
    def bar_on_back(c):
        bpy.context.view_layer.update()
        for side, sx in (("Left", 1), ("Right", -1)):
            sh = bone_world(c, f"mixamorig:{side}Arm"); point_at(c, sh + Vector((sx * 0.45, 0.1, 0.25)), side)
        bob = 0.08 * math.sin(2 * math.pi * 0.8 * FRAME / 30); c["root"].location.z = -abs(bob) * 0.5
    keep(v, bar_on_back)
    for k in range(3): puff((-2.0, 1.95, 0.85), t0=5 + 30 * k, dur=30, s=1.0)
    keep(v, tick_puffs)
    camera((-1.1, -0.9, 1.45), (-2.0, 1.75, 1.15), lens=24, dof=2.8, fstop=4)
    render(OUT)


def shot_n12():
    """'Esteira.': Valdir walking on the treadmill, a trail of green puffs floating behind him."""
    P = gym(people=False)
    v = clip("valdir", "Walking", 10, (2.2, 1.5, 0.19), 0, rate=1.0, fc=dict(DEADPAN))
    for k in range(4): puff((2.2, 1.85 + 0.25 * k, 0.95), t0=-10 + 8 * k, dur=40, s=0.9)
    keep(v, tick_puffs)
    camera((0.9, -0.6, 1.4), (2.2, 1.6, 1.0), lens=24, dof=2.3, fstop=4)
    render(OUT)


def shot_n13():
    """'Terceiro, no aniversário do personal, na hora do parabéns': party room, Jefferson the personal behind the cake, everyone clapping."""
    party_room()
    j = person("jefferson", "Idle", 40, (0.0, 1.15, 0), 0, shirt_rgb=(0.95, 0.75, 0.05), down=False, fc=GRIN); keep(j, arms_down)
    for nm, x, rgb in (("bruna", -1.0, (0.85, 0.2, 0.45)), ("seu_jorge", 1.05, (0.2, 0.3, 0.6)), ("dona_cida", -1.6, (0.75, 0.2, 0.25))):
        clip(nm, "Clapping", 10 + int(abs(x) * 7), (x, 0.9, 0), math.radians(-20 if x < 0 else 20), fc=GRIN)
    v = clip("valdir", "Clapping", 3, (0.95, -0.1, 0), math.radians(35), fc=GRIN)
    camera((-0.3, -2.4, 1.55), (0.1, 0.6, 1.1), lens=22, dof=2.6, fstop=4.5)
    render(OUT)


def shot_n14():
    """'um peido por vela': close on the cake, candles going out one by one, a green puff rolling over each."""
    party_room()
    flames = [o for o in bpy.data.objects if o.name.startswith("flame")]
    def out(c):
        n = int(FRAME / 9)
        for i, f in enumerate(flames): f.hide_render = i < n
        tick_puffs(c)
    for i in range(5):
        a = i * 2 * math.pi / 5; puff((0.12 * math.cos(a) + 0.15, 0.55 + 0.12 * math.sin(a), 1.0), t0=9 * i - 4, dur=22, s=0.6)
    j = person("jefferson", "Idle", 40, (0.0, 1.25, 0), 0, shirt_rgb=(0.95, 0.75, 0.05), down=False, fc=STIFF); keep(j, out)
    camera((0.15, -0.35, 1.25), (0.0, 0.55, 1.0), lens=32, dof=0.95, fstop=2.8)
    render(OUT)


def _unused_cake_end():
    """'Ele vai peidar de volta, porque…': Jefferson the personal behind the cake, deadpan, eyes slide to camera; a puff rises behind him."""
    party_room()
    j = person("jefferson", "Idle", 40, (0.0, 1.15, 0), 0, shirt_rgb=(0.95, 0.75, 0.05), down=False, fc=dict(STIFF, eyeSquintLeft=0.4, eyeSquintRight=0.4))
    keep(j, arms_down)
    puff((0.05, 1.45, 0.75), t0=30, dur=40, s=1.2); keep(j, tick_puffs)
    h = head(j); camera(h + Vector((0.05, -1.05, -0.05)), h + Vector((0, 0, -0.18)), lens=30, dof=1.05, fstop=2.8)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_n09():
    """'Segundo, peide em todos os aparelhos.': wide gym, green clouds rising off every machine, the others holding their noses / staring."""
    P = gym()
    for k, loc in enumerate(((0.0, -0.2, 0.6), (-2.0, 1.9, 0.9), (2.2, 1.6, 0.9), (0.3, 2.6, 0.9), (-1.0, 0.8, 0.5))):
        puff(loc, t0=-6 + 9 * k, dur=40, s=1.1)
    keep(P["bruna"], tick_puffs)
    camera((2.6, -2.9, 2.3), (-0.3, 1.0, 0.8), lens=18, dof=3.8, fstop=6)
    render(OUT)


def shot_n10():
    """'Supino.': quick low close on the bench, bar at the bottom, puff bursts."""
    gym(people=False)
    v = lifter(dict(DEADPAN, jawOpen=0.2)); bar = barbell(); keep(v, press(v, bar, hz=0.9))
    puff((BENCH[0] + 0.02, BENCH[1] - 0.55, TOP + 0.05), t0=2, dur=24, s=1.1); keep(v, tick_puffs)
    camera((0.7, -1.3, 0.62), (0.0, -0.1, 0.75), lens=24, dof=1.4, fstop=3.5)
    render(OUT)


def shot_n15():
    """LOOP: 'Ele vai peidar de volta, porque…': back on the gym bench (frame-0 composition), now the personal is pressing; a cloud bursts under HIM; Valdir spots, grinning."""
    P = gym()
    j = lifter(dict(STIFF, eyeSquintLeft=0.3, eyeSquintRight=0.3), name="jefferson", rgb=(0.95, 0.75, 0.05))
    bar = barbell(); keep(j, press(j, bar, hz=0.45))
    v = person("valdir", "Idle", 30, (BENCH[0] + 0.05, BENCH[1] + 1.0, 0), math.pi, shirt_rgb=GYM_TEE, down=False, fc=MEGA); keep(v, arms_down)
    puff((BENCH[0] + 0.05, BENCH[1] - 0.55, TOP + 0.05), t0=30, dur=36, s=1.3); keep(j, tick_puffs)
    camera((2.3, -0.2, 1.25), (0.0, 0.3, 0.9), lens=24, dof=2.6, fstop=4)
    render(OUT)
