# EP17 "pai": you call your boss "pai" in the meeting. Rival look (see RIVAL.md): bright daylight, saturated flat colours,
# straight-on eye-level cameras (35-50 mm), step 3 at city scale. exec'd by shot.py after ep16.py. Shots shot_q01..q16.
T17 = ROOT + "/ep17_pai/tex"
SAT = dict(white=(0.95, 0.95, 0.95), floor=(0.82, 0.83, 0.86), navy=(0.05, 0.12, 0.35), red=(0.85, 0.08, 0.1),
           yellow=(0.98, 0.75, 0.05), blue=(0.1, 0.4, 0.9), green=(0.1, 0.65, 0.3), pink=(1.0, 0.18, 0.48), orange=(1.0, 0.45, 0.05),
           teal=(0.05, 0.7, 0.75), cream=(0.98, 0.92, 0.78))
BOSS_TIE = (0.75, 0.05, 0.1)
BOSS_SHIRT = (0.45, 0.65, 0.95)
HEADQ = {}


def bright(expo=-1.5, sun=4.0):
    """The rival's look: clean cartoon-blue sky, strong sun, no AgX wash."""
    global EXPO, VT; EXPO = expo; VT = "Standard"
    sky_backdrop(world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 1.0, rot=math.radians(40)))
    light("SUN", (5, -6, 10), sun, (1.0, 0.96, 0.9), target=(0, 0, 0), size=1.5)


def head_yaw(c, deg, nod=0.0):
    """Turn the head (absolute, safe to call every frame)."""
    pb = c["arm"].pose.bones["mixamorig:Head"]; pb.rotation_mode = "QUATERNION"
    k = c["arm"].name
    if k not in HEADQ: HEADQ[k] = pb.rotation_quaternion.copy()
    pb.rotation_quaternion = Quaternion((0, 1, 0), math.radians(deg)) @ Quaternion((1, 0, 0), math.radians(nod)) @ HEADQ[k]


def ramp(f0, f1):
    return max(0.0, min(1.0, (FRAME - f0) / max(1, f1 - f0)))


def tower(x, y, w, d, h, rgb, name="tw"):
    """Flat toy-city tower with window bands."""
    box(name, (w, d, h), (x, y, h / 2), flat_mat(name + "m", rgb, 0.6))
    glass = flat_mat("twglass", (0.55, 0.75, 0.95), 0.15, emit=(0.6, 0.8, 1.0), strength=0.25)
    for k in range(int(h / 3.2)):
        box(name + "w", (w + 0.04, d + 0.04, 1.1), (x, y, 1.8 + k * 3.2), glass)


def skyline(y0=-22, side=1):
    """Ring of colourful towers seen through the windows / from above."""
    R = random.Random(17)
    cols = [SAT["cream"], (0.95, 0.6, 0.5), (0.6, 0.8, 0.95), (0.98, 0.85, 0.45), (0.75, 0.9, 0.75), (0.9, 0.9, 0.92)]
    for i in range(14):
        x = -26 + i * 4.2 + R.uniform(-0.8, 0.8)
        tower(x, y0 * side - R.uniform(0, 8) * side, R.uniform(3, 4), R.uniform(3, 5), R.uniform(8, 30), cols[i % len(cols)], f"sk{i}")
    plane("skyground", (120, 60), (0, y0 * side - 10 * side, -0.05), mat=flat_mat("sgnd", (0.55, 0.6, 0.55), 0.9))


def seat_side(name, x, y, rot_z, rgb=None, fc=None):
    chair(x, y, rot_z)
    ch = person(name, "SittingChair", 30, (x, y, 0), rot_z, down=False, shirt_rgb=rgb, fc=fc)
    sit_at(ch, (x, y, 0.47)); lap_arms(ch)
    return ch


def office(logo=False, colleagues=True, valdir=True, boss=True):
    """Bright meeting room: white walls, light floor, long white table, glass wall at -Y onto a skyline, screen at +Y."""
    bright(-1.55)
    plane("ofloor", (12, 12), (0, 1, 0), mat=flat_mat("ofl", SAT["floor"], 0.4))
    plane("oceil", (12, 12), (0, 1, 3.0), rot=(math.pi, 0, 0), mat=flat_mat("oce", (0.96, 0.96, 0.96), 0.9))
    wall = flat_mat("owall", (0.97, 0.97, 0.96), 0.7)
    for sx in (-1, 1): box("oside", (0.1, 6.2, 3.0), (sx * 3.0, 0.9, 1.5), wall)
    box("oback", (6.2, 0.1, 3.0), (0, 3.9, 1.5), wall)
    accent = flat_mat("oacc", SAT["blue"], 0.5)
    for sx in (-1, 1): box("ostripe", (0.11, 6.2, 0.25), (sx * 2.99, 0.9, 1.1), accent)
    # glass wall: thin mullions only, the skyline does the rest
    frame = flat_mat("omull", (0.2, 0.22, 0.25), 0.3)
    for x in (-3, -1.5, 0, 1.5, 3): box("mull", (0.06, 0.06, 3.0), (x, -2.2, 1.5), frame)
    box("mullh", (6.1, 0.06, 0.06), (0, -2.2, 0.05), frame); box("mullt", (6.1, 0.06, 0.06), (0, -2.2, 2.97), frame)
    skyline(-12)
    # screen with the Q3 chart on the back wall
    box("tv", (2.1, 0.06, 1.2), (0, 3.83, 1.65), flat_mat("tvb", (0.05, 0.05, 0.06), 0.3))
    sc = card("slide", f"{T17}/slide.png", 1.95, (0, 3.79, 1.65), (math.pi / 2, 0, 0), emit=0.6)
    if logo:
        card("logo", f"{T17}/logo_wall.png", 2.6, (0, 3.84, 2.6), (math.pi / 2, 0, 0), emit=0.2)
    # table
    top = flat_mat("otable", (0.98, 0.98, 0.98), 0.25); leg = flat_mat("oleg", (0.15, 0.15, 0.16), 0.3)
    soft_box("table", (1.3, 3.4, 0.06), (0, 1.0, 0.75), top, 0.02, 1)
    for ly in (-0.4, 2.4): box("tleg", (1.0, 0.08, 0.72), (0, ly, 0.36), leg)
    for i, y in enumerate((0.0, 1.0, 2.0)):
        for sx in (-1, 1): box("laptop", (0.32, 0.22, 0.015), (sx * 0.38, y, 0.79), flat_mat("lap", (0.75, 0.77, 0.8), 0.3))
    light("AREA", (0, 1.0, 2.9), 260, (1, 0.98, 0.95), target=(0, 1.0, 0), size=4)
    light("AREA", (0, -1.8, 2.0), 150, (1, 0.98, 0.95), target=(0, 1.0, 1.0), size=3)
    light("AREA", (0, 3.4, 2.2), 120, (1, 0.98, 0.95), target=(0, -1.0, 1.2), size=3)
    P = {}
    if colleagues:
        L = [("bruna", None, 0.0), ("jefferson", None, 1.0), ("dona_cida", SAT["teal"], 2.0)]
        Rr = [("seu_jorge", SAT["orange"], 0.0), ("bruna", SAT["green"], 1.0), ("jefferson", SAT["blue"], 2.0)]
        for n, rgb, y in L: P[f"L{y}"] = seat_side(n, -0.85, y, math.pi / 2, rgb, STARE)
        for n, rgb, y in Rr: P[f"R{y}"] = seat_side(n, 0.85, y, -math.pi / 2, rgb, STARE)
    if boss:
        P["boss"] = person("seu_jorge", None, 30, (1.15, 2.85, 0), 0.25, shirt_rgb=BOSS_SHIRT, fc=STARE)
    if valdir:
        P["valdir"] = person("valdir", None, 30, (0.0, -1.1, 0), math.pi, fc=DEADPAN)
    return P


def turn_to_valdir(P, f0=4, f1=14, full=False):
    """Seated heads snap round to Valdir at the -Y end."""
    for k, c in P.items():
        if k[0] in "LR":
            sgn = 1 if k[0] == "L" else -1
            keep(c, lambda c_, s=sgn: head_yaw(c_, s * 55 * (1.0 if full else ramp(f0, f1))))


def frame0(full=False):
    P = office()
    v, b = P["valdir"], P["boss"]
    keep(v, lambda c: (hey_hand(c), head_yaw(c, 0, -4)))        # mid-sentence, hand up: "...pai"
    face(v, dict(DEADPAN, jawOpen=0.18))
    turn_to_valdir(P, full=full)
    camera((0.0, 3.55, 1.5), (0.0, -1.0, 1.25), lens=30, dof=4.6, fstop=8)
    globals()["PUSH"] = 0.05
    return P


# ---------------- shots ----------------
# cuts: 0 2.5 5.5 6.58 7.73 9.33 10.39 12.06 13.43 15.03 16.38 17.35 19.07 21.01 23.11 24.81 | 25.6
def shot_q01():
    """FRAME 0 HOOK: bright meeting room, Valdir at the end of the table, hand up mid-sentence; the whole table snaps round."""
    frame0(); render(OUT)


def shot_q02():
    """'a maioria tosse e continua': medium on Valdir, fist to mouth, skyline behind."""
    P = office(colleagues=False, boss=False)
    v = P["valdir"]; keep(v, cough)
    camera((0.0, 0.9, 1.45), (0.0, -1.1, 1.4), lens=40, dof=2.0, fstop=4)
    render(OUT)


def shot_q03():
    """'Erro.': big face, straight-on."""
    P = office(colleagues=False, boss=False)
    v = P["valdir"]; face(v, DEADPAN)
    h = head(v); camera(h + Vector((0, 0.95, 0)), h + Vector((0, 0, -0.04)), lens=50, dof=0.95, fstop=2.8)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_q04():
    """'A sala inteira ouviu.': across the table, three colleagues frozen, staring at Valdir."""
    P = office(valdir=False, boss=False)
    turn_to_valdir(P, full=True)
    camera((0.0, -0.45, 1.2), (0.0, 1.2, 1.05), lens=24, dof=1.6, fstop=6)
    render(OUT)


def shot_q05():
    """'A solução tem três etapas.': Valdir centred full body at the glass wall, city behind."""
    bright(-1.55)
    plane("ofloor", (12, 12), (0, 1, 0), mat=flat_mat("ofl", SAT["floor"], 0.4))
    frame = flat_mat("omull", (0.2, 0.22, 0.25), 0.3)
    for x in (-3, -1.5, 0, 1.5, 3): box("mull", (0.06, 0.06, 3.0), (x, -2.2, 1.5), frame)
    skyline(-12)
    v = person("valdir", None, 30, (0.0, -1.5, 0), math.pi, fc=DEADPAN)
    keep(v, lambda c: (aim_local(c, "mixamorig:RightArm", (-0.35, -0.5, -0.4)), aim_local(c, "mixamorig:RightForeArm", (-0.05, -0.3, 1)),
                       aim_local(c, "mixamorig:RightHand", (-0.05, -0.2, 1))))   # three fingers up-ish
    light("AREA", (0, 1.5, 2.5), 200, (1, 0.98, 0.95), target=(0, -1.5, 1.0), size=3)
    camera((0.0, 2.2, 1.2), (0.0, -1.5, 1.0), lens=35, dof=3.7, fstop=6)
    render(OUT)


def shot_q06():
    """'Primeiro, assuma.': two-shot at the glass, Valdir takes the boss's hand; boss frozen."""
    bright(-1.55)
    plane("ofloor", (12, 12), (0, 1, 0), mat=flat_mat("ofl", SAT["floor"], 0.4))
    frame = flat_mat("omull", (0.2, 0.22, 0.25), 0.3)
    for x in (-3, -1.5, 0, 1.5, 3): box("mull", (0.06, 0.06, 3.0), (x, -2.2, 1.5), frame)
    skyline(-12)
    v = person("valdir", None, 30, (-0.26, -1.4, 0), math.pi, fc=DEADPAN)
    b = person("seu_jorge", None, 30, (0.26, -1.4, 0), math.pi, shirt_rgb=BOSS_SHIRT, fc=STARE)
    hold = Vector((0.0, -1.28, 0.86))
    keep(v, lambda c: hand_to(c, "Right", hold, (0, -0.2, -1)))   # facing +Y: his right is +X
    keep(b, lambda c: (hand_to(c, "Left", hold, (0, -0.2, -1)), head_yaw(c, 25)))
    light("AREA", (0, 1.5, 2.5), 200, (1, 0.98, 0.95), target=(0, -1.4, 1.0), size=3)
    camera((0.0, 1.5, 1.45), (0.0, -1.4, 1.2), lens=38, dof=2.9, fstop=5)
    render(OUT)


def car(x, y, rgb, rot=0.0, name="car"):
    """Toy car: rounded body, cabin, black wheels."""
    root = bpy.data.objects.new(name, None); scn.collection.objects.link(root)
    body = flat_mat(name + "b", rgb, 0.3); dark = flat_mat("tyre", (0.03, 0.03, 0.03), 0.8)
    gl = flat_mat("cglass", (0.25, 0.35, 0.45), 0.1)
    parts = [soft_box(name + "body", (1.75, 4.0, 0.6), (0, 0, 0.55), body, 0.12, 1),
             soft_box(name + "cab", (1.55, 2.0, 0.55), (0, 0.2, 1.08), gl, 0.12, 1)]
    for wx in (-0.85, 0.85):
        for wy in (-1.3, 1.3):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.33, depth=0.25, location=(wx, wy, 0.33), rotation=(0, math.pi / 2, 0))
            w = bpy.context.object; w.data.materials.append(dark); parts.append(w)
    for p in parts: p.parent = root
    root.location = (x, y, 0); root.rotation_euler.z = rot
    return root


def car_park():
    bright(-1.45)
    plane("cpark", (80, 80), (0, 10, 0), mat=flat_mat("asph", (0.32, 0.33, 0.36), 0.9))
    line = flat_mat("cline", (0.97, 0.97, 0.95), 0.6)
    cols = [SAT["red"], SAT["yellow"], SAT["blue"], SAT["green"], SAT["teal"], SAT["orange"], SAT["pink"], (0.95, 0.95, 0.95)]
    for side, x0 in ((-1, -3.2), (1, 3.2)):
        for k in range(9):
            y = -2 + k * 2.7
            box("bay", (2.6, 0.08, 0.01), (x0, y - 1.35, 0.006), line)
            if k != 3 or side == 1: car(x0, y, cols[(k * 3 + side) % len(cols)], math.pi / 2, f"car{side}{k}")
    skyline(30, 1)


def shot_q07():
    """'Segure a mão dele no estacionamento.': hand in hand walking straight at the camera between rows of colourful cars."""
    car_park()
    v = walker("valdir", 6, (-0.26, 5.0, 0), 0, fc=DEADPAN)
    b = walker("seu_jorge", 20, (0.26, 5.0, 0), 0, fc=STARE, rgb=(0.92, 0.93, 0.98))
    def link(c, side):
        bpy.context.view_layer.update()
        mid = (bone_world(v, "mixamorig:Hips") + bone_world(b, "mixamorig:Hips")) / 2 + Vector((0, -0.05, -0.12))
        hand_to(c, side, mid, (0, -0.2, -1))
    keep(v, lambda c: link(c, "Left")); keep(b, lambda c: link(c, "Right"))
    camera((0.0, -1.2, 1.4), (0.0, 5.0, 1.0), lens=40, dof=6.2, fstop=8)
    globals()["PUSH"] = 0.0
    render(OUT)


def shot_q08():
    """'Pergunte se já tá chegando.': through the windscreen: boss driving, Valdir in the back leaning between the seats."""
    car_park()
    seat = flat_mat("cseat", (0.12, 0.12, 0.14), 0.7); body = flat_mat("mycar", SAT["red"], 0.3)
    box("cfloor", (1.7, 3.0, 0.3), (0, 0.6, 0.25), body)
    for sx in (-1, 1):
        box("cdoor", (0.08, 3.0, 0.55), (sx * 0.85, 0.6, 0.6), body)
    box("chood", (1.7, 1.4, 0.35), (0, -1.6, 0.6), body)
    for (x, y) in ((-0.38, 0.1), (0.38, 0.1)):
        box("fseat", (0.5, 0.5, 0.12), (x, y, 0.5), seat); box("fback", (0.5, 0.1, 0.7), (x, y + 0.3, 0.85), seat)
    box("rseat", (1.5, 0.5, 0.12), (0, 1.25, 0.5), seat); box("rback", (1.5, 0.1, 0.7), (0, 1.55, 0.85), seat)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.14, minor_radius=0.02, location=(-0.38, -0.2, 0.82), rotation=(math.radians(65), 0, 0))
    bpy.context.object.data.materials.append(seat)
    box("roof", (1.7, 1.8, 0.06), (0, 0.6, 1.62), body)
    for sx in (-1, 1): box("pillar", (0.06, 0.06, 0.75), (sx * 0.82, -0.32, 1.25), body)
    b = person("seu_jorge", "SittingChair", 30, (-0.38, 0.1, 0), 0, down=False, shirt_rgb=BOSS_SHIRT, fc=STARE)
    sit_at(b, (-0.38, 0.12, 0.56))
    keep(b, lambda c: (hand_to(c, "Left", Vector((-0.26, -0.2, 0.86))), hand_to(c, "Right", Vector((-0.5, -0.2, 0.86))), head_yaw(c, -8)))
    v = person("valdir", "SittingChair", 30, (0.12, 1.2, 0), 0, down=False, fc=dict(DEADPAN, jawOpen=0.15))
    sit_at(v, (0.12, 1.15, 0.56)); v["root"].location += Vector((0, -0.38, 0)); v["root"].rotation_euler.x = math.radians(-14)
    lap_arms(v)
    light("AREA", (0, -2.0, 1.6), 120, (1, 0.98, 0.95), target=(0, 0.6, 1.0), size=2)
    camera((0.0, -2.4, 1.32), (0.0, 0.7, 1.05), lens=35, dof=2.9, fstop=4)
    render(OUT)


def yellow_house(door_open=True):
    bright(-1.45)
    plane("lawn", (60, 60), (0, 10, 0), mat=flat_mat("lawn", (0.3, 0.7, 0.25), 0.9))
    box("walk", (1.4, 4, 0.02), (0, 0.0, 0.01), flat_mat("walkm", (0.85, 0.83, 0.78), 0.8))
    wallm = flat_mat("yhw", SAT["yellow"], 0.7); trim = flat_mat("yht", (0.98, 0.98, 0.98), 0.5)
    box("yhouse_l", (3.0, 0.3, 3.0), (-2.2, 2.2, 1.5), wallm); box("yhouse_r", (3.0, 0.3, 3.0), (2.2, 2.2, 1.5), wallm)
    box("yhouse_t", (1.4, 0.3, 0.8), (0, 2.2, 2.6), wallm)
    box("roof", (7.6, 4.0, 0.25), (0, 3.6, 3.1), flat_mat("roofr", (0.75, 0.2, 0.12), 0.7))
    box("dframe", (1.5, 0.32, 0.1), (0, 2.2, 2.2), trim)
    box("door", (0.95, 0.06, 2.1), (-0.68 if door_open else 0, 1.75 if door_open else 2.2, 1.05), flat_mat("doorm", SAT["blue"], 0.4),
        rot=(0, 0, math.radians(80) if door_open else 0))
    box("inside", (1.4, 0.1, 2.2), (0, 3.2, 1.1), flat_mat("ins", (0.25, 0.22, 0.2), 0.9))
    for x in (-2.2, 2.2): box("win", (1.0, 0.33, 1.0), (x, 2.2, 1.7), flat_mat("ywin", (0.55, 0.75, 0.95), 0.1, emit=(0.6, 0.8, 1.0), strength=0.3))
    model("island_tree_01", (-5.0, 3.5, 0), 0.4, 1.0); model("island_tree_01", (5.5, 4.0, 0), 1.4, 1.0)


def shot_q09():
    """'Segundo, mude pra casa dele.': Valdir with a suitcase at the yellow house; the boss in the doorway."""
    yellow_house()
    b = person("seu_jorge", None, 30, (0.1, 2.1, 0), 0, shirt_rgb=BOSS_SHIRT, fc=STARE)
    v = person("valdir", None, 30, (-0.55, 1.0, 0), 0, fc=DEADPAN)
    box("suitcase", (0.5, 0.22, 0.65), (-0.95, 0.95, 0.35), flat_mat("suit", SAT["orange"], 0.4))
    keep(v, lambda c: hand_to(c, "Right", Vector((-0.92, 0.95, 0.72)), (0, 0, -1)))
    keep(b, lambda c: head_yaw(c, 28))
    camera((0.0, -2.6, 1.4), (-0.1, 1.4, 1.15), lens=35, dof=3.9, fstop=6)
    render(OUT)


def kitchen():
    bright(-1.55)
    plane("kfloor", (10, 10), (0, 1, 0), mat=flat_mat("kfl", (0.92, 0.9, 0.86), 0.5))
    box("kback", (8, 0.1, 3.0), (0, 1.6, 1.5), flat_mat("kwall", (0.55, 0.82, 0.78), 0.7))
    box("kcounter", (2.6, 0.6, 0.9), (-1.9, 1.25, 0.45), flat_mat("kcab", (0.98, 0.98, 0.98), 0.5))
    box("kctop", (2.65, 0.65, 0.05), (-1.9, 1.25, 0.92), flat_mat("kct", (0.3, 0.3, 0.32), 0.3))
    fr = soft_box("fridge", (0.8, 0.7, 1.9), (0.9, 1.2, 0.95), flat_mat("frm", (0.97, 0.97, 0.97), 0.25), 0.04, 1)
    box("fhandle", (0.04, 0.05, 0.5), (0.58, 0.84, 1.2), flat_mat("fh", (0.6, 0.6, 0.62), 0.2))
    for i, (x, z) in enumerate(((0.75, 1.5), (1.1, 1.45), (0.75, 1.0), (1.1, 0.95))):
        card(f"draw{i}", f"{T17}/draw{i}.png", 0.3, (x, 0.84, z), (math.pi / 2, 0, math.radians(i * 4 - 6)))
    box("win", (1.2, 0.12, 0.9), (-1.9, 1.56, 1.8), flat_mat("kwin", (0.6, 0.8, 1.0), 0.1, emit=(0.7, 0.85, 1.0), strength=0.6))
    light("AREA", (0, -1.5, 2.6), 220, (1, 0.98, 0.95), target=(0, 1.0, 1.0), size=3)


def shot_q10():
    """'Desenhos na geladeira.': the fridge covered in crayon drawings of PAI; Valdir sticks on the last one, proud."""
    kitchen()
    v = person("valdir", None, 30, (0.1, 0.55, 0), -0.35, fc=dict(GRIN, jawOpen=0.1))
    keep(v, lambda c: hand_to(c, "Left", Vector((0.72, 0.82, 1.45)), (0, 0.3, 1)))
    camera((0.35, -1.6, 1.35), (0.55, 1.0, 1.2), lens=35, dof=2.6, fstop=5)
    render(OUT)


def shot_q11():
    """'Peça mesada.': kitchen two-shot, Valdir's open palm held out to the boss."""
    kitchen()
    v = person("valdir", None, 30, (-0.36, 0.6, 0), math.radians(-60), fc=DEADPAN)
    b = person("seu_jorge", None, 30, (0.38, 0.65, 0), math.radians(55), shirt_rgb=BOSS_SHIRT, fc=STARE)
    keep(v, lambda c: hand_to(c, "Left", Vector((0.02, 0.5, 1.0)), (0, -0.2, -1)))
    camera((0.0, -2.5, 1.45), (0.0, 0.6, 1.2), lens=35, dof=3.1, fstop=5)
    render(OUT)


def shot_q12():
    """'Terceiro, compre a empresa.': Valdir at the boss's desk slapping down the contract, big VENDIDO; boss behind, frozen."""
    office(colleagues=False, valdir=False, boss=False)
    desk = flat_mat("desk", (0.35, 0.2, 0.1), 0.4)
    box("bdesk", (1.6, 0.8, 0.06), (0, -0.2, 0.75), desk); box("bdeskf", (1.6, 0.06, 0.72), (0, -0.58, 0.36), desk)
    card("contract", f"{T17}/contract.png", 0.42, (0.05, -0.32, 0.785), (0, 0, math.radians(-8)))
    v = person("valdir", None, 30, (0.0, 0.55, 0), 0, fc=dict(DEADPAN, browDownLeft=0.5, browDownRight=0.5))
    b = person("seu_jorge", None, 30, (0.6, 1.1, 0), 0, shirt_rgb=BOSS_SHIRT, fc=dict(STARE, jawOpen=0.25))
    keep(v, lambda c: (hand_to(c, "Right", Vector((-0.05, -0.32, 0.8)), (0, -0.3, -1)), hand_to(c, "Left", Vector((0.22, -0.28, 0.8)), (0, -0.3, -1))))
    camera((0.35, -1.95, 1.5), (0.1, 0.5, 1.15), lens=30, dof=2.5, fstop=5)
    render(OUT)


def city(n_extra=20):
    bright(-1.35, sun=4.5)
    plane("cground", (220, 220), (0, 0, 0), mat=flat_mat("cgr", (0.45, 0.47, 0.5), 0.9))
    for x in range(-60, 61, 20): box("road", (6, 220, 0.02), (x + 10, 0, 0.01), flat_mat("croad", (0.25, 0.25, 0.27), 0.9))
    R = random.Random(5)
    cols = [SAT["cream"], (0.95, 0.6, 0.5), (0.6, 0.8, 0.95), (0.98, 0.85, 0.45), (0.75, 0.9, 0.75), (0.9, 0.9, 0.92), SAT["teal"]]
    for i in range(-3, 4):
        for j in range(-1, 5):
            if (i, j) in ((0, 0), (0, -1)): continue
            tower(i * 20 + R.uniform(-2, 2), j * 18 + R.uniform(-2, 2), R.uniform(6, 10), R.uniform(6, 10), R.uniform(10, 45), cols[(i + j) % len(cols)], f"ct{i}{j}")


def shot_q13():
    """'Troque o letreiro do prédio: Pai e Filho.': aerial on the HQ tower, a crane swaps SILVA & CIA for giant pink PAI & FILHO."""
    city()
    tower(0, 0, 12, 10, 60, (0.92, 0.94, 0.98), "hq")
    old = card("sign_old", f"{T17}/sign_old.png", 10, (0, -5.08, 56.5), (math.pi / 2, 0, 0), emit=0.3)
    new = card("sign_new", f"{T17}/sign_new.png", 10.5, (0, -5.6, 72), (math.pi / 2, 0, 0), emit=0.6)
    y = flat_mat("crane", SAT["yellow"], 0.5)
    box("cmast", (1.0, 1.0, 80), (-9, -9, 40), y); box("cjib", (26, 0.8, 0.8), (2, -9, 79.5), y)
    cable = box("cable", (0.08, 0.08, 1.0), (0, -5.6, 76), flat_mat("cab", (0.1, 0.1, 0.1), 0.5))
    v = person("valdir", None, 30, (2.5, -3.5, 60.0), 0, fc=GRIN)
    keep(v, lambda c: both_up(c))
    def drop(c):
        k = ramp(0, 45); k = k * k * (3 - 2 * k)
        new.location.z = 72 - 15.2 * k; old.location.z = 56.5 - 60 * ramp(8, 14) if FRAME > 8 else 56.5
        old.location.y = -5.08 if FRAME < 8 else -4.0
        cable.scale.z = max(0.1, 79 - new.location.z - 3); cable.location.z = (79 + new.location.z + 3) / 2
    keep(v, drop)
    camera((14, -42, 52), (0, 0, 56), lens=40, dof=None)
    globals()["PUSH"] = 0.15
    render(OUT)


def shot_q14():
    """'Chame a firma inteira pro Dia dos Pais.': high over the plaza, the whole staff below a giant FELIZ DIA DOS PAIS banner."""
    city()
    tower(0, 14, 12, 10, 60, (0.92, 0.94, 0.98), "hq")
    card("sign_new", f"{T17}/sign_new.png", 10.5, (0, 8.92, 56.5), (math.pi / 2, 0, 0), emit=0.6)
    box("plaza", (26, 20, 0.05), (0, -1, 0.03), flat_mat("plz", (0.88, 0.85, 0.8), 0.8))
    box("stage", (6, 2.5, 0.8), (0, 7.2, 0.4), flat_mat("stg", SAT["navy"], 0.5))
    card("banner", f"{T17}/banner.png", 9, (0, 8.6, 3.4), (math.pi / 2, 0, 0), emit=0.2)
    for x in (-4.4, 4.4): box("bpole", (0.12, 0.12, 4.2), (x, 8.6, 2.1), flat_mat("pole", (0.1, 0.1, 0.1), 0.4))
    v = person("valdir", None, 30, (-0.5, 7.0, 0.8), 0, fc=GRIN); keep(v, lambda c: both_up(c))
    b = person("seu_jorge", None, 30, (0.5, 7.0, 0.8), 0, shirt_rgb=BOSS_SHIRT, fc=STARE)
    bases = [clip("bruna", "Clapping", 5, (0, 0, -50), math.pi), clip("jefferson", "Clapping", 15, (0, 0, -50), math.pi)]
    cols = [SAT["red"], SAT["blue"], SAT["yellow"], SAT["green"], SAT["teal"], SAT["orange"], SAT["pink"], (0.95, 0.95, 0.95)]
    R = random.Random(9); k = 0
    for row in range(5):
        for col in range(8):
            g = clone_char(bases[k % 2], Vector((-5.6 + col * 1.6 + R.uniform(-0.3, 0.3), 3.6 - row * 1.4 + R.uniform(-0.2, 0.2), 0)), math.pi)
            recolour(g, cols[k % len(cols)]); k += 1
    camera((0.0, -14.0, 10.5), (0.0, 4.5, 1.5), lens=35, dof=None)
    globals()["PUSH"] = 0.1
    render(OUT)


def shot_q15():
    """'Agora ele trabalha pro filho dele,': same office, PAI & FILHO on the wall; the boss now at a tiny desk typing; Valdir (new owner) hand on his shoulder."""
    office(logo=True, colleagues=False, valdir=False, boss=False)
    desk = flat_mat("sdesk", (0.9, 0.9, 0.92), 0.4)
    box("smalldesk", (0.7, 0.5, 0.05), (0.0, 2.6, 0.62), desk); box("sdleg", (0.6, 0.05, 0.6), (0.0, 2.82, 0.3), desk)
    box("slap", (0.32, 0.22, 0.015), (0.0, 2.6, 0.655), flat_mat("lap", (0.75, 0.77, 0.8), 0.3))
    b = seated("seu_jorge", 0.0, 3.05, BOSS_SHIRT, dict(STARE, mouthFrownLeft=0.4, mouthFrownRight=0.4))
    keep(b, lambda c: (hand_to(c, "Left", Vector((0.1, 2.6, 0.7)), (0, -0.3, -1)), hand_to(c, "Right", Vector((-0.1, 2.6, 0.7)), (0, -0.3, -1))))
    v = person("valdir", None, 30, (-0.55, 3.1, 0), math.radians(-15), fc=dict(GRIN, jawOpen=0.08))
    suit(v, SAT["navy"])
    keep(v, lambda c: hand_to(c, "Left", bone_world(b, "mixamorig:RightShoulder") + Vector((0, 0, 0.06)), (0, 0, -1)))
    camera((-0.1, 0.7, 1.35), (-0.25, 3.0, 1.1), lens=38, dof=2.3, fstop=5)
    render(OUT)


def shot_q16():
    """'porque…': hard cut back to the frame-0 meeting composition (heads already round) so the reel loops."""
    frame0(full=True); render(OUT)


def shot_qtest():
    frame0(full=True); render(OUT)
