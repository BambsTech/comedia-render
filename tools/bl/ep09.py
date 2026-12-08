# EP09 "piada": copy of DgRhblSBnGZ (joke nobody laughs at) shot by shot. exec'd by shot.py after ep08.py.
T9 = ROOT + "/ep09_piada/tex"
BLUEWALL = (0.32, 0.5, 0.78)
TT = 0.76          # table top height
VX, VY = 0.0, -0.95  # where Valdir stands telling the joke (faces +Y, the table)


import os as _os
CURLAX = tuple(float(x) for x in _os.environ.get("CURLAX", "0,0,1").split(",")); CURLSG = float(_os.environ.get("CURLSG", "1"))


def shot_jhand():
    dining(); family(); v = valdir_at_table(); bpy.context.view_layer.update()
    hr = bone_world(v, "mixamorig:RightHand")
    camera((hr.x - 0.05, hr.y + 0.45, hr.z + 0.12), hr, lens=40, dof=0.45, fstop=4); render(OUT)


def curl(ch, side, fingers=("Middle", "Ring", "Pinky"), deg=75, straight=("Index", "Thumb")):
    """Absolute finger pose (rot_bone would accumulate across frames)."""
    pb = ch["arm"].pose.bones
    for k in fingers:
        for n in (1, 2, 3):
            b = f"mixamorig:{side}Hand{k}{n}"
            if b in pb: pb[b].rotation_mode = "QUATERNION"; pb[b].rotation_quaternion = Quaternion(CURLAX, math.radians(deg * CURLSG))
    for k in straight:
        for n in (1, 2, 3):
            b = f"mixamorig:{side}Hand{k}{n}"
            if b in pb: pb[b].rotation_mode = "QUATERNION"; pb[b].rotation_quaternion = (1, 0, 0, 0)


HZ = float(_os.environ.get("HZ", "0.2")); HX = float(_os.environ.get("HX", "0.0"))
ROLL = float(_os.environ.get("ROLL", "0"))


def finger_guns(ch, pump=True, both=True):
    t = FRAME / 30.0
    k = math.sin(2 * math.pi * 2.2 * t) if pump else 0.0
    for side, sx in (("Left", 1), ("Right", -1)):
        if side == "Left" and not both: continue
        aim_local(ch, f"mixamorig:{side}Arm", (sx * 0.25, -0.45, -0.85))
        aim_local(ch, f"mixamorig:{side}ForeArm", (sx * -0.75, -1, 0.65 + 0.3 * k))
        aim_local(ch, f"mixamorig:{side}Hand", (sx * HX, -1, HZ + 0.2 * k))
        pbh = ch["arm"].pose.bones[f"mixamorig:{side}Hand"]
        pbh.rotation_quaternion = pbh.rotation_quaternion @ Quaternion((0, 1, 0), math.radians(sx * ROLL))   # own-axis roll: thumb up
        curl(ch, side)
    rot_bone(ch, "mixamorig:Head", (0, 0, 1), 6 * k)
    rot_bone(ch, "mixamorig:Spine2", (1, 0, 0), 2.5 * k)
    bpy.context.view_layer.update()


MEGA = dict(GRIN, jawOpen=0.34, eyeWideLeft=1.0, eyeWideRight=1.0, mouthStretchLeft=1.0, mouthStretchRight=1.0)


def grin_fg(ch):
    face(ch, MEGA); finger_guns(ch)


def laugh(ch):
    """Laughing at his own joke: jaw flapping, head thrown back, right arm pointing at the family."""
    t = FRAME / 30.0
    h = abs(math.sin(2 * math.pi * 3.2 * t))
    f = dict(GRIN); f["jawOpen"] = 0.2 + 0.45 * h; f["eyeSquintLeft"] = f["eyeSquintRight"] = 0.6
    f["eyeWideLeft"] = f["eyeWideRight"] = 0.0
    face(ch, f)
    aim_local(ch, "mixamorig:RightArm", (-0.25, -1, 0.05))
    aim_local(ch, "mixamorig:RightForeArm", (-0.1, -1, 0.1))
    aim_local(ch, "mixamorig:RightHand", (-0.05, -1, 0.08))
    curl(ch, "Right")
    aim_local(ch, "mixamorig:LeftArm", (0.3, -0.25, -1))
    aim_local(ch, "mixamorig:LeftForeArm", (-0.9, -0.6, 0.1))   # hand on belly
    rot_bone(ch, "mixamorig:Head", (1, 0, 0), -14 - 10 * h)
    rot_bone(ch, "mixamorig:Spine1", (1, 0, 0), -5 * h)
    bpy.context.view_layer.update()


def arm_across(ch):
    """Eugene's frozen arm: right forearm locked across the chest."""
    aim_local(ch, "mixamorig:RightArm", (-0.3, -0.35, -1))
    aim_local(ch, "mixamorig:RightForeArm", (1, -0.45, 0.25))
    aim_local(ch, "mixamorig:RightHand", (1, -0.2, 0.1))
    bpy.context.view_layer.update()


def wchair(x, y, rot=0.0, aged=False):
    wood = flat_mat("chairwood" + ("_a" if aged else ""), (0.42, 0.42, 0.4) if aged else (0.42, 0.26, 0.14), 0.6)
    e = bpy.data.objects.new("wchair", None); scn.collection.objects.link(e)
    parts = [box("cseat", (0.46, 0.44, 0.05), (0, 0, 0.45), wood), box("cback", (0.46, 0.04, 0.5), (0, 0.22, 0.72), wood)]
    for lx in (-0.2, 0.2):
        for ly in (-0.19, 0.19): parts.append(box("cleg", (0.04, 0.04, 0.45), (lx, ly, 0.225), wood))
    for p in parts: p.parent = e
    e.location = (x, y, 0); e.rotation_euler.z = rot
    return e


def diner(name, x, y, rot, rgb=None, fc=None, aged=False):
    wchair(x, y, rot, aged)
    ch = person(name, "SittingChair", 30, (x, y, 0), rot, down=False, shirt_rgb=rgb, fc=fc or DEADPAN)
    q = Quaternion((0, 0, 1), rot)
    sit_at(ch, Vector((x, y, 0.47)) + q @ Vector((0, 0.02, 0)))
    for side, sx in (("Left", 1), ("Right", -1)):   # forearms resting on the table
        aim_local(ch, f"mixamorig:{side}Arm", (sx * 0.15, -0.45, -1))
        aim_local(ch, f"mixamorig:{side}ForeArm", (sx * -0.25, -1, 0.05))
    bpy.context.view_layer.update()
    return ch


def lamp_hang(x, y, aged=False):
    m = flat_mat("lampshade", (0.15, 0.35, 0.3), 0.4)
    bpy.ops.mesh.primitive_cone_add(radius1=0.3, radius2=0.08, depth=0.25, location=(x, y, 2.15)); bpy.context.object.data.materials.append(m)
    box("lampcord", (0.01, 0.01, 0.8), (x, y, 2.7), flat_mat("cord", (0.05, 0.05, 0.05), 0.5))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, location=(x, y, 2.04))
    bpy.context.object.data.materials.append(flat_mat("bulb", (1, 0.9, 0.7), 0.2, emit=(1, 0.85, 0.6), strength=30))
    light("SPOT", (x, y, 2.0), 380 if not aged else 160, (1, 0.85, 0.62), target=(x, y, 0), spot=110)


def table_set(aged=False):
    wood = flat_mat("dtw", (0.38, 0.24, 0.13), 0.6)
    box("dtable", (2.2, 1.05, 0.05), (0, 0.55, TT - 0.025), wood)
    for lx in (-1.0, 1.0):
        for ly in (0.12, 0.98): box("dleg", (0.07, 0.07, TT - 0.05), (lx, ly, (TT - 0.05) / 2), wood)
    cl = card("toalha", f"{T3}/toalha.png", 2.0, (0, 0.55, TT + 0.003), (0, 0, 0))
    if aged:
        for s in cl.data.materials: pass
    white = flat_mat("plate", (0.92, 0.92, 0.9) if not aged else (0.6, 0.58, 0.52), 0.3)
    for px, py in ((-0.5, 0.95), (0.5, 0.95), (0.85, 0.55), (-0.85, 0.55), (0.0, 0.2)):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=0.015, location=(px, py, TT + 0.012)); bpy.context.object.data.materials.append(white)
    # Sunday lunch: roast chicken, rice, farofa, guaraná
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.14, location=(0, 0.6, TT + 0.09)); o = bpy.context.object; o.scale = (1.3, 1, 0.65)
    o.data.materials.append(flat_mat("frango", (0.7, 0.38, 0.12) if not aged else (0.25, 0.22, 0.15), 0.5))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.16, depth=0.02, location=(0, 0.6, TT + 0.015)); bpy.context.object.data.materials.append(white)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.1, depth=0.09, location=(-0.42, 0.55, TT + 0.045)); bpy.context.object.data.materials.append(white)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.085, location=(-0.42, 0.55, TT + 0.09)); bpy.context.object.scale.z = 0.4
    bpy.context.object.data.materials.append(flat_mat("arroz", (0.96, 0.95, 0.9) if not aged else (0.5, 0.5, 0.45), 0.8))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.26, location=(0.4, 0.6, TT + 0.13))
    bpy.context.object.data.materials.append(flat_mat("guarana", (0.05, 0.4, 0.12), 0.15))
    box("rotulo", (0.082, 0.082, 0.08), (0.4, 0.6, TT + 0.12), flat_mat("rot", (0.85, 0.1, 0.1), 0.5))


def dining(night_out=False, aged=False, wall_sheets=False):
    """Blue dining room: window + city behind Valdir (y<0), family round the table, door on the right wall."""
    global EXPO, VT; EXPO = -0.35 if not night_out else -0.15; VT = "AgX"
    world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.15)
    tint = BLUEWALL if not aged else (0.4, 0.5, 0.62)
    wallm = tex_mat("bwall" + ("a" if aged else ""), "painted_plaster_wall", 0.6, tint=tint)
    plane("floor", (8, 8), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.8, 0.6, 0.45) if not aged else (0.5, 0.45, 0.4)))
    plane("ceil", (8, 8), (0, 0, 2.9), rot=(math.pi, 0, 0), mat=flat_mat("ceil", (0.9, 0.9, 0.88), 0.9))
    plane("wback", (7, 2.9), (0, 2.4, 1.45), rot=(math.pi / 2, 0, math.pi), mat=wallm)
    for sx in (-1, 1): plane("wside", (6, 2.9), (sx * 2.6, 0, 1.45), rot=(math.pi / 2, 0, -sx * math.pi / 2), mat=wallm)
    # front wall (behind Valdir) with a big window; split around the opening
    for x0, w in ((-2.05, 1.1), (2.05, 1.1)): box("wfront", (w, 0.12, 2.9), (x0, -2.2, 1.45), wallm)
    box("wfront_lo", (3.0, 0.12, 0.9), (0, -2.2, 0.45), wallm); box("wfront_hi", (3.0, 0.12, 0.5), (0, -2.2, 2.65), wallm)
    trim = flat_mat("wtrim", (0.95, 0.95, 0.93), 0.4)
    for x in (-1.5, 0, 1.5): box("mull", (0.06, 0.16, 1.5), (x, -2.2, 1.65), trim)
    box("sill", (3.1, 0.25, 0.06), (0, -2.15, 0.9), trim); box("mullh", (3.0, 0.16, 0.06), (0, -2.2, 2.4), trim)
    city = card("city", f"{T9}/{'city_night' if night_out else 'city'}.png", 9.0, (0, -5.5, 1.6), (math.pi / 2, 0, 0), emit=1.0 if not night_out else 1.6)
    # door on the right wall
    box("door", (0.08, 0.95, 2.1), (2.56, -1.3, 1.05), flat_mat("doorw", (0.55, 0.33, 0.18), 0.5))
    box("dframe", (0.06, 1.1, 2.2), (2.58, -1.3, 1.1), trim)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, location=(2.5, -0.95, 1.0)); bpy.context.object.data.materials.append(flat_mat("brass", (0.85, 0.65, 0.2), 0.25))
    box("plaque", (0.02, 0.06, 0.12), (2.51, -0.95, 0.92), flat_mat("brass", (0.85, 0.65, 0.2), 0.25))
    table_set(aged)
    lamp_hang(0, 0.55, aged)
    light("AREA", (0, -1.8, 2.5), 150 if not night_out else 60, (0.85, 0.92, 1.0) if not night_out else (0.6, 0.7, 1.0), target=(0, 0.5, 1.0), size=2.5)
    if aged: cobwebs()
    if wall_sheets: sheets_wall()


def family(fc=None, aged=False):
    F = {}
    F["cida"] = diner("dona_cida", -0.5, 1.4, 0.0, (0.75, 0.2, 0.25), fc, aged)
    F["jorge"] = diner("seu_jorge", 0.5, 1.4, 0.0, (0.25, 0.35, 0.6), fc, aged)
    F["bruna"] = diner("bruna", 1.45, 0.55, math.radians(-90), RED, fc, aged)
    F["jeff"] = diner("jefferson", -1.45, 0.55, math.radians(90), None, fc, aged)
    return F


def red_cup(ch):
    m = flat_mat("redcup", (0.85, 0.08, 0.08), 0.3)
    bpy.ops.mesh.primitive_cone_add(radius1=0.035, radius2=0.045, depth=0.11); c = bpy.context.object; c.data.materials.append(m)
    return c


def cobweb(loc, rot, w=0.9):
    im = bpy.data.images.load(f"{T9}/cobweb.png")
    m = bpy.data.materials.new("web"); m.use_nodes = True; nt = m.node_tree
    out = nt.nodes["Material Output"]; b = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = im
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader")
    b.inputs["Base Color"].default_value = (0.9, 0.9, 0.9, 1); b.inputs["Emission Color"].default_value = (1, 1, 1, 1); b.inputs["Emission Strength"].default_value = 0.4
    nt.links.new(t.outputs["Alpha"], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(b.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    try: m.blend_method = "HASHED"
    except Exception: pass
    bpy.ops.mesh.primitive_plane_add(size=w, location=loc); o = bpy.context.object; o.rotation_euler = rot; o.data.materials.append(m)
    return o


def cobwebs():
    cobweb((-2.1, 1.95, 2.45), (math.pi / 2, 0, math.pi), 1.1)
    cobweb((2.1, 1.95, 2.45), (math.pi / 2, 0, math.pi * 1.5), 1.1)
    cobweb((-0.75, 0.55, 2.15), (math.pi / 2, 0, 0), 0.8)    # lamp to table corner
    cobweb((1.0, 0.1, 1.2), (math.pi / 2, 0, 0.3), 0.9)       # table end to chair
    cobweb((-1.05, 1.0, 1.05), (math.pi / 2, 0, math.pi), 0.8)
    leaf = flat_mat("ivy", (0.12, 0.4, 0.12), 0.6)
    import random as _r; R = _r.Random(4)
    for k in range(70):   # ivy creeping over the table and the back wall
        if k < 40: p = (R.uniform(-1.05, 1.05), R.choice([0.05, 1.05]) + R.uniform(-0.05, 0.05), TT + 0.03)
        else: p = (R.uniform(-2.4, -1.4), 2.33, R.uniform(0.2, 2.4))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=R.uniform(0.04, 0.08), location=p); o = bpy.context.object
        o.scale = (1, 0.6, 0.4); o.rotation_euler.z = R.uniform(0, 3); o.data.materials.append(leaf)
    for x in (-1.9, 1.9):   # potted plants grown huge
        bpy.ops.mesh.primitive_cylinder_add(radius=0.18, depth=0.35, location=(x, 2.0, 0.17)); bpy.context.object.data.materials.append(flat_mat("pot", (0.6, 0.3, 0.15), 0.7))
        for k in range(9):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.25, location=(x + R.uniform(-0.3, 0.3), 2.0 + R.uniform(-0.2, 0.2), 0.5 + k * 0.2)); bpy.context.object.data.materials.append(leaf)


def sheets_wall():
    for i in range(10):
        x = -2.2 + (i % 5) * 0.55 + (0.12 if i // 5 else 0); z = 1.35 + (i // 5) * 0.55
        card(f"sheet{i}", f"{T9}/sheet{i % 4}.png", 0.5, (x, 2.38, z), (math.pi / 2, 0, 0.06 * (i % 3 - 1)))


def whiteboard(x=-1.35, y=-0.75, rot=math.radians(155)):
    e = bpy.data.objects.new("wb", None); scn.collection.objects.link(e)
    fr = flat_mat("wbframe", (0.7, 0.7, 0.72), 0.3)
    parts = [box("wbf", (1.5, 0.04, 1.0), (0, 0.01, 1.45), fr)]
    for lx in (-0.65, 0.65): parts.append(box("wbleg", (0.04, 0.04, 1.0), (lx, 0.02, 0.5), fr))
    b = card("board", f"{T9}/board.png", 1.42, (0, -0.012, 1.45), (math.pi / 2, 0, 0), emit=0.25)
    parts.append(b)
    for p in parts: p.parent = e
    e.location = (x, y, 0); e.rotation_euler.z = rot
    return e


def beard(ch, grey=True):
    """Ten-years beard: a lumpy grey mass parented to the head bone."""
    m = flat_mat("beard", (0.72, 0.72, 0.7) if grey else (0.15, 0.1, 0.08), 0.9)
    bpy.context.view_layer.update()
    hd = bone_world(ch, "mixamorig:Head"); q = ch["root"].matrix_world.to_quaternion()
    import random as _r; R = _r.Random(2)
    objs = []
    for k in range(14):
        off = Vector((R.uniform(-0.07, 0.07), -0.08 + R.uniform(-0.02, 0.02), -0.04 - R.uniform(0, 0.2)))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=R.uniform(0.04, 0.065), location=hd + q @ off); o = bpy.context.object
        o.data.materials.append(m); objs.append(o)
    for o in objs:
        mw = o.matrix_world.copy(); o.parent = ch["arm"]; o.parent_type = "BONE"; o.parent_bone = "mixamorig:Head"; o.matrix_world = mw
    return objs


def valdir_at_table(fc=GRIN, fn=grin_fg, x=VX, y=VY, rot=math.pi):
    v = person("valdir", "Idle", 30, (x, y, 0), rot, fc=fc)
    if fn: keep(v, fn)
    return v


# ---------------- 0–7 s: the joke ----------------
def shot_j01():
    """FRAME 0 HOOK: Valdir huge in frame, toothy grin, finger guns pumping, window + city behind him."""
    dining(); family()
    v = valdir_at_table()
    h = head(v)
    light("AREA", (VX + 0.4, 0.4, 1.9), 120, (1, 0.92, 0.82), target=h, size=1.2)   # key on his face
    camera((VX + 0.04, VY + 0.72, 1.45), h + Vector((0, 0, -0.25)), lens=22, dof=0.72, fstop=2.8)
    render(OUT)


def shot_j02():
    """Over his shoulder: the whole family at the table, staring. Nobody laughs."""
    dining(); family()
    v = valdir_at_table()
    camera((VX - 0.45, VY - 0.85, 1.75), (0.05, 1.2, 1.05), lens=26, dof=2.4, fstop=4)
    render(OUT)


def shot_j03():
    """He laughs at his own joke, pointing at them."""
    dining(); family()
    v = valdir_at_table(fn=laugh)
    h = head(v)
    light("AREA", (VX + 0.4, 0.4, 1.9), 120, (1, 0.92, 0.82), target=h, size=1.2)
    camera((VX + 0.55, 0.15, 1.45), h + Vector((-0.1, 0, -0.28)), lens=26, dof=1.3, fstop=3.5)
    render(OUT)


def shot_j04():
    """'Isso é um ERRO!': straight face, close."""
    dining(); family()
    v = valdir_at_table(fc=DEADPAN, fn=None)
    h = head(v)
    light("AREA", (VX + 0.4, 0.4, 1.9), 120, (1, 0.92, 0.82), target=h, size=1.2)
    camera((VX - 0.05, VY + 0.75, 1.62), h + Vector((0, 0, -0.06)), lens=35, dof=0.8, fstop=2.8)
    render(OUT)


def shot_j05():
    """'Veja bem: eles não entenderam': Bruna sips from a red cup, blank; Seu Jorge blank beside."""
    dining(); F = family()
    v = valdir_at_table(fn=None, fc=DEADPAN)
    b = F["bruna"]; cup = red_cup(b)
    def sip(ch):
        reach(ch, "Right", (0.0, -0.13, 0.02), "mouth9")
        bpy.context.view_layer.update()
        pbn = ch["arm"].pose.bones["mixamorig:RightHand"]; tip = ch["arm"].matrix_world @ pbn.tail
        cup.location = tip + ch["root"].matrix_world.to_quaternion() @ Vector((0.0, -0.02, 0.0))
        curl(ch, "Right", ("Index", "Middle", "Ring", "Pinky"), 55, ())
    keep(b, sip)
    hb = head(b)
    light("AREA", (0.6, 0.0, 1.6), 90, (1, 0.92, 0.82), target=hb, size=1.0)
    camera((0.55, 0.2, 1.3), hb + Vector((0.15, 0.35, -0.15)), lens=30, dof=0.9, fstop=2.8)
    render(OUT)


def shot_j06():
    """'São três passos!': Valdir side-on at the window, city outside."""
    dining(); family()
    v = person("valdir", "Idle", 30, (0.2, -1.85, 0), math.radians(90), fc=DEADPAN)
    keep(v, lambda ch: (aim_local(ch, "mixamorig:RightArm", (-0.3, -0.4, -1)), aim_local(ch, "mixamorig:RightForeArm", (0.2, -1, 0.9)),
                        aim_local(ch, "mixamorig:RightHand", (0.1, -0.3, 1)), curl(ch, "Right", ("Pinky", "Thumb"), straight=("Index", "Middle", "Ring"))))
    h = head(v)
    light("AREA", (0.8, -1.0, 2.0), 90, (1, 0.92, 0.82), target=h, size=1.2)
    camera((1.5, -1.35, 1.5), h + Vector((-0.35, -0.05, -0.15)), lens=30, dof=1.4, fstop=3.5)
    render(OUT)


# ---------------- Step 1: lock the door, swallow the key, eye contact ----------------
def shot_j07():
    """'Primeiro: tranque a porta': walks at camera toward the door, arm frozen across his chest."""
    dining(); family()
    v = walker("valdir", 8, (-0.7, -1.4, 0), math.radians(90), fc=DEADPAN)
    WALKERS[-1] = (v, "Walking", 8, 0.98); keep(v, arm_across)
    camera((1.6, -1.3, 1.45), (-0.5, -1.4, 1.35), lens=30, dof=2.1, fstop=4); cam_track((0.95, 0, 0))
    render(OUT)


KEY = {}
def shot_j08():
    """'Engula a chave': from behind at the door; turns the key, then it goes into his mouth."""
    dining(); family()
    v = person("valdir", "Idle", 30, (2.12, -1.0, 0), math.radians(90), fc=DEADPAN)
    key = box("key", (0.012, 0.07, 0.02), (2.5, -0.95, 0.92), flat_mat("brass", (0.85, 0.65, 0.2), 0.25))
    def lock_swallow(ch):
        f = FRAME
        if f < 22:   # hand on the key in the lock, turning
            aim_local(ch, "mixamorig:RightArm", (-0.15, -0.6, -0.75)); aim_local(ch, "mixamorig:RightForeArm", (-0.05, -1, 0.0))
            aim_bone(ch, "mixamorig:RightHand", Vector((2.5, -0.95, 0.95)) - bone_world(ch, "mixamorig:RightHand"))
            rot_bone(ch, "mixamorig:RightHand", (0, 1, 0), min(f, 12) * 7)
            key.location = (2.49, -0.95, 0.92)
        else:
            reach(ch, "Right", (0.0, -0.13, 0.0), "mouth8")
            bpy.context.view_layer.update()
            key.location = bone_world(ch, "mixamorig:RightHand") + ch["root"].matrix_world.to_quaternion() @ Vector((0, -0.08, 0.03))
            g = min(1.0, (f - 22) / 10)
            face(ch, {"jawOpen": 0.45 * g, "mouthFunnel": 0.3 * g})
            rot_bone(ch, "mixamorig:Head", (1, 0, 0), -12 * g)
    keep(v, lock_swallow)
    camera((1.05, -0.55, 1.65), (2.3, -1.05, 1.3), lens=28, dof=1.3, fstop=3.5)
    render(OUT)


def shot_j09():
    """'Olhe nos olhos': extreme close-up, wide unblinking stare."""
    dining(); family()
    v = valdir_at_table(fc=dict(STARE, eyeWideLeft=1, eyeWideRight=1, browInnerUp=0.3), fn=None)
    h = head(v)
    light("AREA", (VX, 0.0, 1.7), 90, (1, 0.92, 0.82), target=h, size=0.8)
    camera((VX, VY + 0.42, h.z + 0.02), h + Vector((0, 0, 0.0)), lens=40, dof=0.33, fstop=5.6)
    render(OUT)


# ---------------- Step 2: explain it on a whiteboard, nobody leaves ----------------
def shot_j10():
    """'Segundo: explique a piada. Com um quadro branco.': board beside him, he points, family seated watching."""
    dining(); family()
    whiteboard()
    v = person("valdir", "Idle", 30, (-0.5, -0.95, 0), math.radians(160), fc=dict(GRIN, jawOpen=0.15))
    def point_board(ch):
        aim_local(ch, "mixamorig:LeftArm", (1, -0.25, 0.15)); aim_local(ch, "mixamorig:LeftForeArm", (1, -0.3, 0.25 + 0.08 * math.sin(FRAME / 4)))
        aim_local(ch, "mixamorig:LeftHand", (1, -0.2, 0.25)); curl(ch, "Left")
    keep(v, point_board)
    camera((0.95, 1.85, 1.7), (-0.75, -0.75, 1.3), lens=24, dof=3.2, fstop=5.6)
    render(OUT)


def shot_j11():
    """'Ninguém sai.': night outside now, he faces them over the table, creepy smile."""
    dining(night_out=True); family()
    whiteboard()
    v = valdir_at_table(fc=CREEPY, fn=None)
    h = head(v)
    light("AREA", (VX, 0.2, 1.4), 70, (1, 0.85, 0.7), target=h, size=0.8)   # under-lit from the table
    camera((VX + 0.06, VY + 0.62, 1.42), h + Vector((0, 0, -0.08)), lens=28, dof=0.62, fstop=2.8)
    render(OUT)


# ---------------- Step 3: wait. Ten years. ----------------
def shot_j12():
    """'Terceiro: espere. Dez anos.': the same table, cobwebs, ivy, dust; family frozen in place."""
    dining(aged=True, wall_sheets=True); F = family(aged=True)
    beard(F["jorge"]); beard(F["jeff"], grey=False)
    camera((0.0, -1.7, 1.75), (0.0, 1.0, 1.0), lens=24, dof=2.8, fstop=5.6)
    render(OUT)


def shot_j13():
    """'Mesma sala, mesma piada.': grin + finger guns again in the cobweb room, wall of diagrams behind."""
    dining(aged=True, wall_sheets=True); F = family(aged=True)
    beard(F["jorge"])
    v = valdir_at_table(x=-0.9, y=1.55, rot=0.0)   # standing at the back wall, facing camera
    h = head(v)
    light("AREA", (-0.9, 0.6, 1.9), 110, (1, 0.92, 0.82), target=h, size=1.2)
    camera((-0.85, 0.85, 1.5), h + Vector((0, 0, -0.25)), lens=24, dof=0.72, fstop=3.5)
    render(OUT)


def shot_j14():
    """'Alguém vai ter que rir, porque...': beside aged bearded Seu Jorge, grinning, then hard cut."""
    dining(aged=True, wall_sheets=True); F = family(aged=True)
    beard(F["jorge"])
    v = person("valdir", "Idle", 30, (0.95, 1.55, 0), 0.0, fc=GRIN)
    keep(v, lambda ch: (rot_bone(ch, "mixamorig:Spine1", (1, 0, 0), 10), rot_bone(ch, "mixamorig:Neck", (0, 0, 1), -8)))
    hj = head(F["jorge"])
    light("AREA", (0.7, 0.6, 1.8), 110, (1, 0.92, 0.82), target=hj, size=1.2)
    camera((0.6, 0.35, 1.45), hj + Vector((0.22, 0, 0.1)), lens=30, dof=1.2, fstop=3.2)
    render(OUT)
