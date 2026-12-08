# EP04 "palmas": copy of DgEHh2gB8bF shot by shot. exec'd by shot.py after ep03.py.
T4 = ROOT + "/ep04_palmas/tex"


def clap(ch, mode="clap", rate=1.8, amp=0.16):
    """Hands in front of the chest. mode: clap (open/close), rub, pray (under chin), still."""
    bpy.context.view_layer.update()
    q = ch["root"].matrix_world.to_quaternion()
    fwd, left, up = q @ Vector((0, -1, 0)), q @ Vector((1, 0, 0)), Vector((0, 0, 1))
    t = FRAME / 30.0
    chest = bone_world(ch, "mixamorig:Spine2")
    if mode == "pray":
        c, g = bone_world(ch, "mixamorig:Head") - up * 0.24 + fwd * 0.16, 0.012
    else:
        c = chest + fwd * 0.38 + up * 0.03
        if mode == "clap":
            # real clap: hands snap shut fast, bounce open, hang, snap again (not a smooth sine)
            p = (rate * t) % 1.0 if rate else 0.5
            g = 0.012 + amp * (math.sin(math.pi * p) ** 0.55)
            hit = max(0.0, 1 - min(p, 1 - p) / 0.08)       # 1 right at impact
            c = c - up * 0.035 * hit + fwd * 0.02 * hit      # hands dip + push at the hit
        elif mode == "rub": g = 0.012
        else: g = 0.012
    for side, sx in (("Left", 1), ("Right", -1)):
        sh = bone_world(ch, f"mixamorig:{side}Arm")
        dz = 0.03 * math.sin(2 * math.pi * 2.5 * t) * sx if mode == "rub" else 0
        hand = c + left * sx * (g + 0.03) + up * dz
        elbow = sh + (hand - sh) * 0.5 + left * sx * 0.12 - up * 0.16
        aim_bone(ch, f"mixamorig:{side}Arm", elbow - sh)
        aim_bone(ch, f"mixamorig:{side}ForeArm", hand - bone_world(ch, f"mixamorig:{side}ForeArm"))
        palm_in = 0.25 if mode != "clap" else 0.9
        aim_bone(ch, f"mixamorig:{side}Hand", fwd * 0.45 + up * 0.85 - left * sx * palm_in)
        if mode == "clap":  # fingers relax open on the bounce
            for k in ("Index", "Middle", "Ring", "Pinky"):
                for n in (1, 2):
                    b_ = f"mixamorig:{side}Hand{k}{n}"
                    if b_ in ch["arm"].pose.bones: ch["arm"].pose.bones[b_].rotation_quaternion = (1, 0, 0, 0)
    bpy.context.view_layer.update()


def chair(x, y, rot=0.0):
    blue = flat_mat("chairblue", (0.08, 0.15, 0.4), 0.45)
    metal = flat_mat("chairleg", (0.15, 0.15, 0.16), 0.3)
    e = bpy.data.objects.new("chair", None); scn.collection.objects.link(e)
    parts = [soft_box("cseat", (0.46, 0.44, 0.05), (0, 0, 0.45), blue, 0.02, 1),
             soft_box("cback", (0.46, 0.04, 0.38), (0, 0.22, 0.75), blue, 0.02, 1)]
    for lx in (-0.2, 0.2):
        for ly in (-0.18, 0.18): parts.append(box("cleg", (0.025, 0.025, 0.45), (lx, ly, 0.225), metal))
    for p in parts: p.parent = e
    e.location = (x, y, 0); e.rotation_euler.z = rot
    return e


def seated(name, x, y, rgb=None, fc=None):
    chair(x, y)
    ch = person(name, "SittingChair", 30, (x, y, 0), 0, down=False, shirt_rgb=rgb, fc=fc)
    sit_at(ch, (x, y + 0.02, 0.47)); lap_arms(ch)
    return ch


def meeting(crowd=True):
    """Meeting room: beige plaster, green dado, wood floor, rows of blue chairs full of people, slide screen."""
    global EXPO, VT; EXPO = -0.2; VT = "AgX"
    world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.2)
    wallm = tex_mat("mplaster", "painted_plaster_wall", 0.5, tint=(0.85, 0.75, 0.6))
    plane("floor", (14, 14), (0, 3, 0), mat=tex_mat("mwood", "wood_floor", 0.6, tint=(0.75, 0.45, 0.3)))
    plane("ceil", (14, 14), (0, 3, 3.2), rot=(math.pi, 0, 0), mat=flat_mat("mceil", (0.75, 0.72, 0.66), 0.9))
    for sx in (-1, 1): plane("mwall", (14, 3.2), (sx * 4.5, 3, 1.6), rot=(math.pi / 2, 0, -sx * math.pi / 2), mat=wallm)
    plane("mback", (9, 3.2), (0, 7.5, 1.6), rot=(math.pi / 2, 0, math.pi), mat=wallm)
    plane("mfront", (9, 3.2), (0, -3.5, 1.6), rot=(math.pi / 2, 0, 0), mat=wallm)
    green = flat_mat("dado", (0.08, 0.25, 0.2), 0.5)
    box("dado_b", (9, 0.03, 0.12), (0, 7.48, 1.05), green)
    for sx in (-1, 1): box("dado_s", (0.03, 14, 0.12), (sx * 4.48, 3, 1.05), green)
    sc = card("slide", f"{T4}/slide.png", 1.8, (2.2, -3.45, 1.7), (0, 0, 0), emit=1.5); face_to(sc, (2.2, 3, 1.7))
    for y in (-1, 2, 5):
        for x in (-2, 2):
            box("panel", (1.2, 0.6, 0.03), (x, y, 3.18), flat_mat("panel", (1, 1, 1), 0.2, emit=(1, 0.97, 0.9), strength=6))
    light("AREA", (0, 1.5, 3.1), 500, (1, 0.95, 0.85), target=(0, 1.5, 0), size=6)
    light("AREA", (0, -2.5, 2.0), 120, (1, 0.95, 0.88), target=(0, 1, 1.0), size=3)
    G = []
    if crowd:
        names = [("dona_cida", (0.3, 0.45, 0.8)), ("seu_jorge", (0.25, 0.25, 0.28)), ("bruna", (0.6, 0.2, 0.35))]
        bases = [seated(n, 0, 30, rgb) for n, rgb in names]  # parked off-set, cloned into the rows
        palette = [(0.2, 0.3, 0.6), (0.7, 0.2, 0.2), (0.15, 0.45, 0.3), (0.85, 0.75, 0.6), (0.35, 0.2, 0.45), (0.5, 0.5, 0.52)]
        k = 0
        for y in (1.0, 1.9, 2.8, 3.7, 4.6):
            for x in (-2.6, -1.85, -1.1, -0.35, 0.4, 1.15, 1.9, 2.65):
                if (y, x) in ((1.0, -0.35), (1.0, 0.4)): continue
                chair(x, y)
                b = bases[k % 3]
                g = clone_char(b, b["root"].location.copy(), 0)
                hp = bone_world(g, "mixamorig:Hips")
                g["root"].location += Vector((x, y + 0.02, 0.57)) - hp
                recolour(g, palette[k % len(palette)])
                G.append(g); k += 1
        for b in bases: b["root"].location.z -= 50
    return G


def valdir_seat(mode="clap", fc=None):
    v = seated("valdir", -0.05, 0.0, fc=fc or {"mouthPressLeft": 0.2, "mouthPressRight": 0.2})
    keep(v, lambda c: clap(c, mode))
    return v


def jeff_seat(x=0.72, y=0.05):
    return seated("jefferson", x, y, fc=DEADPAN)


# ---------------- MEETING (0–15.6 s) ----------------
def shot_c01():
    """Frame 0: Valdir seated front row clapping alone, crowd seated behind, Jefferson right."""
    meeting(); v = valdir_seat("clap"); jeff_seat()
    h = head(v)
    camera((0.1, -1.45, 1.05), h + Vector((0.1, 0, -0.35)), lens=26, dof=1.6, fstop=4)
    render(OUT)


def shot_c02():
    """'e ninguém acompanha': same, slightly wider, nobody moves."""
    meeting(); v = valdir_seat("clap"); jeff_seat()
    h = head(v)
    camera((0.2, -1.75, 1.15), h + Vector((0.15, 0, -0.25)), lens=26, dof=1.9, fstop=4)
    render(OUT)


def shot_c03():
    """'transforma em esfregar as mãos': close-up, hands rubbing, face deadpan."""
    meeting(); v = valdir_seat("rub"); jeff_seat()
    h = head(v)
    camera(h + Vector((0.1, -0.62, -0.2)), h + Vector((0, 0, -0.22)), lens=28, dof=0.65, fstop=2.8)
    render(OUT)


def shot_c04():
    """'Isso é um erro': low close-up, hands pressed together under the chin, looking down at us."""
    meeting(); v = valdir_seat("pray"); jeff_seat()
    h = head(v)
    camera(h + Vector((0.0, -0.6, -0.22)), h + Vector((0, 0, -0.05)), lens=26, dof=0.64, fstop=2.8)
    render(OUT)


def shot_c05():
    """'Veja bem, palma não tem volta': wider, Valdir left clapping slowly, Jefferson right staring ahead."""
    meeting(); v = valdir_seat("clap"); jeff_seat()
    camera((0.5, -1.6, 1.1), (0.35, 0.1, 1.0), lens=26, dof=1.7, fstop=4)
    render(OUT)


def shot_c06():
    """'São três passos': front, Valdir arms wide, mid-clap."""
    meeting(); v = valdir_seat("clap"); jeff_seat()
    h = head(v)
    camera((0.05, -1.2, 1.0), h + Vector((0, 0, -0.3)), lens=26, dof=1.3, fstop=4)
    render(OUT)


def standing_valdir(y=0.6, rot=0.0):
    v = person("valdir", "Idle", 30, (0.0, y, 0), rot, fc={"mouthPressLeft": 0.2, "mouthPressRight": 0.2})
    keep(v, lambda c: clap(c, "clap", rate=0.7, amp=0.2))
    return v


def shot_c07():
    """'Primeiro, continue batendo palma': Valdir standing in the aisle among the seated crowd, clapping."""
    meeting(); v = standing_valdir(-0.4)
    camera((0.1, -2.4, 1.3), (0, -0.2, 1.3), lens=26, dof=2.2, fstop=4)
    render(OUT)


def shot_c08():
    """'Devagar': very low angle up at him, ceiling lights behind his head, slow clap."""
    meeting(); v = standing_valdir(-0.4)
    h = head(v)
    camera(h + Vector((0.05, -0.6, -1.1)), h + Vector((0, 0, -0.1)), lens=22, dof=1.2, fstop=4)
    render(OUT)


def lean_in(c, deg=35):
    rot_bone(c, "mixamorig:Spine1", (1, 0, 0), deg); rot_bone(c, "mixamorig:Spine2", (1, 0, 0), deg * 0.5)


def shot_c09():
    """'Olhe nos olhos': Valdir leans into a seated guest's face, slide screen behind."""
    meeting(crowd=False)
    g = seated("seu_jorge", 0.3, -1.6, rgb=(0.15, 0.2, 0.45), fc=DEADPAN)
    v = person("valdir", "Idle", 30, (0.62, -2.2, 0), math.pi + 0.49, fc={"mouthPressLeft": 0.2, "mouthPressRight": 0.2})
    keep(v, lambda c: (clap(c, "still"), lean_in(c, 20)))
    camera((1.5, -0.9, 1.3), (0.45, -1.95, 1.25), lens=26, dof=1.5, fstop=4)
    render(OUT)


def shot_c10():
    """'de todo mundo': Valdir leans right into the lens, hands clasped, dead stare."""
    meeting(); v = standing_valdir(0.0)
    KEEP.clear(); keep(v, lambda c: (clap(c, "still"), lean_in(c, 40)))
    h = head(v)
    camera(h + Vector((0, -0.75, -0.2)), h, lens=26, dof=0.75, fstop=2.8)
    render(OUT)


def shot_c11():
    """'que não bateu': Valdir leaning over Jefferson in his seat."""
    meeting(crowd=False); j = jeff_seat(0.4, 0.4)
    v = person("valdir", "Idle", 30, (-0.25, -0.1, 0), math.radians(-40), fc={"mouthPressLeft": 0.2, "mouthPressRight": 0.2})
    keep(v, lambda c: (clap(c, "still"), lean_in(c)))
    camera((0.55, -1.3, 1.35), (0.1, 0.2, 1.3), lens=26, dof=1.5, fstop=4)
    render(OUT)


# ---------------- DUSK STREET / CAR / TABLE (15.6–21 s) ----------------
def dusk_street():
    night_street()
    w = bpy.data.worlds["W"].node_tree
    for n in w.nodes:
        if n.type == "BACKGROUND" and n.inputs["Color"].default_value[2] > 0.1:
            n.inputs["Color"].default_value = (0.35, 0.22, 0.55, 1)
    lamppost(-1.0, 3.0, 4.5)
    light("SUN", (5, -5, 3), 1.5, (1.0, 0.6, 0.35), target=(0, 0, 0))


def shot_c12():
    """'Segundo, siga um deles': dusk street, Jefferson walks at camera, Valdir behind clapping."""
    dusk_street()
    j = walker("jefferson", 8, (0.35, 1.2, 0), 0, fc=DEADPAN)
    v = walker("valdir", 20, (-0.35, 2.1, 0), 0, fc={"mouthPressLeft": 0.2, "mouthPressRight": 0.2})
    keep(v, lambda c: clap(c, "clap", rate=1.3))
    camera((0.05, -1.3, 1.05), (0, 1.6, 1.45), lens=24, dof=2.6, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def shot_c13():
    """'pra tudo que ele faz': closer on Jefferson, Valdir clapping over his shoulder."""
    dusk_street()
    j = walker("jefferson", 8, (0.15, 0.8, 0), 0, fc=DEADPAN)
    v = walker("valdir", 20, (-0.35, 1.5, 0), 0, fc={"mouthPressLeft": 0.2, "mouthPressRight": 0.2})
    keep(v, lambda c: clap(c, "clap", rate=1.3))
    camera((0.15, -0.6, 1.3), (0.05, 1.0, 1.5), lens=26, dof=1.4, fstop=4); cam_track((0, -0.9, 0))
    render(OUT)


def shot_c14():
    """'Estacionando': inside a red car, Jefferson at the wheel, Valdir in the back seat clapping."""
    night(-0.2, None)
    red = flat_mat("carred", (0.6, 0.04, 0.04), 0.4); dark = flat_mat("dash", (0.05, 0.05, 0.06), 0.6)
    box("roof", (1.5, 2.6, 0.05), (0, 0.6, 1.55), red)
    for sx in (-1, 1): box("door", (0.05, 2.6, 0.6), (sx * 0.75, 0.6, 0.6), red)
    box("dash", (1.5, 0.5, 0.35), (0, -0.85, 0.75), dark)
    box("seatF", (0.5, 0.15, 0.7), (0.35, 0.1, 0.75), dark); box("seatB", (1.4, 0.15, 0.6), (0, 1.3, 0.7), dark)
    j = person("jefferson", "SittingChair", 30, (0.35, -0.15, 0), 0, down=False, fc=DEADPAN); sit_at(j, (0.35, -0.2, 0.45))
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(j, f"mixamorig:{side}Arm", (sx * 0.15, -0.8, -0.6)); aim_local(j, f"mixamorig:{side}ForeArm", (sx * -0.1, -1, 0.2))
    v = person("valdir", "SittingChair", 30, (-0.2, 1.05, 0), 0, down=False, fc={"mouthPressLeft": 0.2, "mouthPressRight": 0.2})
    sit_at(v, (-0.2, 1.0, 0.45)); keep(v, lambda c: clap(c, "clap", rate=1.3))
    light("AREA", (0, -1.2, 1.4), 60, (0.5, 0.8, 0.9), target=(0, 0.5, 1.0), size=1)
    camera((-0.35, -0.78, 1.2), (0.45, 0.4, 1.05), lens=18, dof=1.0, fstop=4)
    render(OUT)


def shot_c15():
    """'Mastigando': Jefferson eating at the checked table by the night window, Valdir's clapping hands in the foreground."""
    j = kitchen_plain()
    v = person("valdir", "Idle", 30, (0.3, -0.75, 0), math.pi, fc={"mouthPressLeft": 0.2, "mouthPressRight": 0.2})
    keep(v, lambda c: clap(c, "clap", rate=1.3))
    camera((0.75, -1.6, 1.4), (0.0, 0.5, 1.0), lens=24, dof=2.1, fstop=4)
    render(OUT)


def kitchen_plain():
    """EP03 kitchen without the window Valdirs."""
    night(-0.2, None)
    wallm = tex_mat("plaster", "painted_plaster_wall", 0.6, tint=(0.25, 0.3, 0.6))
    plane("floor", (8, 8), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.6, 0.55, 0.5)))
    plane("wall", (8, 3), (0, 1.6, 1.5), rot=(math.pi / 2, 0, math.pi), mat=wallm)
    box("win", (1.2, 0.03, 1.0), (0.6, 1.58, 1.6), flat_mat("kwin", (0.02, 0.05, 0.3), 0.2, emit=(0.08, 0.16, 0.85), strength=1.5))
    table_top = 0.76
    box("table", (1.3, 0.85, 0.05), (0, 0.15, table_top - 0.025), flat_mat("tw", (0.3, 0.2, 0.12), 0.6))
    card("toalha", f"{T3}/toalha.png", 1.45, (0, 0.15, table_top + 0.003), (0, 0, 0))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.14, depth=0.02, location=(0, -0.1, table_top + 0.015))
    bpy.context.object.data.materials.append(flat_mat("plate", (0.95, 0.95, 0.95), 0.2))
    light("POINT", (0, 0.15, 2.35), 120, (1.0, 0.8, 0.55))
    j = person("jefferson", "SeatedTable", 30, (0, 0.55, 0), math.pi, down=False, fc=DEADPAN)
    sit_at(j, (0, 0.62, 0.48)); upright(j); fork_to_mouth(j)
    return j


# ---------------- BEDROOM (21–30.2 s) ----------------
def jbed():
    """EP02 bedroom, but Jefferson asleep under a blue checked blanket."""
    night(); L = bedroom(valdir=False)
    j = load_char("jefferson")
    place(j, (L["cx"], L["head_y"] - 1.6, L["top"] + 0.13), rot=(-math.pi / 2, 0, 0))
    for side, sx_ in (("Left", 1), ("Right", -1)):
        aim_bone(j, f"mixamorig:{side}Arm", (sx_ * 0.12, -1, -0.05)); aim_bone(j, f"mixamorig:{side}ForeArm", (sx_ * 0.02, -1, -0.12))
    shirt(j, YELLOW); face(j, {"eyeBlinkLeft": 1, "eyeBlinkRight": 1, "jawOpen": 0.15})
    for o in bpy.data.objects:
        if o.name.startswith("blanket"):
            o.data.materials.clear(); o.data.materials.append(img_mat("xadrez", f"{T4}/xadrez.png", 0))
    return L, j


def bed_valdir(L, glow=False):
    v = person("valdir", "Idle", 30, (L["cx"] + 0.6, L["head_y"] - 0.25, 0), math.radians(-90 - 25), fc={"mouthPressLeft": 0.2, "mouthPressRight": 0.2})
    if glow: glow_eyes(v, 70)
    return v


def shot_c16():
    """'Dormindo': top-down on Jefferson asleep, Valdir standing at the foot of the bed clapping."""
    L, j = jbed()
    v = person("valdir", "Idle", 30, (L["cx"], L["y0"] - 0.35, 0), math.pi, fc={"mouthPressLeft": 0.2, "mouthPressRight": 0.2})
    keep(v, lambda c: clap(c, "clap", rate=1.3))
    camera((L["cx"] + 0.05, L["head_y"] - 0.6, 2.5), (L["cx"], L["head_y"] - 1.0, 0.4), lens=18, dof=2.0, fstop=5.6)
    render(OUT)


def shot_c17():
    """'Terceiro, fique em pé do lado da cama': dark, Valdir stands over the bed, hands apart."""
    L, j = jbed(); v = bed_valdir(L)
    keep(v, lambda c: clap(c, "clap", rate=0.0, amp=0.25))
    h = head(v)
    camera(h + Vector((-1.2, -0.9, -0.5)), h + Vector((0, 0, -0.4)), lens=26, dof=1.5, fstop=4)
    render(OUT)


def shot_c18():
    """'bata uma palma só, bem no ouvido': glowing eyes, leaning over Jefferson's head, one clap."""
    L, j = jbed(); v = bed_valdir(L, glow=True)
    keep(v, lambda c: (lean_in(c, 25), clap(c, "clap", rate=0.4, amp=0.25)))
    eye_lights(v, (L["cx"], L["head_y"], 0.7))
    h = head(v)
    camera(Vector((L["cx"] - 0.1, L["head_y"] + 0.15, 0.8)), h, lens=24, dof=0.9, fstop=2.8)
    render(OUT)


def shot_c19():
    """'Espere': Valdir leaning right over Jefferson's face, hands open, waiting."""
    L, j = jbed(); v = bed_valdir(L, glow=True)
    keep(v, lambda c: (lean_in(c, 35), clap(c, "clap", rate=0.0, amp=0.25)))
    jh = head(j)
    camera(jh + Vector((-0.55, -0.6, 0.55)), jh + Vector((0.25, 0, 0.35)), lens=24, dof=0.95, fstop=2.8)
    render(OUT)


def shot_c20():
    """'Ele vai bater palma de volta, porque ele…': the whole meeting crowd is now in the bedroom, clapping, Valdir front."""
    L, j = jbed(); v = bed_valdir(L, glow=True); keep(v, lambda c: clap(c, "clap", rate=1.2))
    names = [("dona_cida", (0.3, 0.45, 0.8)), ("seu_jorge", (0.25, 0.25, 0.28)), ("bruna", (0.6, 0.2, 0.35))]
    k = 0
    for row, y in enumerate((0.35, -0.15, -0.65)):
        for x in (0.75, 1.25, 1.75):
            n, rgb = names[k % 3]
            g = person(n, "Idle", 30 + k * 7, (L["cx"] + x, L["head_y"] + y - 0.5, 0), math.radians(-90), shirt_rgb=rgb)
            keep(g, lambda c: clap(c, "clap", rate=1.2 + 0.07 * (hash(c["arm"].name) % 5)))
            k += 1
    camera((L["cx"] - 0.9, L["head_y"] - 2.2, 1.7), (L["cx"] + 1.0, L["head_y"] - 0.4, 1.2), lens=22, dof=2.6, fstop=4)
    render(OUT)
