# EP23 "pão": you ask for "um pau" instead of "um pão" in a packed padaria. Matt's direction: Valdir at the counter,
# stiff arm raised, the WHOLE padaria turns round in sync, then the upside-down fake smile. exec'd by shot.py after ep22.py.
T23 = ROOT + "/ep23_pao/tex"
# upside-down smile: corners pulled DOWN hard, teeth bared, eyes wide, brows up (the panic grin)
UPSIDE = {"mouthFrownLeft": 1.0, "mouthFrownRight": 1.0, "mouthStretchLeft": 1.0, "mouthStretchRight": 1.0,
          "mouthUpperUpLeft": 0.75, "mouthUpperUpRight": 0.75, "mouthLowerDownLeft": 0.7, "mouthLowerDownRight": 0.7,
          "eyeWideLeft": 1.0, "eyeWideRight": 1.0, "browInnerUp": 0.7, "browOuterUpLeft": 0.4, "browOuterUpRight": 0.4, "jawOpen": 0.06}
SAYS = {"jawOpen": 0.32, "mouthFunnel": 0.3, "eyeWideLeft": 0.4, "eyeWideRight": 0.4}
SHOUT = {"jawOpen": 0.75, "mouthStretchLeft": 0.5, "mouthStretchRight": 0.5, "browInnerUp": 0.8, "eyeWideLeft": 1, "eyeWideRight": 1}
LAUGH = {"mouthSmileLeft": 1, "mouthSmileRight": 1, "jawOpen": 0.45, "eyeSquintLeft": 0.7, "eyeSquintRight": 0.7, "cheekSquintLeft": 0.6, "cheekSquintRight": 0.6}
SHOCK = {"eyeWideLeft": 1, "eyeWideRight": 1, "browInnerUp": 1, "browOuterUpLeft": 0.8, "browOuterUpRight": 0.8, "jawOpen": 0.22}
CY = 1.0            # counter line (y); baker behind it at +y, Valdir in front at -y
SHIRTS = [(0.85, 0.12, 0.12), (0.1, 0.45, 0.85), (0.1, 0.62, 0.3), (0.95, 0.6, 0.05)]


def mix(a, b, u):
    return {k: a.get(k, 0) * (1 - u) + b.get(k, 0) * u for k in set(a) | set(b)}


def face_anim(c, a, b, f0, f1):
    keep(c, lambda ch: face(ch, mix(a, b, ramp(f0, f1))))


def tile_mat(name, path, rep, rough=0.5):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (rep[0], rep[1], 1)
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path, check_existing=True)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], t.inputs["Vector"])
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    return m


def glass_mat(name="glass23"):
    m = flat_mat(name, (0.9, 0.95, 0.95), 0.02); b = m.node_tree.nodes["Principled BSDF"]
    for k, v in (("Transmission Weight", 1.0), ("IOR", 1.45), ("Alpha", 0.35)):
        try: b.inputs[k].default_value = v
        except Exception: pass
    try: m.surface_render_method = "BLENDED"
    except Exception: pass
    return m


def bread(kind, loc, s=1.0):
    crust = flat_mat("crust" + kind, {"frances": (0.78, 0.48, 0.16), "queijo": (0.93, 0.76, 0.38),
                                      "forma": (0.86, 0.6, 0.28), "chapa": (0.95, 0.8, 0.45)}[kind], 0.55)
    if kind == "frances":
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07 * s, location=loc, segments=16, ring_count=10)
        o = bpy.context.object; o.scale = (1.0, 0.62, 0.5)
    elif kind == "queijo":
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035 * s, location=loc, segments=12, ring_count=8)
        o = bpy.context.object; o.scale = (1, 1, 0.8)
    elif kind == "forma":
        o = soft_box("forma", (0.12 * s, 0.26 * s, 0.11 * s), loc, crust, 0.03, 1); return o
    else:
        o = soft_box("chapa", (0.14 * s, 0.1 * s, 0.05 * s), loc, crust, 0.02, 1); return o
    o.data.materials.append(crust); bpy.ops.object.shade_smooth()
    return o


def padaria(night=False):
    """Warm Brazilian padaria: chequer floor, white tiles, glass counter full of bread, back shelves, chalkboard menu, sign."""
    global EXPO, VT; EXPO = -0.4; VT = "AgX"
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.3)
    plane("floor", (14, 12), (0, 0, 0), mat=tile_mat("chq", f"{T23}/floor.png", (5, 4), 0.35))
    plane("ceil", (14, 12), (0, 0, 2.9), rot=(math.pi, 0, 0), mat=flat_mat("ceil23", (0.92, 0.9, 0.85), 0.9))
    tiles = tile_mat("tiles", f"{T23}/tiles.png", (6, 1.5), 0.25)
    box("backwall", (14, 0.05, 2.9), (0, 3.2, 1.45), tiles); box("sidewall", (0.05, 12, 2.9), (-3.6, 0, 1.45), tiles)
    box("sidewall2", (0.05, 12, 2.9), (4.2, 0, 1.45), tiles)
    front = flat_mat("front23", (0.93, 0.9, 0.84), 0.8)
    box("front_l", (2.6, 0.08, 2.9), (-2.3, -3.4, 1.45), front); box("front_r", (2.4, 0.08, 2.9), (3.0, -3.4, 1.45), front)
    box("front_top", (2.8, 0.08, 0.7), (0.4, -3.4, 2.55), front)
    box("street_out", (2.8, 0.02, 2.2), (0.4, -4.4, 1.1), flat_mat("outside", (0.75, 0.85, 0.95), 0.5, emit=(0.8, 0.9, 1.0), strength=1.2))
    card("sign", f"{T23}/sign.png", 2.4, (0, 3.17, 2.45), (math.pi / 2, 0, 0))
    card("menu", f"{T23}/menu.png", 0.9, (-1.9, 3.17, 1.75), (math.pi / 2, 0, 0))
    wood = flat_mat("wood23", (0.42, 0.24, 0.12), 0.5); steel = flat_mat("steel23", (0.7, 0.71, 0.72), 0.25)
    # glass counter
    box("cbase", (3.4, 0.7, 0.55), (0, CY, 0.275), wood); box("ctop", (3.5, 0.75, 0.04), (0, CY, 1.07), flat_mat("granite", (0.12, 0.12, 0.13), 0.55))
    box("cglass", (3.4, 0.03, 0.5), (0, CY - 0.34, 0.8), glass_mat()); box("cshelf", (3.3, 0.6, 0.02), (0, CY, 0.58), steel)
    for i in range(22): bread("frances", (-1.5 + i * 0.14, CY - 0.05 + 0.12 * (i % 2), 0.63))
    for i in range(16): bread("queijo", (-1.4 + i * 0.18, CY + 0.2, 0.62))
    # back shelves with loaves + coffee machine
    for z in (0.9, 1.3):
        box("shelf", (3.0, 0.35, 0.03), (0.4, 3.0, z), wood)
        for i in range(9): bread("forma" if z > 1 else "frances", (-0.9 + i * 0.32, 3.0, z + 0.08), 1.3)
    box("coffee", (0.6, 0.45, 0.55), (-2.3, 2.9, 1.25), steel); box("coffee_b", (0.6, 0.5, 0.9), (-2.3, 2.9, 0.45), wood)
    # side coffee bar where the regulars stand (backs to Valdir until he speaks)
    box("bar", (0.5, 4.0, 1.05), (3.1, -0.5, 0.525), wood); box("bartop", (0.6, 4.1, 0.04), (3.1, -0.5, 1.07), flat_mat("granite", (0.12, 0.12, 0.13), 0.55))
    for y in (-1.6, -0.5, 0.6):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=0.09, location=(3.0, y, 1.135)); bpy.context.object.data.materials.append(flat_mat("cup", (0.97, 0.97, 0.95), 0.3))
    light("AREA", (0, -0.6, 2.8), 420, (1, 0.9, 0.75), target=(0, 0.8, 0.8), size=5)
    light("AREA", (0, 2.4, 2.7), 200, (1, 0.88, 0.7), target=(0, 1.5, 1.0), size=3)
    light("AREA", (2.6, -0.5, 2.7), 150, (1, 0.9, 0.78), target=(3.0, -0.5, 1.0), size=3)
    light("POINT", (0, CY, 0.95), 15, (1, 0.8, 0.5))


def baker(loc=(0, CY + 0.75, 0), rot_z=0.0, fc=None, anim="Idle", f0=30):
    """Bruna the padeira: white top, apron, little white cap."""
    b = clip("bruna", anim, f0, loc, rot_z, rate=0.6, fc=fc or DEADPAN)
    shirt(b, (0.97, 0.97, 0.95)); apron(b)
    capm = flat_mat("cap23", (0.98, 0.98, 0.97), 0.7)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.1, depth=0.09, location=(0, 0, 0)); cp = bpy.context.object; cp.data.materials.append(capm)
    keep(b, lambda c: setattr(cp, "location", head(c) + Vector((0, 0.01, 0.075))))
    return b


def regulars(turn=None, f0=10, f1=20):
    """Jefferson, Seu Jorge, Dona Cida at the coffee bar facing +X (backs to Valdir). turn=frames → all spin to face him in sync."""
    R = {}
    for n, y, rgb in (("jefferson", -1.6, None), ("seu_jorge", -0.5, (0.2, 0.3, 0.55)), ("dona_cida", 0.6, (0.1, 0.72, 0.7))):
        c = clip(n, "Idle", 20 + int(y * 7), (2.55, y, 0), math.radians(90), rate=0.5, fc=DEADPAN)
        if rgb: shirt(c, rgb)
        keep(c, arms_down_local)
        R[n] = c
        if turn is not None:
            def fn(ch, yy=y):
                u = ramp(f0, f1); u = u * u * (3 - 2 * u)
                ch["root"].rotation_euler.z = math.radians(90 + 160 * u)
                face(ch, mix(DEADPAN, SHOCK, ramp(f1 - 2, f1 + 4)))
            keep(c, fn)
    return R


def arm_up(c, up=1.0, side="Right"):
    """Stiff 'weird arm': straight up, palm forward, fingers together (raised like a schoolkid)."""
    sx = 1 if side == "Left" else -1
    a0, a1 = Vector((sx * 0.12, 0.05, -1)), Vector((sx * 0.22, -0.05, 1))
    aim_local(c, f"mixamorig:{side}Arm", a0.lerp(a1, up)); aim_local(c, f"mixamorig:{side}ForeArm", Vector((sx * 0.04, -0.12, -1)).lerp(Vector((sx * 0.05, -0.05, 1)), up))
    aim_local(c, f"mixamorig:{side}Hand", Vector((0, -0.05, -1)).lerp(Vector((0, 0.05, 1)), up))


def valdir_counter(rgb=None, up=(0, 1), smile=(24, 40), say=(2, 16), fc0=None):
    """Valdir at the counter facing the baker (+Y). Arm rises over up=(f0,f1); speaks; then the upside-down smile spreads."""
    v = clip("valdir", "Idle", 30, (0.0, CY - 0.75, 0), math.pi, rate=0.4, fc=fc0 or DEADPAN)
    if rgb: shirt(v, rgb)
    def fn(c):
        arm_up(c, ramp(*up))
        aim_local(c, "mixamorig:LeftArm", (0.12, 0.05, -1)); aim_local(c, "mixamorig:LeftForeArm", (0.04, -0.12, -1)); aim_local(c, "mixamorig:LeftHand", (0.02, -0.05, -1))
        if say[0] <= FRAME <= say[1]: face(c, mix(DEADPAN, SAYS, abs(math.sin((FRAME - say[0]) / 2.2))))
        else: face(c, mix(DEADPAN, UPSIDE, ramp(*smile)))
    keep(v, fn)
    return v


# ---------------- shots ----------------
def shot_z01():
    """FRAME 0: from behind the counter: Valdir, arm already up, says it; the whole padaria spins round in sync; the upside-down smile."""
    padaria(); v = valdir_counter(up=(0, 1), say=(0, 22), smile=(38, 56))
    b = baker(loc=(-1.5, CY + 1.3, 0), rot_z=math.pi, fc=DEADPAN)
    keep(b, lambda c: (setattr(c["root"].rotation_euler, "z", math.pi + math.radians(150) * ramp(24, 34)), face(c, mix(DEADPAN, SHOCK, ramp(32, 38)))))
    regulars(turn=True, f0=24, f1=34)
    camera((-0.7, 2.3, 1.42), (0.7, -0.4, 1.3), lens=24, dof=2.6, fstop=4.5)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_z02():
    """'a maioria das pessoas grita PÃO! PÃO! três vezes': Valdir turned to the room, both arms out, shouting at the regulars."""
    padaria(); R = regulars()
    for c in R.values(): keep(c, lambda ch: (setattr(ch["root"].rotation_euler, "z", math.radians(250)), face(ch, SHOCK)))
    v = clip("valdir", "Excited", 10, (0.6, CY - 0.8, 0), math.radians(-70), rate=0.9, fc=SHOUT)
    keep(v, lambda c: face(c, mix(SHOUT, DEADPAN, 0.5 + 0.5 * math.sin(FRAME / 2.5))))
    camera((-0.6, -2.2, 1.35), (0.8, CY - 0.6, 1.3), lens=30, dof=2.6, fstop=4)
    globals()["PUSH"] = 0.08
    render(OUT)


def shot_z03():
    """'Isso é um erro.': tight on Valdir, frozen, arm up, the upside-down smile held."""
    padaria(); v = valdir_counter(up=(-10, -9), say=(-9, -8), smile=(-6, -5))
    camera((0.25, CY + 0.35, 1.68), (0.0, CY - 0.75, 1.6), lens=50, dof=1.1, fstop=2.8)
    globals()["LIFE"] = False; globals()["PUSH"] = 0.1
    render(OUT)


def shot_z04():
    """'Veja bem: a padeira ouviu.': the baker frozen behind the counter, a pão slips from her tongs and drops."""
    padaria(); b = baker(rot_z=0.0, fc=SHOCK)
    p = bread("frances", (0.25, CY + 0.45, 1.25))
    def upd(f, u):
        t = max(0, f - 14) / 30; p.location.z = max(1.13, 1.25 - 4.9 * t * t); p.rotation_euler.x = 3 * t
    globals()["UPDATE"] = upd
    camera((0.1, CY - 0.9, 1.5), (0.05, CY + 0.75, 1.45), lens=45, dof=1.65, fstop=3.5)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_z05():
    """'São três passos.': low along the coffee bar: every regular turned, staring at Valdir (camera = Valdir's eyeline)."""
    padaria(); R = regulars()
    for c in R.values(): keep(c, lambda ch: (setattr(ch["root"].rotation_euler, "z", math.radians(250)), face(ch, SHOCK)))
    camera((0.4, -2.4, 1.0), (2.55, 0.2, 1.5), lens=26, dof=2.6, fstop=4)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_z06():
    """'Primeiro, peça de novo. Igualzinho.': profile at the counter, the arm goes up again, the smile comes on."""
    padaria(); valdir_counter(up=(4, 14), say=(8, 22), smile=(26, 38)); baker(fc=SHOCK)
    camera((-2.1, CY - 0.6, 1.35), (0.2, CY - 0.4, 1.4), lens=40, dof=2.3, fstop=4)
    globals()["PUSH"] = 0.06
    render(OUT)


def shot_z07():
    """'Não pisque.': extreme close-up of the upside-down smile, unblinking, slow push."""
    padaria(); valdir_counter(up=(-10, -9), say=(-9, -8), smile=(-6, -5))
    camera((0.02, CY + 0.05, 1.6), (0.0, CY - 0.75, 1.58), lens=85, dof=0.8, fstop=2.0)
    globals()["LIFE"] = False; globals()["PUSH"] = 0.18
    render(OUT)


def shot_z08():
    """'Segundo, volte todo dia.': the next morning: Valdir walks back up to the counter towards camera, baker already staring."""
    padaria(); baker(fc=SHOCK)
    v = walker("valdir", 10, (0.0, -3.2, 0), math.pi, fc=DEADPAN)
    camera((-0.3, CY + 0.6, 1.55), (0.0, -1.5, 1.2), lens=30, dof=3.0, fstop=4)
    globals()["PUSH"] = 0.0
    render(OUT)


def _day(kind, rgb):
    padaria(); valdir_counter(rgb=rgb, up=(0, 6), say=(4, 16), smile=(14, 24)); baker(fc=SHOCK)
    for i in range(3): bread(kind, (-0.15 + i * 0.16, CY - 0.25, 1.12), 1.2)
    camera((-1.1, CY + 1.0, 1.55), (0.0, CY - 0.75, 1.5), lens=35, dof=2.1, fstop=4)
    globals()["PUSH"] = 0.07
    render(OUT)


def shot_z09(): _day("queijo", SHIRTS[1])      # 'Pau de queijo.'
def shot_z10(): _day("forma", SHIRTS[2])       # 'Pau de forma.'
def shot_z11(): _day("chapa", SHIRTS[3])       # 'Pau na chapa.'


def shot_z12():
    """'Terceiro, no aniversário da padeira, na hora do parabéns, levante a mão: Dois paus, por favor.': cake + candles, regulars clapping, Valdir's arm up mid-song."""
    padaria()
    cake = soft_box("cake", (0.42, 0.42, 0.2), (0, CY, 1.19), flat_mat("icing", (0.98, 0.85, 0.9), 0.4), 0.04, 2)
    fl = flat_mat("flame", (1, 0.7, 0.2), 0.3, emit=(1, 0.6, 0.15), strength=25)
    for i in range(5):
        x = -0.14 + i * 0.07; box("candle", (0.012, 0.012, 0.09), (x, CY, 1.34), flat_mat("cand", (0.3, 0.6, 1), 0.4)); box("fl", (0.015, 0.015, 0.03), (x, CY, 1.4), fl)
    light("POINT", (0, CY, 1.5), 8, (1, 0.6, 0.2))
    baker(loc=(0.75, CY + 0.7, 0), rot_z=math.radians(-30), fc=LAUGH)
    for n, x in (("jefferson", 1.2), ("seu_jorge", 1.8), ("dona_cida", -1.2)):
        c = clip(n, "Clapping", 10 + int(x * 5), (x, CY - 0.8, 0), math.radians(160 if x > 0 else 200), rate=0.9, fc=LAUGH)
    valdir_counter(up=(104, 114), say=(134, 158), smile=(160, 172))
    camera((-1.3, CY + 1.6, 1.7), (0.2, CY - 0.6, 1.35), lens=26, dof=2.3, fstop=4.5)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_z13():
    """'Uma hora ela vai parar de rir, porque…': the baker laughing… the laugh drains off her face. Hard cut."""
    padaria(); b = baker(fc=LAUGH)
    face_anim(b, LAUGH, DEADPAN, 30, 62)
    camera((0.05, CY - 0.55, 1.55), (0.0, CY + 0.75, 1.52), lens=60, dof=0.85, fstop=2.8)
    globals()["PUSH"] = 0.1
    render(OUT)


