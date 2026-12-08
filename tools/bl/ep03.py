# EP03 "aceno" (copy of Df_vZzphGga) — 21 shots, exec'd inside shot.py after ep02.py.
T3 = ROOT + "/ep03_aceno/tex"
RED = (0.75, 0.08, 0.08)
WAVE_BOTH = True


# ---------- helpers ----------
def clone_char(ch, loc=None, rot_z=None):
    m = {}
    for o in [ch["arm"]] + ch["meshes"]:
        c = o.copy(); scn.collection.objects.link(c); m[o] = c
    for o, c in m.items():
        if o.parent in m: c.parent = m[o.parent]
        for md in c.modifiers:
            if md.type == "ARMATURE" and md.object in m: md.object = m[md.object]
            if md.type == "VERTEX_WEIGHT_PROXIMITY" and md.target in m: md.target = m[md.target]
    n = dict(arm=m[ch["arm"]], meshes=[m[o] for o in ch["meshes"]], body=m[ch["body"]], name=ch["name"])
    n["root"] = n["arm"]; CHARS.append(n)
    if loc is not None: n["root"].location = loc
    if rot_z is not None: n["root"].rotation_mode = "XYZ"; n["root"].rotation_euler = (0, 0, rot_z)
    bpy.context.view_layer.update()
    return n


def recolour(ch, rgb, key="casualsuit", region=0.58, whole=False):
    """Own material copy on this character's clothes mesh, tinted (shirt only, or whole garment)."""
    for o in ch["meshes"]:
        if key in o.name:
            src = o.material_slots[0].material
            m = src.copy(); o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = m
            nt = m.node_tree; p = nt.nodes["Principled BSDF"]
            mixes = [n for n in nt.nodes if n.type == "MIX" and n.data_type == "RGBA"]
            if mixes and not whole:
                mixes[-1].inputs[7].default_value = (*rgb, 1)
            else:
                for l in list(p.inputs["Base Color"].links): nt.links.remove(l)
                p.inputs["Base Color"].default_value = (*rgb, 1)
            p.inputs["Roughness"].default_value = 0.6 if whole else 0.85


def suit(ch, rgb, key="elegantsuit"):
    for o in ch["meshes"]:
        if key in o.name:
            hide_skin_under(ch["body"], o)
            m = o.data.materials[0]; nt = m.node_tree; p = nt.nodes["Principled BSDF"]
            src = p.inputs["Base Color"].links[0].from_socket if p.inputs["Base Color"].links else None
            mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
            mix.inputs["Factor"].default_value = 1.0
            if src: nt.links.new(src, mix.inputs[6])
            mix.inputs[7].default_value = (*rgb, 1)
            nt.links.new(mix.outputs[2], p.inputs["Base Color"])
            p.inputs["Roughness"].default_value = 0.55


def white_dress(ch):
    for o in ch["meshes"]:
        if "elegantsuit" in o.name:
            hide_skin_under(ch["body"], o)
            m = o.data.materials[0]; p = m.node_tree.nodes["Principled BSDF"]
            for l in list(p.inputs["Base Color"].links): m.node_tree.links.remove(l)
            p.inputs["Base Color"].default_value = (0.95, 0.94, 0.92, 1); p.inputs["Roughness"].default_value = 0.5
            p.inputs["Sheen Weight"].default_value = 0.5
    hips = bone_world(ch, "mixamorig:Hips"); hd = bone_world(ch, "mixamorig:Head")
    wm = flat_mat("dress", (0.95, 0.94, 0.92), 0.5)
    bpy.ops.mesh.primitive_cone_add(radius1=0.55, radius2=0.17, depth=hips.z + 0.05, location=(hips.x, hips.y, (hips.z + 0.05) / 2))
    sk = bpy.context.object; sk.data.materials.append(wm)
    for poly in sk.data.polygons: poly.use_smooth = True
    vm = flat_mat("veil", (1, 1, 1), 0.4); vm.surface_render_method = "BLENDED"
    vm.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.45
    bpy.ops.mesh.primitive_cone_add(radius1=0.34, radius2=0.1, depth=1.0, location=(hd.x, hd.y + 0.05, hd.z - 0.35))
    v = bpy.context.object; v.data.materials.append(vm)
    for poly in v.data.polygons: poly.use_smooth = True


def stole(ch):
    n = bone_world(ch, "mixamorig:Neck"); h = bone_world(ch, "mixamorig:Hips")
    pm = flat_mat("stole", (0.35, 0.05, 0.45), 0.6)
    for sx in (-0.08, 0.08):
        box("stole", (0.07, 0.02, n.z - h.z - 0.05), (n.x + sx, n.y - 0.13, (n.z + h.z) / 2), pm)


def sit_at(ch, seat):
    """Shift a sitting-posed character so his hips sit at world point `seat`."""
    hp = bone_world(ch, "mixamorig:Hips")
    ch["root"].location += Vector(seat) - hp + Vector((0, 0, 0.1))
    bpy.context.view_layer.update()


def lap_arms(ch):
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(ch, f"mixamorig:{side}Arm", (sx * 0.12, -0.35, -1))
        aim_local(ch, f"mixamorig:{side}ForeArm", (sx * -0.15, -1, -0.15))
    bpy.context.view_layer.update()


def both_up(ch, spread=0.45):
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(ch, f"mixamorig:{side}Arm", (sx * spread, -0.1, 1))
        aim_local(ch, f"mixamorig:{side}ForeArm", (sx * 0.15, -0.1, 1))
        aim_local(ch, f"mixamorig:{side}Hand", (sx * 0.05, -0.15, 1))
    for pb in ch["arm"].pose.bones:
        if ("LeftHand" in pb.name or "RightHand" in pb.name) and not pb.name.endswith("Hand"):
            pb.rotation_quaternion = (1, 0, 0, 0)
    ph = (hash(ch["arm"].name) % 7) * 0.9
    for side, sg in (("Left", 1), ("Right", -1)):
        rot_bone(ch, f"mixamorig:{side}ForeArm", (0, 0, 1), sg * 14 * math.sin(2 * math.pi * 1.8 * FRAME / 30 + ph))
    bpy.context.view_layer.update()


def wave_local(ch):
    """Wave. Valdir waves with his LEFT arm (as in the reference), everyone else the right."""
    side, sx = ("Left", -1) if ch.get("name") == "valdir" else ("Right", 1)
    aim_local(ch, f"mixamorig:{side}Arm", (-0.6 * sx, -0.2, 0.9))
    aim_local(ch, f"mixamorig:{side}ForeArm", (0.1 * sx, -0.2, 1))
    aim_local(ch, f"mixamorig:{side}Hand", (-0.1 * sx, -0.25, 1))
    for pb in ch["arm"].pose.bones:
        if f"{side}Hand" in pb.name and pb.name != f"mixamorig:{side}Hand": pb.rotation_quaternion = (1, 0, 0, 0)
    ph = (hash(ch["arm"].name) % 7) * 0.9
    rot_bone(ch, f"mixamorig:{side}ForeArm", (0, 0, 1), 16 * sx * math.sin(2 * math.pi * 2.0 * FRAME / 30 + ph))
    bpy.context.view_layer.update()


def hair_fix(ch):
    """Hand smoothing the top of his bald head."""
    aim_local(ch, "mixamorig:RightArm", (-0.45, 0.05, 1))
    bpy.context.view_layer.update()
    top = bone_world(ch, "mixamorig:Head") + Vector((0, 0, 0.2))
    aim_bone(ch, "mixamorig:RightForeArm", top - bone_world(ch, "mixamorig:RightForeArm"))
    aim_local(ch, "mixamorig:RightHand", (1, 0.1, -0.5))
    bpy.context.view_layer.update()


# ---------- sets ----------
def day_street():
    day()
    plane("pave", (2.6, 90), (0, 30, 0.012), mat=tex_mat("pave", "cobblestone_floor_001", 0.7, tint=(0.85, 0.85, 0.85)))
    plane("road", (14, 90), (-8.3, 30, 0.0), mat=tex_mat("asphalt", "asphalt_02", 0.25))
    plane("grass", (40, 90), (21.3, 30, 0.0), mat=tex_mat("grass", "sparse_grass", 0.5, tint=(0.75, 0.95, 0.6)))
    hedge = flat_mat("hedge", (0.12, 0.35, 0.1), 0.9)
    soft_box("hedge", (0.7, 80, 0.95), (1.75, 32, 0.47), hedge, 0.1, 1)
    for i in range(8):
        model("street_lamp_01", (-1.05, -4 + i * 11, 0), math.pi / 2, 1.0)
        model("island_tree_01", (3.6, 2 + i * 9, 0), i * 0.7, 1.0)
    for i, tint in enumerate([(0.7, 0.85, 1.0), (1.0, 0.92, 0.8), (1.0, 0.8, 0.75), (0.85, 1.0, 0.85)]):
        house(10, 4 + i * 13, rot=-math.pi / 2, siding=tex_mat(f"sid{i}", "weathered_plank_siding", 0.5, tint=tint))


def walker(name, frame, loc, rot_z, fc=None, rgb=None, anim="Walking"):
    ch = person(name, anim, frame, loc, rot_z, shirt_rgb=rgb, down=False, fc=fc)
    if anim == "Walking": WALKERS.append((ch, anim, frame, 0.9))
    return ch


def cam_track(v): globals()["CAMVEL"] = v


def hair_stroke(ch):
    """hair_fix plus three slow strokes over the bald head."""
    hair_fix(ch)
    k = math.sin(2 * math.pi * 1.4 * FRAME / 30)
    rot_bone(ch, "mixamorig:RightForeArm", (0, 0, 1), 9 * k)


def lamppost(x=0.0, y=0.0, h=5.0):
    metal = flat_mat("pole", (0.08, 0.09, 0.1), 0.4)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.09, depth=h, location=(x, y, h / 2))
    bpy.context.object.data.materials.append(metal)
    box("bar", (1.4, 0.12, 0.1), (x + 0.6, y, h - 0.05), metal)
    box("lamphead", (0.5, 0.3, 0.14), (x + 1.25, y, h - 0.15), metal)
    box("lampglow", (0.42, 0.24, 0.02), (x + 1.25, y, h - 0.23), flat_mat("lampglow", (1, 0.85, 0.6), 0.2, emit=(1, 0.8, 0.5), strength=40))
    light("SPOT", (x + 1.25, y, h - 0.3), 600, (1.0, 0.8, 0.5), target=(x + 1.25, y, 0), spot=70)
    light("POINT", (x + 1.0, y - 0.3, h - 0.1), 40, (1.0, 0.8, 0.5))


def night_street():
    night(-0.2, (2.5, 7, 0.4))
    sky = bpy.data.worlds["W"].node_tree.nodes["Background"]; sky.inputs["Strength"].default_value = 0.12
    plane("pave", (2.6, 90), (0, 30, 0.012), mat=tex_mat("pave", "cobblestone_floor_001", 0.7, tint=(0.5, 0.5, 0.6)))
    plane("road", (14, 90), (-8.3, 30, 0.0), mat=tex_mat("asphalt", "asphalt_02", 0.25, tint=(0.4, 0.4, 0.5)))
    plane("grass", (40, 90), (21.3, 30, 0.0), mat=tex_mat("grass", "sparse_grass", 0.5, tint=(0.3, 0.4, 0.35)))
    soft_box("hedge", (0.7, 80, 0.95), (1.75, 32, 0.47), flat_mat("hedge", (0.05, 0.14, 0.05), 0.9), 0.1, 1)
    light("AREA", (4, -6, 9), 120, (0.35, 0.45, 1.0), target=(0, 0, 0), size=8)  # moon
    light("AREA", (0.5, -4, 2.2), 60, (0.5, 0.6, 1.0), target=(0, 2, 1.4), size=3)  # soft front fill
    # deep-blue sky backdrop
    w = bpy.data.worlds["W"]; nt = w.node_tree
    bg2 = nt.nodes.new("ShaderNodeBackground"); bg2.inputs["Color"].default_value = (0.02, 0.04, 0.2, 1); bg2.inputs["Strength"].default_value = 1
    lp = nt.nodes.new("ShaderNodeLightPath"); mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0]); nt.links.new(nt.nodes["Background"].outputs[0], mix.inputs[1])
    nt.links.new(bg2.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], nt.nodes["World Output"].inputs["Surface"])


# ---------- DAY (0–10.6 s) ----------
def upright(j):
    for b in ("Spine", "Spine1", "Spine2"): aim_local(j, f"mixamorig:{b}", (0, 0.04, 1))
    aim_local(j, "mixamorig:Neck", (0, -0.05, 1)); aim_local(j, "mixamorig:Head", (0, -0.03, 1))


def shot_e01():
    """Frame 0: camera on Jefferson's shoulder, he waves; Valdir close ahead waving back; Bruna behind."""
    day_street()
    j = walker("jefferson", 12, (-0.5, -0.4, 0), math.pi); keep(j, wave_local)
    v = walker("valdir", 20, (0.45, 2.9, 0), 0, fc=GRIN); keep(v, wave_local); WALKERS[-1] = (v, "Walking", 20, 0.35)
    b_ = None
    b = walker("bruna", 5, (-0.05, 4.6, 0), 0, rgb=RED)
    camera((0.1, -2.5, 1.15), (0.2, 2.5, 1.3), lens=26, dof=4.9, fstop=5.6); cam_track((0, 0.9, 0))
    render(OUT)


def shot_e02():
    """Ref 1.2-2.2s: Valdir has STOPPED, faces camera still waving; Jefferson's arm in the left of frame; Bruna walks up behind."""
    day_street()
    j = walker("jefferson", 22, (-0.6, 0.6, 0), math.pi); keep(j, wave_local)
    v = person("valdir", "Idle", 30, (0.3, 2.3, 0), 0, fc=GRIN, down=False); keep(v, wave_local)
    b = walker("bruna", 18, (-0.2, 4.6, 0), 0, rgb=RED); WALKERS[-1] = (b, "Walking", 18, 0.5)
    camera((0.15, -1.3, 1.25), (0.3, 2.3, 1.35), lens=26, dof=3.6, fstop=5.6)
    render(OUT)


def look_back(ch):
    """Ref 2.2-4s: arm stays up, head turns over his right shoulder to check who's behind him, then holds."""
    wave_local(ch)
    k = min(1.0, FRAME / 9.0); k = k * k * (3 - 2 * k)
    rot_bone(ch, "mixamorig:Neck", (0, 1, 0), -38 * k)
    rot_bone(ch, "mixamorig:Head", (0, 1, 0), -34 * k)
    rot_bone(ch, "mixamorig:Spine2", (0, 1, 0), -8 * k)


def shot_e03():
    """Ref 2.2-4s: close on Valdir's head + raised arm, he stops waving and turns his head to look behind him."""
    day_street()
    v = person("valdir", "Idle", 30, (0.0, 2.0, 0), 0, down=False); keep(v, look_back)
    j = walker("jefferson", 26, (-0.75, 2.6, 0), math.pi)
    b = walker("bruna", 18, (-0.35, 5.0, 0), 0, rgb=RED); WALKERS[-1] = (b, "Walking", 18, 0.5)
    h = head(v)
    camera(h + Vector((0.1, -1.45, -0.3)), h + Vector((0.05, 0, -0.3)), lens=30, dof=1.45, fstop=4)
    render(OUT)


def shot_e04():
    """Close-up: hand smooths the top of his bald head, three strokes. Jefferson + Bruna walk away behind, left."""
    day_street()
    v = person("valdir", "Idle", 30, (0, 2.0, 0), math.radians(-12), fc={"mouthPressLeft": 0.3, "mouthPressRight": 0.3})
    keep(v, hair_stroke)
    j = walker("jefferson", 26, (-0.75, 4.4, 0), math.pi); b = walker("bruna", 8, (-0.25, 4.9, 0), math.pi, rgb=RED)
    h = head(v)
    camera(h + Vector((0.12, -0.78, -0.12)), h + Vector((0.05, 0, -0.08)), lens=28, dof=0.8, fstop=4)
    light("AREA", h + Vector((-0.8, -1.2, 0.4)), 25, (1, 0.97, 0.93), target=h, size=1.5)
    render(OUT)


def shot_e05():
    """'Isso é um erro': three-quarter profile, hand still on head, eyes sliding sideways, blue house behind."""
    day_street()
    house(-3.0, 4.5, w=5, rot=math.pi / 2 - 0.3, siding=tex_mat("blue", "weathered_plank_siding", 0.5, tint=(0.55, 0.7, 1.0)))
    v = person("valdir", "Idle", 30, (0, 2.0, 0), math.radians(35),
               fc={"mouthPressLeft": 0.4, "mouthPressRight": 0.4, "eyeLookOutRight": 0.8, "eyeLookInLeft": 0.8})
    keep(v, hair_stroke)
    h = head(v)
    camera(h + Vector((0.1, -0.55, -0.02)), h + Vector((-0.06, 0, -0.06)), lens=30, dof=0.56, fstop=4)
    light("AREA", h + Vector((-0.8, -1.2, 0.4)), 25, (1, 0.97, 0.93), target=h, size=1.5)
    render(OUT)


def shot_e06():
    """Tight front: Jefferson (left, cropped) and Bruna (right) walk at camera, Valdir between, hand on head. Bruna points."""
    day_street()
    j = walker("jefferson", 6, (-0.62, 1.15, 0), 0, fc=DEADPAN)
    b = walker("bruna", 22, (0.62, 1.4, 0), 0, rgb=RED)
    v = walker("valdir", 14, (0.05, 2.0, 0), 0, fc={"mouthPressLeft": 0.3, "mouthPressRight": 0.3}); keep(v, hair_stroke)
    def point(c):
        vh = head(v)
        aim_bone(c, "mixamorig:RightArm", vh - bone_world(c, "mixamorig:RightArm") + Vector((0, 0, -0.2)))
        aim_bone(c, "mixamorig:RightForeArm", vh - bone_world(c, "mixamorig:RightForeArm"))
    keep(b, point)
    camera((0.0, -0.55, 1.3), (0.0, 2.0, 1.25), lens=22, dof=2.5, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def shot_e07():
    """'São três passos': close behind Valdir, his arm goes up again; Jefferson walking away a few metres ahead."""
    day_street()
    v = walker("valdir", 30, (-0.1, 1.0, 0), math.pi); keep(v, wave_local)
    j = walker("jefferson", 12, (0.55, 4.6, 0), math.pi)
    camera((0.15, -0.45, 1.45), (0.25, 5.0, 1.3), lens=26, dof=1.6, fstop=4); cam_track((0, 0.9, 0))
    render(OUT)


# ---------- NIGHT: lamppost + follow (11–18.8 s) ----------
def valdir_on_bar():
    lamppost(0, 0, 5.0)
    v = person("valdir", "SittingChair", 30, (0.55, 0, 0), 0, down=False, fc=GRIN)
    sit_at(v, (0.55, 0.05, 5.05))
    keep(v, both_up)
    return v


def shot_e08():
    """'Primeiro, nunca pare de acenar': low angle, Valdir up on the lamppost, both arms up; Jefferson's shoulder below."""
    night_street(); v = valdir_on_bar()
    j = person("jefferson", "Idle", 30, (0.4, -2.3, 0), math.pi, fc=DEADPAN)
    rot_bone(j, "mixamorig:Head", (1, 0, 0), -30)
    camera((0.42, -3.15, 1.6), (0.5, 0, 4.9), lens=27, dof=5.3, fstop=8)
    render(OUT)


def shot_e09():
    """Top-down: straight down the lamppost, Valdir on top, Jefferson tiny on the pavement."""
    night_street(); v = valdir_on_bar()
    j = walker("jefferson", 10, (1.1, -1.2, 0), math.pi)
    light("SPOT", (0.9, -0.3, 4.9), 4000, (1.0, 0.72, 0.42), target=(1.0, -1.8, 0), spot=100)
    camera((0.75, 0.9, 7.1), (0.9, -1.6, 0.0), lens=24, dof=2.0, fstop=8)
    render(OUT)


def shot_e10():
    """Valdir crouched on the bar waving both arms against the deep-blue sky."""
    night_street(); v = valdir_on_bar()
    h = head(v)
    light("AREA", h + Vector((0.6, -1.4, 0.3)), 40, (1.0, 0.85, 0.65), target=h, size=1.2)
    camera(h + Vector((0.55, -1.45, -0.35)), h + Vector((0, 0, 0.15)), lens=26, dof=1.55, fstop=4)
    render(OUT)


def shot_e11():
    """'Segundo, siga ele até em casa': night street, Valdir behind Jefferson with both arms up."""
    night_street()
    lamppost(-1.0, 4.0, 4.5); lamppost(-1.0, 14.0, 4.5)
    light("AREA", (-0.2, -1.0, 2.6), 80, (1.0, 0.8, 0.55), target=(-0.3, 1.5, 1.4), size=2)
    j = walker("jefferson", 8, (0.38, 1.2, 0), 0, fc=DEADPAN)
    v = walker("valdir", 20, (-0.32, 1.45, 0), 0, fc=GRIN); keep(v, both_up); cam_track((0, -0.9, 0))
    camera((0.05, -1.25, 1.05), (0, 1.6, 1.5), lens=24, dof=2.6, fstop=5.6)
    render(OUT)


def shot_e12():
    night_street()
    lamppost(-1.0, 4.0, 4.5)
    light("AREA", (-0.2, -1.0, 2.6), 80, (1.0, 0.8, 0.55), target=(-0.3, 1.3, 1.4), size=2)
    j = walker("jefferson", 16, (0.36, 1.0, 0), 0, fc=DEADPAN)
    v = walker("valdir", 4, (-0.3, 1.3, 0), 0, fc=GRIN); keep(v, both_up); cam_track((0, -0.9, 0))
    camera((0.05, -0.75, 1.15), (0, 1.5, 1.55), lens=24, dof=2.0, fstop=4)
    render(OUT)


# ---------- KITCHEN: every window at once (18.9–21.4 s) ----------
def kitchen():
    night(-0.2, (2.0, 7, 0.5))
    wallm = tex_mat("plaster", "painted_plaster_wall", 0.6, tint=(0.25, 0.3, 0.6))
    plane("floor", (8, 8), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.6, 0.55, 0.5)))
    # back wall with a 3x2 window grid (openings), white frames
    fm = flat_mat("wframe", (0.92, 0.93, 0.95), 0.4)
    cols, rows, WW, WH = [-1.5, 0, 1.5], [1.45, 2.85], 1.05, 1.0
    WY = 1.8
    zs = [0, rows[0] - WH / 2, rows[0] + WH / 2, rows[1] - WH / 2, rows[1] + WH / 2, 3.6]
    for z0, z1 in [(zs[0], zs[1]), (zs[2], zs[3]), (zs[4], zs[5])]:
        box("wallrow", (6, 0.2, z1 - z0), (0, WY, (z0 + z1) / 2), wallm)
    xs = [-3, cols[0] - WW / 2, cols[0] + WW / 2, cols[1] - WW / 2, cols[1] + WW / 2, cols[2] - WW / 2, cols[2] + WW / 2, 3]
    for r in rows:
        for i in range(0, len(xs), 2):
            box("pier", (xs[i + 1] - xs[i], 0.2, WH), ((xs[i] + xs[i + 1]) / 2, WY, r), wallm)
        for c in cols:
            for dz in (-WH / 2, WH / 2): box("wf", (WW + 0.1, 0.24, 0.07), (c, WY, r + dz), fm)
            for dx in (-WW / 2, 0, WW / 2): box("wf", (0.07, 0.24, WH + 0.1), (c + dx, WY, r), fm)
    plane("outside", (12, 6), (0, 4.5, 2.0), rot=(math.pi / 2, 0, 0), mat=flat_mat("out", (0.01, 0.02, 0.12), 0.9, emit=(0.02, 0.05, 0.3), strength=1))
    # Valdirs outside every window, glowing eyes, waving
    base = person("valdir", "Idle", 30, (cols[0], WY + 0.55, rows[0] - 1.55), 0, fc=GRIN)
    keep(base, wave_local); glow_eyes(base, 60)
    for r in rows:
        for c in cols:
            if (r, c) == (rows[0], cols[0]): continue
            cc = clone_char(base, (c, WY + 0.55, r - 1.55), 0); keep(cc, wave_local)
    box("ledge", (6, 0.8, 0.12), (0, WY + 0.55, rows[1] - 1.58), flat_mat("ledge", (0.02, 0.03, 0.1), 0.9))
    light("AREA", (0, WY + 1.2, 2.2), 60, (0.4, 0.5, 1.0), target=(0, WY, 2.0), size=4)
    # table, checked cloth, plate, bare bulb
    table_top = 0.76
    box("table", (1.3, 0.85, 0.05), (0, 0.15, table_top - 0.025), flat_mat("tw", (0.3, 0.2, 0.12), 0.6))
    for sx in (-0.6, 0.6):
        for sy in (-0.25, 0.55): box("leg", (0.05, 0.05, table_top), (sx, sy, table_top / 2), flat_mat("tw", (0.3, 0.2, 0.12), 0.6))
    cloth = card("toalha", f"{T3}/toalha.png", 1.45, (0, 0.15, table_top + 0.003), (0, 0, 0))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.14, depth=0.02, location=(0, -0.1, table_top + 0.015))
    bpy.context.object.data.materials.append(flat_mat("plate", (0.95, 0.95, 0.95), 0.2))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.004, depth=1.1, location=(0, 0.15, 3.05))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(0, 0.15, 2.45))
    bpy.context.object.data.materials.append(flat_mat("bulb", (1, 0.9, 0.7), 0.2, emit=(1, 0.85, 0.6), strength=60))
    light("POINT", (0, 0.15, 2.35), 120, (1.0, 0.8, 0.55))
    j = person("jefferson", "SeatedTable", 30, (0, 0.55, 0), 0, down=False, fc=DEADPAN)
    sit_at(j, (0, 0.62, 0.48))
    upright(j)
    return j


def fork_to_mouth(j):
    mouth = head(j) + Vector((0, -0.1, -0.12))
    aim_bone(j, "mixamorig:RightArm", (-0.15, -0.6, -0.8))
    aim_bone(j, "mixamorig:RightForeArm", mouth - bone_world(j, "mixamorig:RightForeArm"))
    hnd = bone_world(j, "mixamorig:RightHand")
    bpy.ops.mesh.primitive_cylinder_add(radius=0.006, depth=0.2, location=(hnd + mouth) / 2)
    f = bpy.context.object; f.data.materials.append(flat_mat("fork", (0.8, 0.8, 0.85), 0.2))
    f.rotation_euler = (mouth - hnd).to_track_quat("Z", "Y").to_euler()


def shot_e13():
    """'Acene por todas as janelas': Jefferson eating alone, every window behind him full of waving Valdirs."""
    j = kitchen(); fork_to_mouth(j)
    camera((0.0, -2.0, 1.15), (0, 1.0, 1.75), lens=22, dof=2.6, fstop=5.6)
    render(OUT)


def shot_e14():
    """'da casa dele ao mesmo tempo': Jefferson frozen, fork at mouth, window grid behind."""
    j = kitchen()
    h = head(j)
    camera((0.12, -0.55, 1.2), h + Vector((0, 0, 0.05)), lens=26, dof=(h - Vector((0.12, -0.55, 1.2))).length, fstop=4)
    render(OUT)


# ---------- CHURCH (22.5–31.5 s) ----------
def church(guests=True, valdir_pose="sit"):
    global EXPO, VT, GLOW; EXPO = -0.4; VT = "AgX"; GLOW = (2.0, 7, 0.35)
    world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.03)
    wallm = tex_mat("cplaster", "painted_plaster_wall", 0.5, tint=(0.75, 0.62, 0.48))
    plane("floor", (10, 18), (0, 5.5, 0), mat=tex_mat("wood", "wood_floor", 0.6, tint=(0.55, 0.4, 0.3)))
    plane("carpet", (1.0, 13), (0, 5, 0.005), mat=flat_mat("carpet", (0.45, 0.04, 0.05), 0.95))
    plane("ceil", (10, 18), (0, 5.5, 6), rot=(math.pi, 0, 0), mat=flat_mat("cceil", (0.12, 0.08, 0.05), 0.9))
    for sx in (-1, 1):
        plane("wall", (18, 6), (sx * 4.6, 5.5, 3), rot=(math.pi / 2, 0, -sx * math.pi / 2), mat=wallm)
        for i in range(4):
            y = 1 + i * 3.2
            c = card("vitral", f"{T3}/vitral.png", 0.9, (sx * 4.57, y, 3.2), (0, 0, 0), emit=6)
            face_to(c, (0, y, 3.2))
            light("AREA", (sx * 4.2, y, 3.3), 60, (1.0, 0.7, 0.45), target=(0, y, 1), size=1)
    plane("altarwall", (10, 6), (0, 14.4, 3), rot=(math.pi / 2, 0, math.pi), mat=wallm)
    plane("backwall", (10, 6), (0, -3.2, 3), rot=(math.pi / 2, 0, 0), mat=wallm)
    rose = card("rosacea", f"{T3}/rosacea.png", 2.0, (0, 14.35, 4.3), (0, 0, 0), emit=6)
    face_to(rose, (0, 0, 4.3))
    for sx in (-1, 1):
        c = card("vitral_b", f"{T3}/vitral.png", 0.9, (sx * 2.2, 14.35, 3.0), (0, 0, 0), emit=6); face_to(c, (sx * 2.2, 0, 3.0))
        c = card("vitral_e", f"{T3}/vitral.png", 0.9, (sx * 2.0, -3.15, 3.0), (0, 0, 0), emit=6); face_to(c, (sx * 2.0, 6, 3.0))
    gold = flat_mat("gold", (0.8, 0.6, 0.2), 0.3)
    box("cross_v", (0.12, 0.08, 1.6), (0, 14.3, 2.3), gold); box("cross_h", (0.8, 0.08, 0.12), (0, 14.3, 2.7), gold)
    step = flat_mat("step", (0.5, 0.4, 0.32), 0.7)
    box("dais", (7, 3.2, 0.25), (0, 12.8, 0.125), step)
    box("altar", (2.0, 0.8, 1.0), (0, 13.6, 0.75), flat_mat("altar", (0.9, 0.88, 0.82), 0.5))
    for x in (-0.8, -0.4, 0.4, 0.8):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=0.4, location=(x, 13.5, 1.45))
        bpy.context.object.data.materials.append(flat_mat("candle", (0.95, 0.92, 0.85), 0.5))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.025, location=(x, 13.5, 1.7))
        bpy.context.object.data.materials.append(flat_mat("flame", (1, 0.8, 0.4), 0.2, emit=(1, 0.7, 0.3), strength=80))
        light("POINT", (x, 13.4, 1.75), 8, (1.0, 0.7, 0.35))
    light("AREA", (0, 6, 5.8), 250, (1.0, 0.78, 0.55), target=(0, 6, 0), size=7)
    wood = flat_mat("pew", (0.3, 0.17, 0.08), 0.5)
    rows = [1.5 + i * 1.15 for i in range(8)]
    for y in rows:
        for sx in (-1, 1):
            cx = sx * 2.3
            box("seat", (3.4, 0.45, 0.06), (cx, y, 0.45), wood)
            box("back", (3.4, 0.06, 0.55), (cx, y + 0.25, 0.75), wood)
            box("front", (3.4, 0.05, 0.4), (cx, y - 0.2, 0.22), wood)
    G = []
    if guests:
        bases = []
        for nm, rgb in (("dona_cida", (0.3, 0.45, 0.8)), ("seu_jorge", (0.25, 0.25, 0.28)), ("bruna", (0.6, 0.2, 0.35))):
            b = person(nm, "SittingChair", 30, (0, 0, 0), math.pi, down=False, shirt_rgb=rgb)
            lap_arms(b)
            bases.append(b)
        palette = [(0.2, 0.3, 0.6), (0.7, 0.2, 0.2), (0.15, 0.45, 0.3), (0.85, 0.75, 0.6), (0.35, 0.2, 0.45), (0.9, 0.9, 0.9)]
        k = 0
        for ri, y in enumerate(rows):
            for sx in (-1, 1):
                for px in (0.9, 2.1, 3.2):
                    if (ri, sx, px) == (3, -1, 0.9): continue  # Valdir's seat
                    if random_skip(ri, sx, px): continue
                    b = bases[k % 3]
                    if k < 3: g = b
                    else: g = clone_char(b, b["root"].location.copy(), math.pi)
                    hp = bone_world(g, "mixamorig:Hips")
                    g["root"].location += Vector((sx * px, y + 0.05, 0.5)) - hp + Vector((0, 0, 0.1))
                    if k >= 3: recolour(g, palette[k % len(palette)])
                    bpy.context.view_layer.update()
                    G.append(g); k += 1
    return dict(rows=rows, guests=G)


def random_skip(ri, sx, px):
    return ((ri * 7 + int(px * 10) + (sx > 0) * 3) % 5) == 0


def couple():
    g = person("jefferson_groom", "Idle", 30, (0.45, 12.2, 0.25), 0, shirt_rgb=None, fc=DEADPAN)
    suit(g, (0.18, 0.22, 0.45))
    b = person("bruna_bride", "Idle", 30, (-0.45, 12.2, 0.25), 0, fc={"mouthSmileLeft": 0.3, "mouthSmileRight": 0.3})
    white_dress(b)
    p = person("seu_jorge_priest", "Holding", 30, (-1.5, 12.9, 0.25), math.radians(20), down=False, fc=DEADPAN)
    suit(p, (0.08, 0.08, 0.09))
    hm = hands_mid(p)
    bk = box("book", (0.2, 0.14, 0.025), hm + Vector((0, -0.02, 0.0)), flat_mat("book", (0.15, 0.05, 0.05), 0.6), rot=(math.radians(60), 0, math.radians(20)))
    return g, b, p


def church_valdir(stand=True, arms="both"):
    v = person("valdir", "Idle" if stand else "SittingChair", 30, (-1.4, 5.05, 0), math.pi, down=True,
               fc=GRIN if arms else {"mouthPressLeft": 0.3, "mouthPressRight": 0.3})
    if arms == "both": keep(v, both_up)
    return v


def shot_e15():
    """'Terceiro, no casamento dele': church interior, stained glass, candles, full pews, altar."""
    L = church(); couple(); v = church_valdir(stand=False, arms=None)
    sit_at(v, (-1.4, 4.95, 0.47)); lap_arms(v)
    camera((-1.85, 4.15, 1.22), (-0.3, 13, 1.7), lens=24, dof=9, fstop=8)
    render(OUT)


def shot_e16():
    """Priest close-up, book open, purple stole, stained glass behind; bride's veil soft in the foreground."""
    L = church(guests=False); g, b, p = couple(); stole(p)
    h = head(p)
    cam = h + Vector((0.15, -1.35, -0.12))
    camera(cam, h + Vector((0, 0, -0.38)), lens=30, dof=(h - cam).length, fstop=2.8)
    light("AREA", cam + Vector((0, 0, 0.4)), 15, (1, 0.85, 0.7), target=h, size=1)
    render(OUT)


def shot_e17():
    """'levante': Valdir stands up in the middle of the pews, deadpan; guests around him."""
    L = church(); v = church_valdir(arms=None)
    v["root"].location = (-1.4, 5.1, 0.0); bpy.context.view_layer.update()
    h = head(v)
    cam = h + Vector((1.3, 2.3, 0.15))
    camera(cam, h + Vector((0, 0, -0.55)), lens=26, dof=(h - cam).length, fstop=5.6)
    light("AREA", h + Vector((0.4, 1.6, 0.8)), 60, (1, 0.85, 0.7), target=h, size=1.5)
    render(OUT)


def shot_e18():
    """'e acene': Valdir, both arms up, light on his face, stained glass behind."""
    L = church(); v = church_valdir(arms=None); keep(v, lambda c: both_up(c, 0.18))
    glow_eyes(v, 40)
    h = head(v)
    cam = h + Vector((0.25, 1.35, -0.2))
    light("SPOT", h + Vector((0.3, 1.5, 0.8)), 60, (1, 0.9, 0.75), target=h, spot=25)
    camera(cam, h + Vector((0, 0, 0.2)), lens=28, dof=(h - cam).length, fstop=4)
    render(OUT)


def shot_e19():
    """Wide from the altar: the groom in the foreground looks back down the aisle; Valdir waves at the far end."""
    L = church(); v = church_valdir(arms="both"); g, b, p = couple()
    g["root"].rotation_euler = (0, 0, math.pi * 0.75); bpy.context.view_layer.update()
    light("AREA", (-0.9, 7.0, 3.0), 250, (1, 0.85, 0.65), target=(-1.4, 5.05, 1.6), size=2)
    light("AREA", (1.6, 11.0, 2.2), 80, (1, 0.85, 0.7), target=(0.45, 12.2, 1.5), size=1)
    camera((1.15, 13.1, 1.55), (-0.9, 5.0, 1.55), lens=26, dof=1.6, fstop=5.6)
    render(OUT)


def shot_e20():
    """'Ele finalmente vai acenar de volta': altar, groom + bride + priest; guests' hands up in the foreground."""
    L = church(); g, b, p = couple()
    front = sorted(L["guests"], key=lambda gg: -bone_world(gg, "mixamorig:Hips").y)[:5]
    for gg in front: keep(gg, lambda c: both_up(c, 0.3))
    for gg in front: print("FRONT", bone_world(gg, "mixamorig:RightHand"))
    light("AREA", (0, 9.5, 2.4), 120, (1, 0.9, 0.78), target=(0, 12.2, 1.4), size=2.5)
    camera((0.15, 9.3, 1.25), (-0.1, 12.2, 1.5), lens=24, dof=3.0, fstop=5.6)
    render(OUT)


def shot_e21():
    """'porque…': the groom slowly raises his hand and waves back. Hard cut."""
    L = church(); g, b, p = couple()
    def slow_wave(c):  # groom's hand rises over the shot, then waves
        wave_local(c)
        k = min(1.0, FRAME / 14)
        rot_bone(c, "mixamorig:RightArm", (1, 0, 0), -70 * (1 - k))
    keep(g, slow_wave)
    front = sorted(L["guests"], key=lambda gg: -bone_world(gg, "mixamorig:Hips").y)[:5]
    for gg in front: keep(gg, lambda c: both_up(c, 0.3))
    light("AREA", (0.3, 9.8, 2.4), 120, (1, 0.9, 0.78), target=(0.4, 12.2, 1.4), size=2.5)
    camera((0.2, 10.1, 1.35), head(g) + Vector((-0.25, 0, -0.35)), lens=26, dof=2.2, fstop=4)
    render(OUT)
