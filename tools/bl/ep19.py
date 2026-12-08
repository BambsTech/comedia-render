# EP19 "áudio": you send an audio trashing the tia to the family group. Rival look (bright toy world, straight-on cameras,
# step 3 at city scale: the telão at the Maracanã). exec'd by shot.py after ep18.py. Shots shot_t01..t17.
T19 = ROOT + "/ep19_audio/tex"
TIA_SHIRT = (0.85, 0.25, 0.55)


def make_phone(name="vphone"):
    return box(name, (0.075, 0.012, 0.155), (0, 0, 0), flat_mat("vphm", (0.03, 0.03, 0.035), 0.25))


def talk(c, base=0.06, amp=0.2, hz=3.3):
    kb = c["body"].data.shape_keys.key_blocks
    if "jawOpen" in kb: kb["jawOpen"].value = base + amp * abs(math.sin(2 * math.pi * hz * FRAME / 30 + len(c["arm"].name)))


def hand_pt(c, side):
    pb = c["arm"].pose.bones[f"mixamorig:{side}Hand"]
    return c["arm"].matrix_world @ ((pb.head + pb.tail) / 2)


def voice_note(c, ph, side="Right", speak=True):
    """Phone held upright in front of the mouth, recording a voice note."""
    sx = -1 if side == "Right" else 1
    q = c["root"].matrix_world.to_quaternion()
    reach(c, side, (sx * 0.02, -0.17, -0.1), "vnote")
    bpy.context.view_layer.update()
    pb = c["arm"].pose.bones[f"mixamorig:{side}Hand"]
    tip = c["arm"].matrix_world @ pb.tail
    ph.location = tip + q @ Vector((0, -0.025, 0.02))
    ph.rotation_euler = (q @ Quaternion((1, 0, 0), math.radians(-20))).to_euler()
    if speak: talk(c)


def phone_low(c, ph, jab=True, nod=24):
    """Both hands holding the phone at chest height, head down, thumb jabbing."""
    q = c["root"].matrix_world.to_quaternion()
    t = bone_world(c, "mixamorig:Spine2") + q @ Vector((0, -0.32, -0.1))
    if jab: t = t + Vector((0, 0, 0.012 * math.sin(2 * math.pi * 4 * FRAME / 30)))
    hand_to(c, "Left", t + q @ Vector((0.05, 0, 0)), (0, -0.3, 1)); hand_to(c, "Right", t + q @ Vector((-0.05, 0, 0)), (0, -0.3, 1))
    ph.location = t + Vector((0, 0, 0.04)); ph.rotation_euler = (q @ Quaternion((1, 0, 0), math.radians(-55))).to_euler()
    head_yaw(c, 0, nod)


def pop_card(cd, f0=0, f1=6):
    """Scale-pop a floating UI card (call from a keep fn)."""
    if not NFR: cd.scale = (1, 1, 1); return
    k = ramp(f0, f1); s = k * (1 + 0.25 * math.sin(math.pi * k)) if k < 1 else 1.0
    cd.scale = (max(s, 0.001),) * 3


def ui(name, w, loc, f0=None):
    c = card(name, f"{T19}/{name}.png", w, loc, (math.pi / 2, 0, 0), emit=0.35)
    return c


def sofa(x, y, w=2.2, rgb=None):
    m = flat_mat("sofa", rgb or SAT["orange"], 0.75); cu = flat_mat("sofacu", (1.0, 0.62, 0.3), 0.8)
    soft_box("sseat", (w, 0.85, 0.4), (x, y, 0.2), m, 0.06, 1)
    soft_box("sback", (w, 0.25, 0.95), (x, y + 0.42, 0.475), m, 0.08, 1)
    for sx in (-1, 1): soft_box("sarm", (0.24, 0.85, 0.62), (x + sx * (w / 2 + 0.1), y, 0.31), m, 0.08, 1)
    for sx in (-1, 1): soft_box("scush", (w / 2 - 0.04, 0.78, 0.12), (x + sx * w / 4, y - 0.02, 0.46), cu, 0.05, 1)


def on_sofa(name, x, y, rgb=None, fc=None):
    ch = person(name, "SittingChair", 30, (x, y, 0), 0, down=False, shirt_rgb=rgb, fc=fc)
    sit_at(ch, (x, y - 0.05, 0.5)); lap_arms(ch); keep(ch, chair_legs)
    return ch


def sala():
    """Valdir's bright living room: teal wall, orange sofa, window onto the sky, plant, framed photo."""
    bright(-1.55)
    plane("sfloor", (10, 10), (0, 1, 0), mat=flat_mat("sfl", (0.85, 0.66, 0.45), 0.6))
    box("rug", (2.6, 1.6, 0.01), (0, -0.4, 0.005), flat_mat("rugm", (0.95, 0.85, 0.3), 0.9))
    box("sbackw", (9, 0.1, 3.0), (0, 1.25, 1.5), flat_mat("swall", SAT["teal"], 0.7))
    box("swin", (1.3, 0.12, 1.0), (-2.2, 1.21, 1.75), flat_mat("swinm", (0.6, 0.8, 1.0), 0.1, emit=(0.7, 0.85, 1.0), strength=0.6))
    box("pframe", (0.6, 0.04, 0.45), (1.7, 1.18, 1.7), flat_mat("pfr", (0.98, 0.98, 0.98), 0.4))
    box("pphoto", (0.5, 0.02, 0.36), (1.7, 1.155, 1.7), flat_mat("pph", SAT["pink"], 0.6))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.4, location=(2.1, 0.8, 0.2)); bpy.context.object.data.materials.append(flat_mat("pot", SAT["red"], 0.5))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.42, location=(2.1, 0.8, 0.75)); bpy.context.object.data.materials.append(flat_mat("plant", SAT["green"], 0.8))
    sofa(0.0, 0.6)
    light("AREA", (0, -1.6, 2.6), 230, (1, 0.98, 0.95), target=(0, 0.6, 0.8), size=3)
    light("AREA", (-1.5, -1.0, 1.4), 80, (1, 0.98, 0.95), target=(0, 0.6, 1.0), size=2)


def sala_pair(vfc=None, jfc=None):
    sala()
    v = on_sofa("valdir", -0.42, 0.6, fc=vfc or dict(GRIN, jawOpen=0.1))
    j = on_sofa("jefferson", 0.48, 0.6, fc=jfc or DEADPAN)
    return v, j


def frame0_t(full=False):
    v, j = sala_pair(jfc=dict(DEADPAN, mouthPressLeft=0.2))
    ph = make_phone()
    rc = ui("ui_rec", 0.8, (0.02, 0.15, 1.56))
    keep(v, lambda c: (voice_note(c, ph), head_yaw(c, 0, -3), pop_card(rc, -10 if full else 0, 1 if full else 7)))
    keep(j, lambda c: head_yaw(c, 22))
    camera((0.0, -1.75, 1.12), (0.0, 0.6, 1.08), lens=32, dof=2.35, fstop=6)
    globals()["PUSH"] = 0.07
    return v


def phone_insert(img, bg=None, tilt=8):
    """Bright phone close-up: the screen fills the frame over a flat saturated wall."""
    bright(-1.3)
    plane("pbg", (3, 3), (0, 0.6, 1.0), rot=(math.pi / 2, 0, 0), mat=flat_mat("pbgm", bg or SAT["yellow"], 0.85))
    rig = bpy.data.objects.new("prig", None); scn.collection.objects.link(rig); rig.location = (0, 0, 1.0)
    body = soft_box("phonebody", (0.084, 0.009, 0.17), (0, 0.006, 1.0), flat_mat("pbody", (0.03, 0.03, 0.035), 0.2), 0.008, 1)
    scr = card("screen", img, 0.077, (0, 0.0005, 1.0), (math.pi / 2, 0, 0), emit=0.45)
    bpy.context.view_layer.update()
    for o in (body, scr):
        mw = o.matrix_world.copy(); o.parent = rig; o.matrix_world = mw
    rig.rotation_euler = (math.radians(4), 0, math.radians(tilt))
    global UPDATE
    def upd(f, u): rig.rotation_euler = (math.radians(4 - 3 * u), 0, math.radians(tilt * (1 - 0.6 * u)))
    UPDATE = upd
    light("AREA", (0.3, -0.6, 1.4), 12, (1, 0.98, 0.95), target=(0, 0, 1.0), size=0.8)
    camera((0, -0.215, 1.0), (0, 0, 1.0), lens=35, dof=0.215, fstop=5.6)
    globals()["PUSH"] = 0.12


def tia_room():
    """Dona Cida's pink sitting room: floral armchair, doily, wall clock, framed saints."""
    bright(-1.55)
    plane("tfloor", (10, 10), (0, 1, 0), mat=flat_mat("tfl", (0.75, 0.5, 0.35), 0.6))
    box("tback", (9, 0.1, 3.0), (0, 1.2, 1.5), flat_mat("twall", (1.0, 0.72, 0.8), 0.7))
    box("tstripe", (9, 0.11, 0.12), (0, 1.19, 0.95), flat_mat("tstr", (0.98, 0.98, 0.98), 0.5))
    m = flat_mat("achair", SAT["green"], 0.75)
    soft_box("aseat", (0.9, 0.8, 0.42), (0, 0.55, 0.21), m, 0.06, 1)
    soft_box("aback", (0.9, 0.22, 1.1), (0, 0.92, 0.55), m, 0.08, 1)
    for sx in (-1, 1): soft_box("aarm", (0.2, 0.8, 0.66), (sx * 0.52, 0.55, 0.33), m, 0.06, 1)
    box("doily", (0.4, 0.02, 0.3), (0, 0.8, 1.02), flat_mat("doil", (0.99, 0.99, 0.97), 0.9))
    for x, c in ((-1.4, SAT["blue"]), (1.4, SAT["yellow"])):
        box("tpic", (0.45, 0.04, 0.6), (x, 1.15, 1.75), flat_mat("tpf", (0.85, 0.65, 0.2), 0.4))
        box("tpici", (0.35, 0.02, 0.5), (x, 1.13, 1.75), flat_mat("tpi" + str(x), c, 0.6))
    box("ttable", (0.5, 0.5, 0.55), (1.05, 0.5, 0.275), flat_mat("ttab", (0.55, 0.32, 0.15), 0.5))
    light("AREA", (0, -1.6, 2.5), 200, (1, 0.98, 0.95), target=(0, 0.6, 0.8), size=3)


def tia_seated(fc=None):
    c = person("dona_cida", "SittingChair", 30, (0, 0.55, 0), 0, down=False, shirt_rgb=TIA_SHIRT, fc=fc or STARE)
    sit_at(c, (0, 0.5, 0.5)); lap_arms(c); keep(c, chair_legs)
    return c


def street_city():
    city()
    side = flat_mat("swalk", (0.85, 0.83, 0.8), 0.8)
    for sx in (-1, 1): box("sidew", (2.0, 220, 0.12), (10 + sx * 4.0, 0, 0.06), side)
    cols = [SAT["red"], SAT["blue"], SAT["yellow"], SAT["green"], SAT["pink"]]
    for k, y in enumerate((5, 12, 20, 27)):
        car(10 + (2.2 if k % 2 else -2.2), y, cols[k % len(cols)], 0, f"pc{k}")


def yellow_house_t(door_open=True):
    yellow_house(door_open)


def stadium(SA=34.0, SB=46.0, crowd=True, near_empty=False):
    """Toy Maracanã: oval bowl of crowd-textured stands, white roof ring and outer wall, striped pitch, telão at the +Y end."""
    N = 72
    def ell(s, th): return Vector((s * SA * math.cos(th), s * SB * math.sin(th), 0))
    img = bpy.data.images.load(f"{T19}/crowd.png")
    cm = bpy.data.materials.new("crowdm"); cm.use_nodes = True; nt = cm.node_tree; b = nt.nodes["Principled BSDF"]
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = img; nt.links.new(tx.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.9
    white = flat_mat("roofw", (0.97, 0.97, 0.97), 0.5); blue = flat_mat("stfront", SAT["blue"], 0.5)
    seat = cm if crowd else flat_mat("seats", SAT["blue"], 0.6)
    for k in range(N):
        th0 = 2 * math.pi * k / N; th1 = 2 * math.pi * (k + 1) / N; thm = (th0 + th1) / 2
        t = (ell(1.0, th1) - ell(1.0, th0)).normalized()
        def seg(name, s0, z0, s1, z1, mat, uvs=None, grow=1.04):
            p0 = ell(s0, thm) + Vector((0, 0, z0)); p1 = ell(s1, thm) + Vector((0, 0, z1))
            ln = (ell((s0 + s1) / 2, th1) - ell((s0 + s1) / 2, th0)).length * grow
            up = p1 - p0; L = up.length; upn = up.normalized(); tt = t.copy()
            n = tt.cross(upn)
            M = Matrix((tt, upn, n)).transposed()
            o = plane(name, (ln, L), (p0 + p1) / 2, rot=M.to_euler(), mat=mat)
            if uvs:
                for l in o.data.loops:
                    uv = o.data.uv_layers.active.data[l.index].uv; uv[0] = uv[0] / uvs[0]; uv[1] = uv[1] / uvs[1]
            return o
        near = near_empty and abs(thm - 3 * math.pi / 2) < 0.35
        seg(f"st{k}", 1.0, 1.0, 1.32, 14.0, flat_mat("seats", SAT["blue"], 0.6) if near else seat, (24.0, 6.0))
        seg(f"sf{k}", 0.995, 0.0, 0.995, 1.05, blue)
        seg(f"rf{k}", 1.22, 17.2, 1.4, 17.6, white)
        seg(f"ow{k}", 1.38, 0.0, 1.38, 17.6, white)
        seg(f"bk{k}", 1.32, 14.0, 1.32, 17.4, flat_mat("bkw", (0.85, 0.86, 0.9), 0.6))
    # pitch
    plane("pitchbase", (SA * 2.1, SB * 2.1), (0, 0, 0.0), mat=flat_mat("grass0", (0.18, 0.6, 0.22), 0.9))
    g2 = flat_mat("grass1", (0.24, 0.7, 0.28), 0.9)
    for i in range(-6, 7, 2): box("stripe", (38, 5.0, 0.01), (0, i * 5.0, 0.005), g2)
    ln = flat_mat("pline", (0.98, 0.98, 0.98), 0.6)
    for sx in (-1, 1): box("pl", (0.15, 64, 0.02), (sx * 19, 0, 0.01), ln)
    for sy in (-1, 0, 1): box("pl", (38, 0.15, 0.02), (0, sy * 32, 0.01), ln)
    for sy in (-1, 1):
        box("pb", (20, 0.15, 0.02), (0, sy * 23, 0.01), ln)
        for sx in (-1, 1): box("pb", (0.15, 9, 0.02), (sx * 10, sy * 27.5, 0.01), ln)
        for sx in (-1, 1): box("post", (0.15, 0.15, 2.4), (sx * 3.6, sy * 32, 1.2), ln)
        box("bar", (7.4, 0.15, 0.15), (0, sy * 32, 2.4), ln)
    bpy.ops.mesh.primitive_torus_add(major_radius=9.15, minor_radius=0.08, location=(0, 0, 0.0)); bpy.context.object.data.materials.append(ln)
    # telão on the +Y roof
    ty = SB * 1.28
    box("telaob", (26, 1.4, 12.5), (0, ty, 23.5), flat_mat("telaof", (0.05, 0.05, 0.06), 0.3))
    for sx in (-1, 1): box("telaol", (1.2, 1.2, 18), (sx * 10, ty + 0.5, 9), flat_mat("telaoleg", (0.2, 0.2, 0.22), 0.4))
    card("telao", f"{T19}/telao.png", 25, (0, ty - 0.72, 23.5), (math.pi / 2, 0, 0), emit=1.6)
    return ell


def maracana_city():
    bright(-1.35, sun=4.5)
    plane("cground", (600, 600), (0, 0, -0.02), mat=flat_mat("cgr", (0.45, 0.47, 0.5), 0.9))
    plane("plaza", (130, 160), (0, 0, -0.01), mat=flat_mat("plz", (0.85, 0.82, 0.76), 0.8))
    for x in (-95, 95): box("road", (10, 600, 0.02), (x, 0, 0.01), flat_mat("croad", (0.25, 0.25, 0.27), 0.9))
    for y in (-110, 110): box("road", (600, 10, 0.02), (0, y, 0.01), flat_mat("croad", (0.25, 0.25, 0.27), 0.9))
    R = random.Random(19)
    cols = [SAT["cream"], (0.95, 0.6, 0.5), (0.6, 0.8, 0.95), (0.98, 0.85, 0.45), (0.75, 0.9, 0.75), (0.9, 0.9, 0.92), SAT["teal"], SAT["pink"]]
    k = 0
    for i in range(-6, 7):
        for j in range(-6, 8):
            x = i * 24 + R.uniform(-3, 3); y = j * 24 + R.uniform(-3, 3)
            if abs(x) < 85 and abs(y) < 100: continue
            tower(x, y, R.uniform(8, 14), R.uniform(8, 14), R.uniform(10, 50), cols[k % len(cols)], f"mt{k}"); k += 1
    for k in range(10):
        a = 2 * math.pi * k / 10; model("island_tree_01", (62 * math.cos(a) * 1.15, 72 * math.sin(a) * 1.15, 0), a, 3.0)
    return stadium()


def dining():
    """Family lunch: cream wall, long table with pot, plates and farofa."""
    bright(-1.55)
    plane("dfloor", (10, 10), (0, 1, 0), mat=flat_mat("dfl", (0.92, 0.9, 0.86), 0.5))
    box("dback", (9, 0.1, 3.0), (0, 3.4, 1.5), flat_mat("dwall", (0.98, 0.85, 0.45), 0.7))
    box("dwin", (1.3, 0.12, 1.0), (-1.9, 3.36, 1.75), flat_mat("dwinm", (0.6, 0.8, 1.0), 0.1, emit=(0.7, 0.85, 1.0), strength=0.6))
    box("dpic", (0.9, 0.04, 0.6), (1.6, 3.33, 1.8), flat_mat("dpicm", SAT["blue"], 0.5))
    soft_box("dtable", (1.15, 2.4, 0.06), (0, 1.4, 0.75), flat_mat("dtop", (0.98, 0.98, 0.98), 0.3), 0.02, 1)
    for ly in (0.4, 2.4): box("dleg", (0.9, 0.08, 0.72), (0, ly, 0.36), flat_mat("dlegm", (0.55, 0.32, 0.15), 0.4))
    for i, (x, y) in enumerate(((-0.35, 0.6), (-0.35, 1.4), (0.35, 0.6), (0.35, 1.4), (0, 2.35))):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=0.015, location=(x, y, 0.79)); bpy.context.object.data.materials.append(flat_mat("plate", (1, 1, 1), 0.3))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=0.14, location=(0.15, 1.35, 0.85)); bpy.context.object.data.materials.append(flat_mat("dpot", SAT["red"], 0.4))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.13, depth=0.1, location=(0.05, 1.75, 0.83)); bpy.context.object.data.materials.append(flat_mat("farofa", (0.92, 0.75, 0.45), 0.9))
    light("AREA", (0, -1.0, 2.7), 240, (1, 0.98, 0.95), target=(0, 1.4, 0.8), size=3.5)


# ---------------- shots ----------------
# cuts: 0 1.88 2.96 4.90 6.26 7.06 8.88 10.56 12.52 14.28 15.22 17.52 18.50 19.66 21.34 22.26 24.78 | 25.6
def shot_t01():
    """FRAME 0: Valdir on the sofa, phone at his mouth, gossiping into a voice note (0:41 recording card pops); Jefferson side-eyes."""
    frame0_t(); render(OUT)


def shot_t02():
    """'no grupo da família': phone screen, the 0:41 audio lands in FAMÍLIA UNIDA under Tia Cida's 'bom dia'."""
    phone_insert(f"{T19}/wa_sent.png", SAT["yellow"]); render(OUT)


def shot_t03():
    """'a maioria apaga pra todos': Valdir hunched over the phone jabbing, APAGAR PARA TODOS card."""
    v, j = sala_pair(vfc=dict(STARE, jawOpen=0.12, browInnerUp=0.8), jfc=DEADPAN)
    ph = make_phone(); dc = ui("ui_delete", 0.85, (-0.3, 0.1, 1.62))
    keep(v, lambda c: (phone_low(c, ph), pop_card(dc, 0, 6)))
    camera((-0.15, -1.55, 1.2), (-0.3, 0.6, 1.0), lens=35, dof=2.2, fstop=5)
    render(OUT)


def shot_t04():
    """'e finge que foi o filho': Valdir points straight at Jefferson; Jefferson frozen."""
    v, j = sala_pair(vfc=dict(DEADPAN, browInnerUp=0.5), jfc=dict(STARE, jawOpen=0.18))
    keep(v, lambda c: (point_at(c, bone_world(j, "mixamorig:Spine2"), "Left"), head_yaw(c, -20)))
    keep(j, lambda c: head_yaw(c, 30))
    camera((0.0, -2.0, 1.1), (0.05, 0.6, 1.0), lens=35, dof=2.6, fstop=6)
    render(OUT)


def shot_t05():
    """'Erro.': tight on Valdir, dead still, straight to lens."""
    v, j = sala_pair(vfc=DEADPAN)
    h = head(v)
    camera(h + Vector((0, -1.0, -0.02)), h + Vector((0, 0, -0.06)), lens=50, dof=1.0, fstop=4)
    globals()["PUSH"] = 0.14
    render(OUT)


def shot_t06():
    """'A tia já ouviu em 2x': Tia Cida in her armchair, phone at her ear, eyes wide; 2x audio card."""
    tia_room()
    c = tia_seated(dict(STARE, eyeWideLeft=1.0, eyeWideRight=1.0, mouthFrownLeft=0.5, mouthFrownRight=0.5))
    ph = make_phone("tphone")
    cd = ui("ui_2x", 0.85, (0.0, 0.1, 1.68))
    keep(c, lambda c_: (phone_low(c_, ph, jab=False, nod=6), pop_card(cd, 2, 8)))
    camera((0.35, -1.75, 1.2), (0.0, 0.5, 1.12), lens=35, dof=2.3, fstop=6)
    render(OUT)


def shot_t07():
    """'A solução tem três etapas': Valdir strides at camera down a bright toy-city street."""
    street_city()
    walker("valdir", 6, (10, 3.6, 0), 0, fc=DEADPAN)
    camera((10, -1.5, 1.45), (10, 3.6, 1.2), lens=38, dof=5.1, fstop=8)
    cam_track((0, -0.9, 0)); globals()["PUSH"] = 0.0
    render(OUT)


def shot_t08():
    """'Primeiro, mande outro áudio.': kitchen, standing, phone up to the mouth again, new recording card."""
    kitchen()
    v = person("valdir", None, 30, (0.0, 0.5, 0), 0, fc=DEADPAN)
    ph = make_phone(); cd = ui("ui_rec2", 0.8, (0.05, 0.3, 2.0))
    keep(v, lambda c: (voice_note(c, ph), pop_card(cd, 0, 6)))
    camera((0.0, -2.2, 1.5), (0.0, 0.5, 1.4), lens=35, dof=2.7, fstop=6)
    render(OUT)


def shot_t09():
    """'Mais longo. Sete minutos.': phone screen, the recording bar reads 7:00."""
    phone_insert(f"{T19}/wa_long.png", SAT["pink"], tilt=-8); render(OUT)


def shot_t10():
    """'Segundo,': Valdir walks up the path to the tia's yellow house (follow from behind)."""
    yellow_house(door_open=False)
    walker("valdir", 6, (0, -1.8, 0), math.pi, fc=DEADPAN)
    camera((0.0, -4.6, 1.55), (0.0, 2.2, 1.3), lens=35, dof=2.9, fstop=8)
    cam_track((0, 0.9, 0)); globals()["PUSH"] = 0.0
    render(OUT)


def shot_t11():
    """'vá até a casa da tia e repita ao vivo': doorway, Valdir says it to her face, phone still at his mouth; tia frozen."""
    yellow_house(door_open=True)
    c = person("dona_cida", None, 30, (0.1, 2.05, 0), -0.53, shirt_rgb=TIA_SHIRT, fc=dict(STARE, mouthFrownLeft=0.6, mouthFrownRight=0.6))
    v = person("valdir", None, 30, (-0.42, 1.2, 0), 2.61, fc=DEADPAN)
    ph = make_phone(); keep(v, lambda c_: voice_note(c_, ph))
    camera((1.7, -0.6, 1.5), (-0.2, 1.7, 1.4), lens=35, dof=2.8, fstop=5)
    render(OUT)


def shot_t12():
    """'Com legenda.': Jefferson beside him holding up a LEGENDA board: [ ELA FALA DEMAIS ]."""
    yellow_house(door_open=True)
    person("dona_cida", None, 30, (0.1, 2.05, 0), -0.3, shirt_rgb=TIA_SHIRT, fc=dict(STARE, mouthFrownLeft=0.6, mouthFrownRight=0.6))
    v = person("valdir", None, 30, (-0.5, 1.25, 0), 2.4, fc=DEADPAN)
    ph = make_phone(); keep(v, lambda c_: voice_note(c_, ph))
    j = person("jefferson", None, 30, (0.6, 1.0, 0), -0.15, fc=DEADPAN)
    keep(j, lambda c: both_up(c, 0.5))
    bd = card("legenda", f"{T19}/legenda.png", 1.0, (0.6, 0.92, 2.25), (math.pi / 2, 0, -0.15), emit=0.15)
    camera((0.15, -2.6, 1.6), (0.15, 1.4, 1.55), lens=28, dof=3.6, fstop=6)
    render(OUT)


def shot_t13():
    """'Terceiro,': aerial over the city onto the Maracanã bowl, the telão lit at the far end."""
    maracana_city()
    camera((55, -175, 95), (0, 5, 6), lens=35, dof=None)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_t14():
    """'alugue o telão do Maracanã e toque o áudio': pitch level, Valdir at the centre circle arms up, the giant audio on the telão behind."""
    bright(-1.35, sun=4.5)
    plane("cground", (400, 400), (0, 0, -0.02), mat=flat_mat("cgr", (0.45, 0.47, 0.5), 0.9))
    stadium()
    v = person("valdir", None, 30, (0, 8, 0), 0, fc=dict(GRIN, jawOpen=0.08))
    keep(v, lambda c: both_up(c))
    camera((0.0, 3.2, 1.25), (0.0, 50, 17), lens=24, dof=None)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_t15():
    """'no intervalo.': the whole stand frozen staring at the screen; Tia Cida front row centre."""
    bright(-1.35, sun=4.5)
    plane("cground", (400, 400), (0, 0, -0.02), mat=flat_mat("cgr", (0.45, 0.47, 0.5), 0.9))
    ell = stadium(near_empty=True)
    th = -math.pi / 2
    bases = [person(n, "Idle", 30, (0, 0, -60), math.pi, shirt_rgb=None, fc=STARE) for n in ("bruna", "seu_jorge", "jefferson")]
    cols = [SAT["red"], SAT["blue"], SAT["yellow"], SAT["green"], SAT["teal"], SAT["orange"], (0.95, 0.95, 0.95)]
    R = random.Random(15); k = 0
    for row in range(5):
        s = 1.025 + row * 0.02; z = 1.0 + 13.0 * (s - 1.0) / 0.32
        for col in range(11):
            x = -6.0 + col * 1.2 + R.uniform(-0.15, 0.15) + (0.6 if row % 2 else 0)
            if row == 0 and col == 5: continue
            y = ell(s, th).y * math.sqrt(max(0.0, 1 - (x / (34.0 * s)) ** 2))
            g = clone_char(bases[k % 3], Vector((x, y, z)), math.pi + R.uniform(-0.1, 0.1)); recolour(g, cols[k % len(cols)]); k += 1
    s = 1.025; z = 1.0 + 13.0 * (s - 1.0) / 0.32
    person("dona_cida", None, 30, (0.0, ell(s, th).y, z), math.pi, shirt_rgb=TIA_SHIRT, fc=dict(STARE, eyeWideLeft=1.0, eyeWideRight=1.0, mouthFrownLeft=0.6, mouthFrownRight=0.6))
    for b in bases: b["root"].location.z -= 60
    hy = ell(s, th).y
    camera((0.0, hy + 4.0, 1.9), (0.0, hy - 1.2, 2.75), lens=42, dof=4.0, fstop=4)
    globals()["PUSH"] = 0.08
    render(OUT)


def shot_t16():
    """'Agora a família inteira só fala com você por áudio,': Sunday lunch, everyone recording voice notes at the table; Valdir at the head listening."""
    dining()
    v = seated("valdir", 0.0, 2.75, None, DEADPAN)
    vp = make_phone("vp0"); v.setdefault("phones", []).append(vp); keep(v, phone_ear)
    seats = [("jefferson", -0.8, 0.6, math.pi / 2, None, "Right"), ("dona_cida", -0.8, 1.5, math.pi / 2, TIA_SHIRT, "Right"),
             ("seu_jorge", 0.8, 0.6, -math.pi / 2, SAT["orange"], "Left"), ("bruna", 0.8, 1.5, -math.pi / 2, SAT["green"], "Left")]
    imgs = ["ui_bubble", "ui_bubble2", "ui_bubble3", "ui_bubble"]
    for i, (n, x, y, r, rgb, side) in enumerate(seats):
        c = seat_side(n, x, y, r, rgb, DEADPAN); ph = make_phone(f"fp{i}")
        cd = card(f"bub{i}", f"{T19}/{imgs[i]}.png", 0.72, (x * 0.95, y - 0.05, 1.72 + 0.14 * (i % 2)), (math.pi / 2, 0, 0), emit=0.35)
        keep(c, lambda c_, ph=ph, side=side, cd=cd, i=i: (voice_note(c_, ph, side), pop_card(cd, 2 * i, 2 * i + 6)))
    camera((0.0, -1.9, 1.95), (0.0, 1.7, 1.05), lens=26, dof=3.9, fstop=6)
    render(OUT)


def shot_t17():
    """'porque…': hard cut back to the frame-0 sofa composition so the reel loops."""
    frame0_t(full=True); render(OUT)

