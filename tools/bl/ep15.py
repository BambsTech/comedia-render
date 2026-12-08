# EP15 "beijo": you go in for the beijinho and they hold out a hand. Office party -> porteiro/chefe/padre -> his wedding receiving line.
# exec'd by shot.py after ep14.py. Shots shot_k01..k13. Reuses festa() (ep14), point_at (ep11), copa (ep11).
KISS = {"mouthPucker": 1.0, "mouthFunnel": 0.45, "eyeBlinkLeft": 0.55, "eyeBlinkRight": 0.55, "browInnerUp": 0.4}
STIFF = dict(DEADPAN, eyeWideLeft=0.5, eyeWideRight=0.5)
WHITE = (0.95, 0.95, 0.95)


def offer_hand(c, side="Right", high=False):
    """Stiff handshake arm straight out in front."""
    q = c["root"].matrix_world.to_quaternion(); bpy.context.view_layer.update()
    sh = bone_world(c, f"mixamorig:{side}Arm")
    point_at(c, sh + q @ Vector((0.05 if side == "Right" else -0.05, -0.6, -0.2 if high else -0.42)), side)
    other = "Left" if side == "Right" else "Right"; so = bone_world(c, f"mixamorig:{other}Arm")
    point_at(c, so + q @ Vector((0.12 if other == "Left" else -0.12, 0.02, -0.6)), other)


def lean_kiss(c, deep=0.6):
    """Bend forward, head down and forward, lips first."""
    aim_local(c, "mixamorig:Spine", (0, -deep * 0.5, 1)); aim_local(c, "mixamorig:Spine1", (0, -deep * 0.6, 1))
    aim_local(c, "mixamorig:Spine2", (0, -deep * 0.6, 1)); aim_local(c, "mixamorig:Head", (0, -deep, 1))


def mouth_pos(c):
    arm = c["arm"]; pb = arm.pose.bones["mixamorig:Head"]
    return arm.matrix_world @ pb.matrix @ Vector((0, 0.12, 0.11))


def kiss_hand(v, other, deep=0.9):
    """Valdir takes the offered hand and his LIPS land on it: bend depth chosen so the mouth reaches hand height, then the body slides so the mouth is on the knuckles."""
    def fn(c):
        bpy.context.view_layer.update()
        hand = bone_world(other, "mixamorig:RightHandMiddle1") + Vector((0, 0, 0.03))
        best = None
        for d in [0.3 + 0.1 * k for k in range(24)]:
            lean_kiss(c, d); bpy.context.view_layer.update()
            err = abs(mouth_pos(c).z - hand.z)
            if best is None or err < best[0]: best = (err, d)
        lean_kiss(c, best[1]); bpy.context.view_layer.update(); print("KISS", round(best[0],3), round(best[1],2), tuple(round(x,2) for x in mouth_pos(c)), tuple(round(x,2) for x in hand))
        delta = hand - mouth_pos(c); c["root"].location.x += delta.x; c["root"].location.y += delta.y
        bpy.context.view_layer.update()
        point_at(c, hand + Vector((0, 0, -0.06)), "Right")
    return fn


def pair(x, y, gap=0.62, ang=0.0, vfc=KISS, ofc=STIFF, other="jefferson", orgb=None, aged=False, high=False):
    """Valdir at left facing +X, other at right facing -X, rotated by ang around (x, y)."""
    ca, sa = math.cos(ang), math.sin(ang)
    vx, vy = x - gap / 2 * ca, y - gap / 2 * sa; ox, oy = x + gap / 2 * ca, y + gap / 2 * sa
    v = person("valdir", "Idle", 30, (vx, vy, 0), math.pi / 2 + ang, down=False, fc=vfc)
    o = person(other, "Idle", 40, (ox, oy, 0), -math.pi / 2 + ang, shirt_rgb=orgb, down=False, fc=ofc)
    keep(o, (lambda c: offer_hand(c, high=True)) if high else offer_hand)
    return v, o


def arms_down(c):
    q = c["root"].matrix_world.to_quaternion(); bpy.context.view_layer.update()
    for side, sx in (("Left", 1), ("Right", -1)):
        sh = bone_world(c, f"mixamorig:{side}Arm"); point_at(c, sh + q @ Vector((sx * 0.12, 0.02, -0.6)), side)


def watchers(pts, fc=None):
    out = []
    for nm, x, y, rot, rgb in pts:
        p_ = person(nm, "Idle", 30 + int(abs(x) * 9), (x, y, 0), rot, shirt_rgb=rgb, down=False, fc=fc or STARE); keep(p_, arms_down); out.append(p_)
    return out


def party_crowd():
    return watchers([("bruna", -1.0, -0.2, math.radians(-15), RED), ("seu_jorge", 0.35, 0.1, math.radians(-5), (0.25, 0.35, 0.6)),
                     ("dona_cida", 1.5, -0.3, math.radians(20), (0.75, 0.2, 0.25))])


# ---------------- sets ----------------
def lobby():
    """Building lobby: marble floor, porteiro desk, lift doors, plant."""
    global EXPO, VT
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.45); EXPO = -1.0; VT = "AgX"
    plane("lfloor", (8, 8), (0, 0.5, 0), mat=flat_mat("marble", (0.85, 0.83, 0.8), 0.12))
    plane("lceil", (8, 8), (0, 0.5, 2.9), rot=(math.pi, 0, 0), mat=flat_mat("lceilm", (0.95, 0.95, 0.93), 0.9))
    wall = flat_mat("lwall", (0.62, 0.5, 0.38), 0.5)
    box("lback", (8, 0.1, 2.9), (0, 2.4, 1.45), wall); box("lleft", (0.1, 8, 2.9), (-2.6, 0.5, 1.45), wall); box("lright", (0.1, 8, 2.9), (2.6, 0.5, 1.45), wall)
    box("lfront", (8, 0.1, 2.9), (0, -3.0, 1.45), wall)
    steel = flat_mat("lsteel", (0.75, 0.76, 0.78), 0.2)
    for x in (-1.3, -0.65): box(f"lift{x}", (0.6, 0.04, 2.1), (x, 2.33, 1.05), steel)
    box("desk", (1.6, 0.6, 1.05), (1.2, 1.5, 0.52), flat_mat("ldesk", (0.3, 0.18, 0.1), 0.5))
    box("desktop", (1.7, 0.66, 0.04), (1.2, 1.5, 1.06), flat_mat("ldtop", (0.15, 0.15, 0.16), 0.3))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=0.5, location=(-2.2, 1.9, 0.25)); bpy.context.object.data.materials.append(flat_mat("vaso", (0.6, 0.3, 0.15), 0.6))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.45, location=(-2.2, 1.9, 0.9)); bpy.context.object.data.materials.append(flat_mat("planta", (0.15, 0.45, 0.15), 0.7))
    light("AREA", (0.3, -1.5, 2.6), 180, (1, 0.96, 0.9), target=(0.4, 1.0, 1.0), size=2.5)
    light("AREA", (0.5, 1.5, 2.8), 60, (1, 0.95, 0.85), target=(0.5, 1.5, 0), size=2)


def escritorio():
    """Boss's office: desk, monitor, window with city, bookshelf."""
    global EXPO, VT
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.45); EXPO = -1.0; VT = "AgX"
    plane("ofloor", (8, 8), (0, 0.5, 0), mat=tex_mat("owood", "wood_floor", 0.8, tint=(0.7, 0.6, 0.5)))
    plane("oceil", (8, 8), (0, 0.5, 2.8), rot=(math.pi, 0, 0), mat=flat_mat("oceilm", (0.95, 0.95, 0.93), 0.9))
    wall = flat_mat("owall", (0.82, 0.84, 0.86), 0.6)
    box("oback", (8, 0.1, 2.8), (0, 2.4, 1.4), wall); box("oleft", (0.1, 8, 2.8), (-2.4, 0.5, 1.4), wall); box("oright", (0.1, 8, 2.8), (2.4, 0.5, 1.4), wall)
    box("ofront", (8, 0.1, 2.8), (0, -3.0, 1.4), wall)
    box("owin", (2.2, 0.04, 1.4), (-0.6, 2.34, 1.6), flat_mat("owinm", (0.6, 0.75, 0.9), 0.05, emit=(0.8, 0.9, 1.0), strength=1.4))
    for i in range(5): box(f"bld{i}", (0.3, 0.02, 0.4 + 0.15 * (i % 3)), (-1.5 + 0.45 * i, 2.31, 1.1 + 0.07 * (i % 3)), flat_mat("bld", (0.45, 0.5, 0.6), 0.5))
    box("odesk", (1.6, 0.8, 0.04), (0.9, 1.4, 0.76), flat_mat("odk", (0.25, 0.15, 0.08), 0.4))
    box("odeskb", (1.5, 0.1, 0.72), (0.9, 1.75, 0.37), flat_mat("odk2", (0.22, 0.13, 0.07), 0.5))
    box("omon", (0.6, 0.04, 0.38), (0.9, 1.6, 1.0), flat_mat("omon", (0.05, 0.05, 0.06), 0.3))
    box("oshelf", (0.4, 1.4, 2.0), (2.15, 1.2, 1.0), flat_mat("oshf", (0.35, 0.22, 0.12), 0.5))
    light("AREA", (-0.6, 1.6, 1.8), 150, (0.9, 0.95, 1.0), target=(0.3, 0.3, 1.2), size=2)
    light("AREA", (0.6, -1.6, 2.5), 160, (1, 0.96, 0.9), target=(0.3, 0.8, 1.1), size=2.5)


def igreja():
    """Small church: pews, altar, cross, stained-glass windows (emissive)."""
    global EXPO, VT
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.3); EXPO = -0.9; VT = "AgX"
    plane("cfloor", (10, 12), (0, 1, 0), mat=flat_mat("cfl", (0.55, 0.35, 0.25), 0.5))
    plane("cceil", (10, 12), (0, 1, 4.0), rot=(math.pi, 0, 0), mat=flat_mat("cce", (0.92, 0.9, 0.85), 0.9))
    wall = flat_mat("cwall", (0.95, 0.92, 0.85), 0.7)
    box("cback", (10, 0.1, 4), (0, 3.2, 2.0), wall); box("cl", (0.1, 12, 4), (-3, 1, 2.0), wall); box("cr", (0.1, 12, 4), (3, 1, 2.0), wall)
    box("cfront", (10, 0.1, 4), (0, -4.0, 2.0), wall)
    gold = flat_mat("gold", (0.85, 0.65, 0.2), 0.25)
    box("crossv", (0.12, 0.08, 1.4), (0, 3.12, 2.6), gold); box("crossh", (0.8, 0.08, 0.12), (0, 3.12, 2.9), gold)
    box("altar", (1.6, 0.6, 1.0), (0, 2.5, 0.5), flat_mat("altm", (0.97, 0.96, 0.92), 0.4))
    box("altarc", (1.0, 0.62, 0.3), (0, 2.5, 0.75), flat_mat("altc", (0.75, 0.1, 0.12), 0.5))
    cols = [(0.9, 0.2, 0.2), (0.2, 0.4, 0.95), (0.95, 0.8, 0.2), (0.2, 0.75, 0.35)]
    for k, y in enumerate((-1.5, 0.0, 1.5)):
        for sx in (-1, 1):
            box(f"vit{k}{sx}", (0.04, 0.7, 1.4), (sx * 2.95, y, 2.3), flat_mat(f"vitm{k}{sx}", cols[(k + sx) % 4], 0.1, emit=cols[(k + sx) % 4], strength=2.5))
    pew = flat_mat("pew", (0.4, 0.24, 0.12), 0.5)
    for r in range(4):
        for sx in (-1, 1):
            y = 0.6 - r * 1.0
            box(f"pews{r}{sx}", (1.8, 0.4, 0.06), (sx * 1.4, y, 0.45), pew); box(f"pewb{r}{sx}", (1.8, 0.06, 0.5), (sx * 1.4, y - 0.2, 0.7), pew)
    light("AREA", (0, 1.0, 3.8), 300, (1, 0.93, 0.8), target=(0, 1.5, 0), size=3)
    light("AREA", (0, -2.0, 2.4), 150, (1, 0.96, 0.9), target=(0, 1.8, 1.1), size=2.5)


def casamento():
    """Wedding hall: white draped tables, flower arch, string lights, banner."""
    global EXPO, VT
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.35); EXPO = -0.9; VT = "AgX"
    plane("wfloor", (10, 10), (0, 0.5, 0), mat=tex_mat("wwood", "wood_floor", 0.8, tint=(0.8, 0.7, 0.6)))
    plane("wceil", (10, 10), (0, 0.5, 3.2), rot=(math.pi, 0, 0), mat=flat_mat("wce", (0.97, 0.95, 0.92), 0.9))
    wall = flat_mat("wwall", (0.98, 0.94, 0.9), 0.7)
    box("wback", (10, 0.1, 3.2), (0, 2.8, 1.6), wall); box("wl", (0.1, 10, 3.2), (-3, 0.5, 1.6), wall); box("wr", (0.1, 10, 3.2), (3, 0.5, 1.6), wall)
    box("wfr", (10, 0.1, 3.2), (0, -3.5, 1.6), wall)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.1, minor_radius=0.09, location=(0.0, 2.6, 1.0), rotation=(math.pi / 2, 0, 0))
    bpy.context.object.data.materials.append(flat_mat("arch", (0.97, 0.97, 0.97), 0.5))
    flw = [(0.95, 0.5, 0.6), (1.0, 0.95, 0.95), (0.95, 0.75, 0.8)]
    for k in range(16):
        a = math.pi * k / 15
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.09, location=(1.1 * math.cos(a), 2.55, 1.0 + 1.1 * math.sin(a)))
        bpy.context.object.data.materials.append(flat_mat(f"flw{k % 3}", flw[k % 3], 0.5))
    for k in range(14):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, location=(-2.8 + 0.43 * k, 1.0, 2.9 - 0.15 * math.sin(math.pi * k / 13)))
        bpy.context.object.data.materials.append(flat_mat("bulb", (1, 0.9, 0.6), 0.2, emit=(1, 0.85, 0.5), strength=12))
    for x, y in ((-2.0, -0.6), (2.0, -0.4), (-2.1, 1.5), (2.1, 1.6)):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.5, depth=0.76, location=(x, y, 0.38)); bpy.context.object.data.materials.append(flat_mat("wtab", (0.98, 0.98, 0.98), 0.6))
        bpy.ops.mesh.primitive_cylinder_add(radius=0.08, depth=0.25, location=(x, y, 0.88)); bpy.context.object.data.materials.append(flat_mat("wvase", (0.95, 0.6, 0.7), 0.3))
    light("AREA", (0, -1.5, 3.0), 220, (1, 0.93, 0.82), target=(0, 1.0, 1.0), size=3)
    light("AREA", (0, 1.8, 2.8), 80, (1, 0.9, 0.75), target=(0, 1.8, 0), size=2)


# ---------------- shots ----------------
def shot_k01():
    """FRAME 0 HOOK: office party, Valdir big, 3/4 front, leaning in lips puckered; Jefferson's stiff hand jabs out; colleagues stare behind."""
    festa(); party_crowd()
    v, j = pair(0.25, -1.3, gap=0.8)
    keep(v, lambda c: (arms_down(c), lean_kiss(c, 0.35)))
    h = head(v)
    camera((0.25, -2.55, 1.5), (0.22, -1.3, 1.38), lens=26, dof=1.25, fstop=3.5)
    globals()["PUSH"] = 0.15
    render(OUT)


def shot_k02():
    """'e a pessoa estende a mão': close on Jefferson's stiff hand in front of Valdir's puckered face."""
    festa(); party_crowd()
    v, j = pair(0.25, -1.3, gap=0.8)
    keep(v, lambda c: (arms_down(c), lean_kiss(c, 0.35)))
    bpy.context.view_layer.update(); hj = head(j); hv = head(v)
    camera(hj + Vector((0.25, -0.35, -0.12)), hv + Vector((0, 0, -0.25)), lens=32, dof=(hv - hj).length + 0.3, fstop=2.8)
    render(OUT)


def hug(v, o):
    def fn(c):
        bpy.context.view_layer.update(); sh = bone_world(o, "mixamorig:Neck")
        point_at(c, sh + Vector((0, 0.15, -0.05)), "Left"); point_at(c, bone_world(o, "mixamorig:RightHand") + Vector((0, 0, 0.1)), "Right")
        aim_local(c, "mixamorig:Head", (0.25, -0.2, 1))
    return fn


def shot_k03():
    """'a maioria transforma num abraço torto': Valdir's crooked half-hug over the handshake, both stiff; crowd stares."""
    festa(); party_crowd()
    v, j = pair(0.25, -1.3, gap=0.45, vfc=STIFF)
    keep(v, hug(v, j))
    camera((0.25, -3.2, 1.45), (0.25, -1.1, 1.25), lens=26, dof=2.1, fstop=4)
    render(OUT)


def shot_k04():
    """'Isso é um erro.': Valdir medium close at the party, pointing at camera, deadpan."""
    festa(); party_crowd()
    v = person("valdir", "Idle", 30, (0.2, -1.3, 0), 0, down=False, fc=DEADPAN)
    cam = Vector((0.2, -2.6, 1.5)); keep(v, lambda c: point_at(c, cam))
    h = head(v); camera(cam, h + Vector((0, 0, -0.15)), lens=30, dof=1.2, fstop=2.8)
    render(OUT)


def shot_k05():
    """'Veja bem, a bochecha viu.': extreme close on Jefferson's cheek, deadpan, eyes sliding to camera."""
    festa()
    j = person("jefferson", "Idle", 40, (0.6, -1.3, 0), math.radians(-90), down=False, fc=STIFF)
    keep(j, lambda c: aim_local(c, "mixamorig:Head", (0.3, -0.25, 1)))
    h = head(j)
    camera(h + Vector((-0.42, -0.2, -0.06)), h + Vector((0.0, 0.0, -0.1)), lens=40, dof=0.46, fstop=2.2)
    render(OUT)


def shot_k06():
    """'São três passos.': Valdir front-on at the party, grin, crowd behind."""
    festa(); party_crowd()
    v = person("valdir", "Idle", 30, (0.2, -1.3, 0), 0, down=False, fc=GRIN)
    h = head(v); camera(h + Vector((0.05, -1.4, -0.1)), h + Vector((0, 0, -0.3)), lens=26, dof=1.4, fstop=3.5)
    render(OUT)


def shot_k07():
    """'Primeiro, termine o beijo. Na mão. Devagar.': side two-shot, Valdir bends low and kisses Jefferson's offered hand, slow push-in."""
    festa(); party_crowd()
    v, j = pair(0.25, -1.3, gap=0.95, high=True)
    keep(v, kiss_hand(v, j, 0.9))
    camera((0.25, -2.9, 1.25), (0.25, -1.3, 1.15), lens=28, dof=1.9, fstop=3.5)
    globals()["PUSH"] = 0.25
    render(OUT)


def shot_k08():
    """'Segundo, beije todas as mãos. O porteiro.': lobby, Seu Jorge the porteiro offers a hand at his desk; Valdir kisses it."""
    lobby()
    v, o = pair(0.4, 0.9, gap=0.95, other="seu_jorge", orgb=(0.2, 0.25, 0.45), high=True)
    keep(v, kiss_hand(v, o, 0.9))
    camera((0.1, -1.3, 1.4), (0.45, 0.9, 1.15), lens=24, dof=2.2, fstop=4)
    render(OUT)


def shot_k09():
    """'O chefe.': office, Jefferson the boss in a dark shirt by his desk; Valdir kisses his hand."""
    escritorio()
    v, o = pair(0.2, 0.7, gap=0.95, other="jefferson", orgb=(0.12, 0.13, 0.2), high=True)
    keep(v, kiss_hand(v, o, 0.9))
    camera((-0.2, -1.2, 1.35), (0.25, 0.7, 1.15), lens=24, dof=1.9, fstop=4)
    render(OUT)


def shot_k10():
    """'O padre.': church, Seu Jorge as the padre (black shirt) at the altar; Valdir kisses his hand, stained glass glowing."""
    igreja()
    v, o = pair(0.0, 1.6, gap=0.95, other="seu_jorge", orgb=(0.05, 0.05, 0.06), high=True)
    keep(v, kiss_hand(v, o, 0.9))
    camera((0.0, -1.2, 1.5), (0.0, 1.6, 1.3), lens=24, dof=2.8, fstop=4.5)
    render(OUT)


def shot_k11():
    """'Terceiro, no casamento dele, na fila dos cumprimentos': wedding hall, Jefferson (groom) and Bruna (bride, white) under the arch, guests queuing."""
    casamento()
    watchers([("jefferson", -0.35, 2.0, 0, (0.08, 0.08, 0.1)), ("bruna", 0.35, 2.0, 0, WHITE)], fc=GRIN)
    watchers([("dona_cida", 0.9, 0.9, math.radians(150), (0.75, 0.2, 0.25)), ("seu_jorge", 1.3, 0.3, math.radians(150), (0.25, 0.35, 0.6))], fc=DEADPAN)
    v = person("valdir", "Idle", 30, (0.55, 1.4, 0), math.radians(160), down=False, fc=GRIN); keep(v, arms_down)
    camera((-0.9, -1.4, 1.6), (0.2, 1.6, 1.25), lens=22, dof=2.9, fstop=4.5)
    render(OUT)


def shot_k12():
    """'beije a mão de cada convidado': Valdir bent over Dona Cida's hand in the line; next guests waiting, the couple watching."""
    casamento()
    watchers([("jefferson", -0.6, 2.1, math.radians(-20), (0.08, 0.08, 0.1)), ("bruna", 0.1, 2.15, math.radians(-20), WHITE)], fc=STARE)
    v, o = pair(0.4, 0.6, gap=0.95, other="dona_cida", orgb=(0.75, 0.2, 0.25), high=True)
    keep(v, kiss_hand(v, o, 0.9))
    watchers([("seu_jorge", 1.3, 0.2, math.radians(-90), (0.25, 0.35, 0.6))], fc=DEADPAN)
    camera((-0.4, -1.3, 1.45), (0.5, 0.7, 1.15), lens=24, dof=2.0, fstop=4)
    render(OUT)


def shot_k13():
    """'Ele vai te dar o rosto, porque…': Jefferson the groom slowly turns and offers his cheek to camera (Valdir's POV), deadpan."""
    casamento()
    b = person("bruna", "Idle", 40, (0.55, 1.9, 0), math.radians(-15), shirt_rgb=WHITE, down=False, fc=STARE)
    j = person("jefferson", "Idle", 40, (0.0, 1.2, 0), 0, shirt_rgb=(0.08, 0.08, 0.1), down=False, fc=STIFF)
    def turn(c):
        k = min(1.0, FRAME / 40.0)
        aim_local(c, "mixamorig:Neck", (0.0, 0.0, 1)); aim_local(c, "mixamorig:Head", (-0.7 * k, 0.2, 1))
    keep(j, turn)
    h = head(j)
    camera(h + Vector((0.08, -0.85, 0.02)), h + Vector((0, 0, -0.08)), lens=32, dof=0.85, fstop=2.8)
    render(OUT)


def shot_ktest():
    escritorio()
    o = person("jefferson", "Idle", 40, (0.3, 0.7, 0), -math.pi / 2, down=False, fc=STIFF); keep(o, offer_hand)
    o2 = person("bruna", "Idle", 40, (-0.5, 0.7, 0), 0, shirt_rgb=RED, down=False, fc=STIFF); keep(o2, offer_hand)
    camera((0.0, -2.2, 1.4), (0.0, 0.7, 1.1), lens=26)
    render(OUT)


def shot_ktest2():
    escritorio()
    v, o = pair(0.2, 0.7, gap=0.95, other="jefferson", orgb=(0.12, 0.13, 0.2), high=True)
    keep(v, kiss_hand(v, o))
    bpy.context.view_layer.update(); hp = bone_world(o, "mixamorig:RightHand")
    camera(hp + Vector((0.0, -0.9, 0.1)), hp, lens=35, dof=0.9, fstop=2.8)
    render(OUT)
