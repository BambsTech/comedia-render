# EP02 "e aí, Jefferson" — the 18 shots. exec'd inside shot.py (shares its helpers/globals).
# s01 = shot_grin, s15 = shot_bed (in shot.py).
TEX = ROOT + "/ep02_nome/tex"
WHITE, YELLOW = (0.92, 0.92, 0.9), (0.95, 0.68, 0.05)
GRIN = {"mouthSmileLeft": 1, "mouthSmileRight": 1, "jawOpen": 0.26, "mouthStretchLeft": 0.8, "mouthStretchRight": 0.8,
        "mouthUpperUpLeft": 1.0, "mouthUpperUpRight": 1.0, "mouthShrugUpper": 0.4, "mouthLowerDownLeft": 1.0,
        "mouthLowerDownRight": 1.0, "mouthDimpleLeft": 0.6, "mouthDimpleRight": 0.6, "eyeWideLeft": 0.7,
        "eyeWideRight": 0.7, "browInnerUp": 0.4, "browOuterUpLeft": 0.8, "browOuterUpRight": 0.8,
        "cheekSquintLeft": 0.2, "cheekSquintRight": 0.2}
DEADPAN = {"mouthPressLeft": 0.4, "mouthPressRight": 0.4, "browDownLeft": 0.25, "browDownRight": 0.25,
           "eyeSquintLeft": 0.15, "eyeSquintRight": 0.15}
STARE = {"eyeWideLeft": 0.6, "eyeWideRight": 0.6, "jawOpen": 0.06}
CREEPY = {"mouthSmileLeft": 0.8, "mouthSmileRight": 0.8, "mouthUpperUpLeft": 0.8, "mouthUpperUpRight": 0.8,
          "mouthLowerDownLeft": 0.7, "mouthLowerDownRight": 0.7, "jawOpen": 0.1, "eyeWideLeft": 0.8, "eyeWideRight": 0.8,
          "browDownLeft": 0.3, "browDownRight": 0.3}
AWAKE = {"eyeWideLeft": 1, "eyeWideRight": 1, "browInnerUp": 1, "browOuterUpLeft": 1, "browOuterUpRight": 1,
         "jawOpen": 0.12, "mouthStretchLeft": 0.4, "mouthStretchRight": 0.4}


def img_mat(name, path, emit=0.0, rough=0.75):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path)
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    if emit:
        nt.links.new(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    return m


def card(name, path, w, loc, rot, emit=0.0, bend=0.0):
    """Paper/photo prop: subdivided plane with the image, readable from its +Z side."""
    im = bpy.data.images.load(path); h = w * im.size[1] / im.size[0]
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=24, y_subdivisions=24, size=1, location=(0, 0, 0))
    o = bpy.context.object; o.name = name; o.scale = (w, h, 1)
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(img_mat(name, path, emit))
    if bend:
        sd = o.modifiers.new("bend", "SIMPLE_DEFORM"); sd.deform_method = "BEND"; sd.angle = bend; sd.deform_axis = "Y"
    o.location = loc; o.rotation_euler = rot
    return o


def face_to(o, target):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat("Z", "Y").to_euler()


def arms_down(ch):
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_bone(ch, f"mixamorig:{side}Arm", (sx * 0.12, 0.05, -1))
        aim_bone(ch, f"mixamorig:{side}ForeArm", (sx * 0.04, -0.12, -1))
        aim_bone(ch, f"mixamorig:{side}Hand", (sx * 0.02, -0.05, -1))


def rot_world_dir(ch, d):
    """Turn a direction given in the character's own frame (x=his left, y=his back, z=up) into world."""
    return ch["root"].matrix_world.to_quaternion() @ Vector(d)


def aim_local(ch, bone, d):
    aim_bone(ch, bone, rot_world_dir(ch, d))


def person(name, anim=None, frame=30, loc=(0, 0, 0), rot_z=0.0, rot=None, shirt_rgb=None, down=True, fc=None):
    ch = load_char(name)
    place(ch, loc, rot_z=rot_z, rot=rot)
    if anim: retarget(ch, anim, frame)
    if down: arms_down_local(ch)
    shirt(ch, shirt_rgb or (YELLOW if name == "jefferson" else WHITE))
    if fc: face(ch, fc)
    return ch


def arms_down_local(ch):
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(ch, f"mixamorig:{side}Arm", (sx * 0.12, 0.05, -1))
        aim_local(ch, f"mixamorig:{side}ForeArm", (sx * 0.04, -0.12, -1))
        aim_local(ch, f"mixamorig:{side}Hand", (sx * 0.02, -0.05, -1))


def head(ch): return bone_world(ch, "mixamorig:Head") + Vector((0, 0, 0.09))


def hands_mid(ch):
    return (bone_world(ch, "mixamorig:LeftHand") + bone_world(ch, "mixamorig:RightHand")) / 2


def day():
    global EXPO, VT; EXPO = -0.9; VT = "Standard"
    sky_backdrop(world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 1.0, rot=math.radians(40)))
    light("SUN", (5, -5, 10), 4.5, (1.0, 0.96, 0.9), target=(0, 0, 0), size=1.5)


def suburb():
    street_ground()
    house(-4, 9, siding=tex_mat("siding", "weathered_plank_siding", 0.5, tint=(1.0, 0.92, 0.8)))
    house(5.5, 10, siding=tex_mat("siding2", "weathered_plank_siding", 0.5, tint=(0.7, 0.85, 1.0)))
    house(-13, 9.5, siding=tex_mat("siding3", "weathered_plank_siding", 0.5, tint=(1.0, 0.8, 0.75)))
    model("island_tree_01", (1.6, 2.6, 0), 0.6, 1.0)
    model("island_tree_01", (-6.5, 3.5, 0), 2.0, 1.1)
    model("street_lamp_01", (-1.8, -2.4, 0), 0, 1.0)
    model("fire_hydrant", (1.2, -2.0, 0), 0.4, 1.0)


def night(expo=-0.3, glow=(3.0, 8, 0.3)):
    global EXPO, GLOW; EXPO = expo; GLOW = glow
    world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.05)


def bedroom(valdir_face=None, valdir=True):
    """Night bedroom from shot_bed. Returns layout numbers."""
    wallm = tex_mat("plaster", "painted_plaster_wall", 0.6, tint=(0.35, 0.42, 0.85))
    plane("floor", (6, 6), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.6, 0.6, 0.75)))
    plane("ceil", (6, 6), (0, 0, 2.6), rot=(math.pi, 0, 0), mat=flat_mat("ceil", (0.02, 0.025, 0.06), 0.9))
    plane("wall_back", (6, 2.6), (0, 2.6, 1.3), rot=(math.pi / 2, 0, 0), mat=wallm)
    plane("wall_front", (6, 2.6), (0, -1.9, 1.3), rot=(-math.pi / 2, 0, 0), mat=wallm)
    plane("wall_left", (6, 2.6), (-1.5, 0, 1.3), rot=(math.pi / 2, 0, math.pi / 2), mat=wallm)
    plane("wall_right", (6, 2.6), (2.3, 0, 1.3), rot=(math.pi / 2, 0, -math.pi / 2), mat=wallm)
    WX, WY = 1.0, -1.89
    box("win_glass", (1.5, 0.02, 1.25), (WX, WY, 1.5), flat_mat("night", (0.02, 0.05, 0.3), 0.2, emit=(0.08, 0.16, 0.85), strength=1.2))
    fm = flat_mat("frame", (0.75, 0.78, 0.9), 0.5)
    for dx in (-0.75, 0, 0.75): box("mull", (0.05, 0.06, 1.3), (WX + dx, WY + 0.03, 1.5), fm)
    for dz in (-0.63, 0, 0.63): box("tran", (1.55, 0.06, 0.05), (WX, WY + 0.03, 1.5 + dz), fm)
    light("AREA", (WX, WY + 0.25, 1.6), 90, (0.4, 0.5, 1.0), target=(0.3, 1.0, 0.8), size=1.3)
    light("AREA", (-0.6, 2.2, 2.4), 18, (0.35, 0.4, 0.9), target=(0, 1, 0.6), size=2)
    bed = model("old_bed_frame", (0, 0, 0), 0)
    mn, mx = bbox(bed)
    if mx.x - mn.x > mx.y - mn.y:
        bed.rotation_euler.z = math.pi / 2; bpy.context.view_layer.update(); mn, mx = bbox(bed)
    bed.location += Vector((-(mn.x + mx.x) / 2, 1.5 - mx.y, 0)); bpy.context.view_layer.update()
    mn, mx = bbox(bed)
    cx, top = (mn.x + mx.x) / 2, 0.5
    W, y0, y1 = min(mx.x - mn.x - 0.08, 1.0), mn.y + 0.08, mx.y - 0.12
    soft_box("mattress", (W, y1 - y0, 0.22), (cx, (y0 + y1) / 2, top - 0.11), flat_mat("sheet", (0.55, 0.58, 0.75), 0.8), 0.05)
    soft_box("pillow", (W * 0.7, 0.42, 0.16), (cx, y1 - 0.3, top + 0.08), flat_mat("pillow", (0.62, 0.64, 0.82), 0.8), 0.07)
    model("painted_wooden_nightstand", (mn.x - 0.35, 1.2, 0), 0)
    head_y = y1 - 0.28
    v = None
    if valdir:
        v = load_char("valdir")
        place(v, (cx, head_y - 1.6, top + 0.13), rot=(-math.pi / 2, 0, 0))
        for side, sx_ in (("Left", 1), ("Right", -1)):
            aim_bone(v, f"mixamorig:{side}Arm", (sx_ * 0.12, -1, -0.05))
            aim_bone(v, f"mixamorig:{side}ForeArm", (sx_ * 0.02, -1, -0.12))
        rot_bone(v, "mixamorig:Neck", (1, 0, 0), 12)
        shirt(v, WHITE)
        face(v, valdir_face or {"eyeBlinkLeft": 1, "eyeBlinkRight": 1, "jawOpen": 0.22, "mouthFunnel": 0.2})
    by1 = head_y - 0.3
    soft_box("blanket", (W + 0.1, by1 - y0 + 0.05, 0.42), (cx, (y0 + by1) / 2, top + 0.13),
             flat_mat("blanket", (0.05, 0.07, 0.18), 0.95), 0.12, 3)
    return dict(cx=cx, top=top, head_y=head_y, y0=y0, W=W, WX=WX, WY=WY, v=v)


def jeff_glow(loc, rot_z, fc=None, glow=True, lean=0):
    j = person("jefferson", "Idle", 30, loc, rot_z, fc=fc or STARE)
    rot_bone(j, "mixamorig:Head", (1, 0, 0), 20)
    if lean: rot_bone(j, "mixamorig:Spine1", (1, 0, 0), lean)
    if glow: glow_eyes(j, 80)
    bpy.context.view_layer.update()
    return j


def eye_lights(j, toward):
    jh = bone_world(j, "mixamorig:Head")
    light("SPOT", jh + Vector((-0.5, 0.9, -0.3)), 6, (0.55, 0.6, 1.0), target=jh, spot=25)
    light("POINT", jh + (Vector(toward) - jh).normalized() * 0.18, 0.35, (0.8, 0.88, 1.0))


# ---------------- DAY ----------------
def shot_s02():
    """Jefferson deadpan close-up, street behind."""
    day(); suburb()
    j = person("jefferson", "Idle", 30, (0, 0, 0), 0, fc=DEADPAN)
    h = head(j)
    camera(h + Vector((0.03, -0.62, -0.06)), h + Vector((0, 0, -0.02)), lens=30, dof=0.62, fstop=4)
    light("AREA", h + Vector((-0.8, -1.2, 0.4)), 25, (1, 0.97, 0.93), target=h, size=1.5)
    global UPDATE, PUSH
    PUSH = 0.0
    WALKERS.append((j, "Walking", 4, 1.0)); globals()["CAMVEL"] = (0, -1.0, 0)
    def upd(f, u):
        b = 1.0 if 24 <= f <= 27 else 0.0
        face(j, {**DEADPAN, "eyeBlinkLeft": b, "eyeBlinkRight": b})
    UPDATE = upd
    render(OUT)


def wave_up(ch):
    aim_bone(ch, "mixamorig:RightArm", (-0.6, -0.2, 0.9))
    aim_bone(ch, "mixamorig:RightForeArm", (0.1, -0.2, 1))
    aim_bone(ch, "mixamorig:RightHand", (-0.1, -0.25, 1))
    for pb in ch["arm"].pose.bones:
        if "RightHand" in pb.name and pb.name != "mixamorig:RightHand": pb.rotation_quaternion = (1, 0, 0, 0)


def shot_s03():
    """Two-shot on the lawn: Valdir arm straight up waving, Jefferson beside him."""
    day(); suburb()
    v = person("valdir", "Idle", 30, (-0.42, 0, 0), math.radians(12), fc=GRIN); wave_up(v)
    j = person("jefferson", "Idle", 30, (0.45, 0.05, 0), math.radians(-18), fc=DEADPAN)
    rot_bone(j, "mixamorig:Head", (0, 1, 0), 18)
    camera((0.05, -3.4, 1.35), (0.0, 0, 1.25), lens=35, dof=3.4, fstop=5.6)
    light("AREA", (-1, -3, 2.5), 60, (1, 0.97, 0.93), target=(0, 0, 1.3), size=3)
    global UPDATE, PUSH
    PUSH = 0.0
    WALKERS.extend([(v, "Walking", 10, 0.9), (j, "Walking", 26, 0.9)])
    globals()["CAMVEL"] = (0, -0.9, 0)
    def upd(f, u):
        wave_up(v); wobble(v, "mixamorig:RightForeArm", (0.1, -0.2, 1), 0.3, 2.2, f)
        rot_bone(j, "mixamorig:Head", (0, 1, 0), 18)
    UPDATE = upd
    render(OUT)


def shot_s04():
    """'e aí, cara': Jefferson's pointing arm in the foreground, Valdir grinning."""
    day(); suburb()
    v = person("valdir", "Idle", 30, (0, 0, 0), 0, fc=GRIN)
    j = person("jefferson", "Pointing", 35, (0.62, -1.55, 0), math.pi + math.radians(-25), down=False, fc=DEADPAN)
    arms_down_local(j)
    vh = head(v)
    sh = bone_world(j, "mixamorig:RightArm")
    aim_bone(j, "mixamorig:RightArm", (vh - sh) + Vector((0, 0, -0.25)))
    aim_bone(j, "mixamorig:RightForeArm", vh - bone_world(j, "mixamorig:RightForeArm"))
    aim_bone(j, "mixamorig:RightHand", vh - bone_world(j, "mixamorig:RightHand"))
    camera((0.55, -2.75, 1.55), vh + Vector((0.18, 0, -0.2)), lens=32, dof=2.8, fstop=4)
    light("AREA", (-1, -3, 2.5), 50, (1, 0.97, 0.93), target=vh, size=3)
    global UPDATE, PUSH
    PUSH = 0.12
    fa0 = vh - bone_world(j, "mixamorig:RightForeArm")
    def upd(f, u):
        jab = 0.12 * math.sin(math.pi * min(1, f / 8))
        aim_bone(j, "mixamorig:RightForeArm", fa0 + Vector((0, 0, jab)))
    UPDATE = upd
    render(OUT)


def shot_s05():
    """'Isso é um erro': tight close-up on the frozen grin."""
    day(); suburb()
    v = person("valdir", "Idle", 30, (0, 0, 0), 0, fc=GRIN)
    h = head(v)
    camera(h + Vector((0.0, -0.4, -0.03)), h + Vector((0, 0, -0.04)), lens=30, dof=0.4, fstop=4)
    light("AREA", h + Vector((-0.8, -1.2, 0.4)), 25, (1, 0.97, 0.93), target=h, size=1.5)
    global PUSH
    PUSH = 0.1
    WALKERS.append((v, "Walking", 0, 1.0)); globals()["CAMVEL"] = (0, -1.0, 0)
    render(OUT)


def shot_s06():
    """THE WALK: both strut at a low camera down the cobbled pavement, Valdir's arm locked across his chest."""
    day(); suburb()
    v = person("valdir", "Strut", 8, (-0.38, 1.6, 0), 0, down=False, fc={"mouthSmileLeft": 0.5, "mouthSmileRight": 0.5})
    aim_bone(v, "mixamorig:LeftArm", (0.15, 0.1, -1)); aim_bone(v, "mixamorig:LeftForeArm", (0.08, -0.1, -1))
    aim_bone(v, "mixamorig:RightArm", (-0.1, -0.35, -1))
    aim_bone(v, "mixamorig:RightForeArm", (1, -0.3, 0.3))
    j = person("jefferson", "Strut", 22, (0.42, 1.75, 0), 0, down=True, fc=DEADPAN)
    camera((0.0, -0.95, 0.42), (0, 1.75, 1.15), lens=24, dof=2.7, fstop=5.6)
    light("AREA", (-1, -4, 2.0), 60, (1, 0.97, 0.93), target=(0, -1, 1.2), size=3)
    global UPDATE, PUSH
    PUSH = 0.0
    cam = scn.camera; c0 = cam.location.copy()
    v0, j0 = v["root"].location.copy(), j["root"].location.copy()
    def upd(f, u):
        dy = -1.15 * f / 30
        retarget(v, "Strut", 8 + f)
        aim_bone(v, "mixamorig:LeftArm", (0.15, 0.1, -1)); aim_bone(v, "mixamorig:LeftForeArm", (0.08, -0.1, -1))
        aim_bone(v, "mixamorig:RightArm", (-0.1, -0.35, -1)); aim_bone(v, "mixamorig:RightForeArm", (1, -0.3, 0.3))
        retarget(j, "Strut", 22 + f)
        v["root"].location = v0 + Vector((0, dy, 0)); j["root"].location = j0 + Vector((0, dy, 0))
        cam.location = c0 + Vector((0, dy * 0.85, 0))
    UPDATE = upd
    render(OUT)


def pickup(y=0.0):
    red = flat_mat("red", (0.62, 0.05, 0.04), 0.35)
    dark = flat_mat("tyre", (0.03, 0.03, 0.035), 0.8)
    chrome = flat_mat("chrome", (0.8, 0.8, 0.82), 0.15)
    glass = flat_mat("glass", (0.15, 0.2, 0.25), 0.05); glass.surface_render_method = "BLENDED"
    glass.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.18
    e = bpy.data.objects.new("pickup", None); scn.collection.objects.link(e)
    parts = []
    parts.append(soft_box("bonnet", (1.95, 1.5, 0.55), (0, -1.55, 1.3), red, 0.06, 1))
    parts.append(soft_box("bed", (1.95, 1.9, 0.55), (0, 1.45, 1.3), red, 0.04, 1))
    parts.append(box("cab_floor", (1.95, 1.7, 0.55), (0, -0.0, 1.3), red))
    for sx in (-1, 1):
        parts.append(box("cab_side", (0.06, 1.7, 0.75), (sx * 0.95, 0, 1.95), red))
        parts.append(box("pillar", (0.08, 0.08, 0.8), (sx * 0.93, -0.83, 1.95), red))
    parts.append(box("roof", (1.95, 1.3, 0.07), (0, 0.15, 2.33), red))
    parts.append(box("cab_back", (1.95, 0.06, 0.75), (0, 0.83, 1.95), red))
    parts.append(box("windshield", (1.85, 0.02, 0.8), (0, -0.78, 1.95), glass, rot=(math.radians(-20), 0, 0)))
    parts.append(box("bumper", (2.05, 0.18, 0.2), (0, -2.33, 1.05), chrome))
    parts.append(box("grille", (1.3, 0.05, 0.32), (0, -2.31, 1.38), flat_mat("grille", (0.05, 0.05, 0.05), 0.5)))
    for sx in (-0.7, 0.7):
        parts.append(box("lamp", (0.3, 0.04, 0.16), (sx, -2.31, 1.4), flat_mat("lamp", (1, 1, 0.9), 0.2, emit=(1, 1, 0.9), strength=3)))
    for sx in (-0.82, 0.82):
        for wy in (-1.45, 1.45):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.52, depth=0.42, location=(sx * 1.08, wy, 0.52), rotation=(0, math.pi / 2, 0))
            t = bpy.context.object; t.data.materials.append(dark); parts.append(t)
            bpy.ops.mesh.primitive_cylinder_add(radius=0.28, depth=0.44, location=(sx * 1.08, wy, 0.52), rotation=(0, math.pi / 2, 0))
            t = bpy.context.object; t.data.materials.append(chrome); parts.append(t)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.2, minor_radius=0.025, location=(0.42, -0.62, 1.92), rotation=(math.radians(60), 0, 0))
    sw = bpy.context.object; sw.data.materials.append(dark); parts.append(sw)
    for p in parts: p.parent = e
    e.location.y = y
    return e


def shot_s07():
    """'Primeiro, siga a pessoa até em casa': red pickup at camera, Valdir at the wheel, Jefferson upside down under the bumper."""
    day()
    plane("road", (14, 80), (0, 10, 0.0), mat=tex_mat("asphalt", "asphalt_02", 0.25))
    plane("grassL", (40, 80), (-27, 10, -0.01), mat=tex_mat("grass", "sparse_grass", 0.5, tint=(0.75, 0.95, 0.6)))
    plane("grassR", (40, 80), (27, 10, -0.01), mat=tex_mat("grass2", "sparse_grass", 0.5, tint=(0.75, 0.95, 0.6)))
    house(-12, 14, rot=math.pi / 2, siding=tex_mat("siding", "weathered_plank_siding", 0.5, tint=(1.0, 0.92, 0.8)))
    house(12, 22, rot=-math.pi / 2, siding=tex_mat("siding2", "weathered_plank_siding", 0.5, tint=(0.7, 0.85, 1.0)))
    model("island_tree_01", (-8, 6, 0), 0.3, 1.2); model("island_tree_01", (8.5, 10, 0), 1.3, 1.1)
    truck = pickup(0)
    v = person("valdir", "Idle", 30, (0.42, -0.05, 0.62), 0, down=False, fc=GRIN)
    for side in ("Left", "Right"):
        aim_bone(v, f"mixamorig:{side}Arm", (0, -0.6, -0.5))
        aim_bone(v, f"mixamorig:{side}ForeArm", (0, -1, 0.1))
    # Jefferson: on his back under the chassis, head hanging out past the bumper, upside down to camera
    j = person("jefferson", "Idle", 30, (0, -0.85, 0.42), rot=(-math.pi / 2, 0, math.pi), down=False, fc=DEADPAN)
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_bone(j, f"mixamorig:{side}Arm", (sx * 0.4, 0.1, 1))
        aim_bone(j, f"mixamorig:{side}ForeArm", (sx * 0.1, -0.4, 1))
    rot_bone(j, "mixamorig:Neck", (1, 0, 0), -35); rot_bone(j, "mixamorig:Head", (1, 0, 0), -35)
    camera((0.5, -6.2, 0.7), (0.1, -1.6, 1.25), lens=30, dof=5.0, fstop=8)
    light("AREA", (-2, -6, 3), 200, (1, 0.97, 0.93), target=(0, -2, 1), size=4)
    global UPDATE, PUSH
    PUSH = 0.0
    movers = [truck, v["root"], j["root"]]; m0 = [m.location.copy() for m in movers]
    def upd(f, u):
        for m, l0 in zip(movers, m0): m.location = l0 + Vector((0, -2.2 * f / 30, 0.02 * math.sin(f * 1.7)))
    UPDATE = upd
    render(OUT)


# ---------------- NIGHT OUTSIDE ----------------
def porch(lamp=True):
    plane("grass", (40, 40), (0, 0, 0), mat=tex_mat("grass", "sparse_grass", 0.5, tint=(0.4, 0.5, 0.45)))
    plane("path", (1.2, 6), (0, -1.5, 0.01), mat=tex_mat("cobble", "cobblestone_floor_001", 0.7))
    sid = tex_mat("siding", "weathered_plank_siding", 0.5, tint=(0.75, 0.8, 1.0))
    box("facade", (9, 0.3, 3.2), (0, 1.6, 1.6), sid)
    box("door", (1.0, 0.1, 2.1), (0, 1.44, 1.05), flat_mat("door", (0.35, 0.1, 0.08), 0.5))
    for wx in (-2.6, 2.6):
        box("win", (1.3, 0.05, 1.2), (wx, 1.44, 1.7), flat_mat("winwarm", (0.3, 0.2, 0.1), 0.2, emit=(1.0, 0.6, 0.25), strength=0.5))
    card("num14", f"{TEX}/numero14.png", 0.28, (0.95, 1.43, 2.0), (math.pi / 2, 0, 0))
    # letterbox on a post by the path
    wood = flat_mat("post", (0.25, 0.17, 0.1), 0.8)
    box("lb_post", (0.08, 0.08, 1.1), (0.85, -1.4, 0.55), wood)
    box("letterbox", (0.32, 0.45, 0.28), (0.85, -1.4, 1.22), flat_mat("lb", (0.1, 0.12, 0.14), 0.4))
    if lamp:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.09, location=(-0.75, 1.35, 2.35))
        bpy.context.object.data.materials.append(flat_mat("bulb", (1, 0.8, 0.5), 0.2, emit=(1, 0.75, 0.4), strength=30))
        light("POINT", (-0.75, 1.2, 2.3), 180, (1.0, 0.72, 0.4))
    light("AREA", (3, -4, 5), 40, (0.35, 0.45, 1.0), target=(0, 0, 1), size=4)  # moon


def shot_s08():
    """Night. Jefferson from behind at the letterbox, porch light, house no. 14."""
    night(-0.2, None); porch()
    j = person("jefferson", "Holding", 30, (0.85, -2.0, 0), math.pi, down=False)
    camera((-1.2, -5.6, 1.75), (0.5, -0.4, 1.5), lens=28, dof=3.9, fstop=4)
    global UPDATE, PUSH
    PUSH = 0.1
    def upd(f, u): retarget(j, "Holding", 30 + f)
    UPDATE = upd
    render(OUT)


def shot_s09():
    """POV: his hands holding the envelope MORADOR under the porch light."""
    night(-0.2, None); porch()
    camp = Vector((0.4, -0.95, 1.62)); envp = Vector((0.4, -0.55, 1.18))
    j = person("jefferson", "Holding", 30, (0.4, -1.05, 0), math.pi, down=False)
    for side, sx in (("Left", -1), ("Right", 1)):  # hands reach the envelope's sides
        tip = envp + Vector((sx * 0.17, 0, 0))
        aim_bone(j, f"mixamorig:{side}ForeArm", tip - bone_world(j, f"mixamorig:{side}ForeArm"))
    j["root"].hide_render = False
    for o in j["meshes"]:
        if "Human" == o.name or o.name.startswith("Human.") and "casual" not in o.name and "high" not in o.name: pass
    env = card("envelope", f"{TEX}/envelope.png", 0.34, envp, (0, 0, 0), emit=0.05, bend=0.12)
    face_to(env, camp)
    camera(camp, envp, lens=32, dof=(envp - camp).length, fstop=2.8)
    light("SPOT", (-0.5, 0.6, 2.4), 40, (1.0, 0.75, 0.45), target=envp, spot=40)
    global PUSH
    PUSH = 0.2
    render(OUT)


def shot_s10():
    """Night bins: Valdir carries a rubbish bag out; Jefferson's legs stick up out of the bin."""
    night(-0.2, None); porch()
    can = model("metal_trash_can", (-1.6, -0.6, 0), 0.3, 1.0)
    model("metal_trash_can", (-2.4, -0.4, 0), -0.2, 1.0)
    mn, mx = bbox(can); rim = mx.z
    j = person("jefferson", "Idle", 30, ((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, rim + 0.98), rot=(0, math.pi, 0.2), down=False)
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_bone(j, f"mixamorig:{side}UpLeg", (sx * 0.35, -0.1, 1))
        aim_bone(j, f"mixamorig:{side}Leg", (sx * 0.15, 0.25, 1))
    v = person("valdir", "Walking", 12, (0.2, -1.2, 0), math.radians(60), down=False,
               fc={"mouthSmileLeft": 0.3, "mouthSmileRight": 0.3})
    aim_local(v, "mixamorig:RightArm", (0.1, 0.05, -1))
    aim_local(v, "mixamorig:RightForeArm", (0.05, -0.2, -1))
    rh = bone_world(v, "mixamorig:RightHand")
    bag = model("trashbag", rh + Vector((0, 0, -0.62)), 0, 1.0)
    camera((0.6, -5.0, 1.45), (-0.8, -0.6, 0.9), lens=30, dof=4.5, fstop=5.6)
    global UPDATE, PUSH
    PUSH = 0.05
    vr0 = v["root"].location.copy(); dirw = Vector((math.sin(math.radians(60)), -math.cos(math.radians(60)), 0))
    def upd(f, u):
        retarget(v, "Walking", 12 + f)
        aim_local(v, "mixamorig:RightArm", (0.1, 0.05, -1)); aim_local(v, "mixamorig:RightForeArm", (0.05, -0.2, -1))
        v["root"].location = vr0 - dirw * 0.9 * f / 30
        bpy.context.view_layer.update()
        bag.location = bone_world(v, "mixamorig:RightHand") + Vector((0, 0, -0.62))
        for side, sx in (("Left", 1), ("Right", -1)):
            k = math.sin(2 * math.pi * 3 * f / 30 + (0 if sx > 0 else math.pi))
            aim_bone(j, f"mixamorig:{side}UpLeg", (sx * (0.35 + 0.15 * k), -0.1, 1))
            aim_bone(j, f"mixamorig:{side}Leg", (sx * 0.15, 0.25 + 0.3 * k, 1))
    UPDATE = upd
    render(OUT)


# ---------------- BEDROOM ----------------
def shot_s11():
    """Valdir asleep; Jefferson at the window holding up a framed school photo."""
    night(); L = bedroom()
    j = jeff_glow((L["WX"] - 0.1, L["WY"] + 0.45, 0), math.pi + math.radians(15), glow=False, fc=DEADPAN)
    rot_bone(j, "mixamorig:Head", (1, 0, 0), -15)
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(j, f"mixamorig:{side}Arm", (sx * 0.35, -0.55, -0.35))
        aim_local(j, f"mixamorig:{side}ForeArm", (-sx * 0.35, -0.6, 0.75))
    hm = hands_mid(j)
    camp = Vector((L["cx"] - 0.25, L["head_y"] + 0.45, 1.3))
    ph = card("photo", f"{TEX}/foto_escola.png", 0.36, hm + (camp - hm).normalized() * 0.08 + Vector((0, 0, 0.1)), (0, 0, 0), emit=0.2)
    face_to(ph, camp)
    camera(camp, hm + Vector((0, 0, 0.05)), lens=26, dof=(hm - camp).length, fstop=4)
    light("SPOT", hm + (camp - hm).normalized() * 1.2 + Vector((0, 0, 0.5)), 10, (0.6, 0.7, 1.0), target=hm, spot=35)
    global PUSH
    PUSH = 0.14
    render(OUT)


def shot_s12():
    """Jefferson holds a dental X-ray up over the sleeping Valdir."""
    night(); L = bedroom()
    cx, hy = L["cx"], L["head_y"]
    j = jeff_glow((cx + 0.7, hy - 0.45, 0), math.radians(-120), glow=False, fc=STARE)
    rot_bone(j, "mixamorig:Head", (1, 0, 0), -15)
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(j, f"mixamorig:{side}Arm", (sx * 0.3, -0.6, 0.6))
        aim_local(j, f"mixamorig:{side}ForeArm", (-sx * 0.3, -0.4, 0.9))
    hm = hands_mid(j)
    camp = Vector((cx - 0.45, hy + 0.35, 1.5))
    x = card("xray", f"{TEX}/xray.png", 0.42, hm + (camp - hm).normalized() * 0.08 + Vector((0, 0, 0.12)), (0, 0, 0), emit=2.5)
    face_to(x, camp)
    eye_lights(j, camp)
    camera(camp, hm + Vector((0, 0, -0.05)), lens=24, dof=(hm - camp).length, fstop=4)
    global PUSH
    PUSH = 0.14
    render(OUT)


def under_bed():
    plane("floor", (6, 6), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.5, 0.45, 0.4)))
    slat = flat_mat("slat", (0.22, 0.15, 0.09), 0.8)
    for i in range(7): box("slat", (1.4, 0.12, 0.04), (0, -1.2 + i * 0.4, 0.78), slat)
    box("mattress_under", (1.4, 3.0, 0.2), (0, 0, 0.9), flat_mat("mat", (0.3, 0.32, 0.4), 0.9))
    for sx in (-0.72, 0.72): box("rail", (0.06, 3.0, 0.15), (sx, 0, 0.7), flat_mat("rail", (0.15, 0.15, 0.17), 0.4))


def shot_s13():
    """Under the bed: Jefferson's face lit from below by the torch, slats above."""
    night(-0.1, None); under_bed()
    j = person("jefferson", "Prone", 30, (0, 0, 0), 0, down=False, fc=STARE)
    print("PRONE head", head(j), "hips", bone_world(j, "mixamorig:Hips"))
    h = head(j)
    model("vintage_flashlight", bone_world(j, "mixamorig:RightHand") + Vector((0, -0.05, 0.02)), 0.0, 1.0)
    light("POINT", h + Vector((0, -0.18, -0.18)), 12, (1.0, 0.82, 0.55))
    camera(h + Vector((0.05, -0.75, -0.02)), h + Vector((0, 0, -0.06)), lens=28, dof=0.75, fstop=2.8)
    global UPDATE, PUSH
    PUSH = 0.12
    import random as _r
    torch = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "POINT"][-1]
    e0 = torch.data.energy
    def upd(f, u):
        _r.seed(f); torch.data.energy = e0 * (0.85 + 0.3 * _r.random())
    UPDATE = upd
    render(OUT)


def shot_s14():
    """The birth certificate on the floor in the torch light, his finger on the name."""
    night(-0.1, None); under_bed()
    j = person("jefferson", "Prone", 30, (0, 0, 0), 0, down=False, fc=STARE)
    h = head(j)
    doc_c = h + Vector((0.0, -0.45, 0))
    doc_c.z = 0.004
    d = card("certidao", f"{TEX}/certidao.png", 0.3, doc_c, (0, 0, math.pi * 0 + 0.08))
    name_pt = doc_c + Vector((-0.03, 0.03, 0.0))
    aim_bone(j, "mixamorig:RightForeArm", name_pt - bone_world(j, "mixamorig:RightForeArm"))
    aim_bone(j, "mixamorig:RightHand", name_pt - bone_world(j, "mixamorig:RightHand"))
    light("SPOT", h + Vector((0.15, -0.05, 0.05)), 20, (1.0, 0.82, 0.55), target=doc_c, spot=45)
    camera(doc_c + Vector((0.05, -0.32, 0.42)), doc_c + Vector((0, 0.02, 0)), lens=30, dof=0.53, fstop=4)
    global PUSH
    PUSH = 0.2
    render(OUT)


def shot_s16():
    """Slow push-in on the glowing eyes over the bed (start frame)."""
    night(); L = bedroom()
    cx, hy = L["cx"], L["head_y"]
    j = jeff_glow((cx + 0.55, hy - 0.4, 0), math.radians(-150), lean=18)
    eye_lights(j, (cx, hy, 0.8))
    h = head(j)
    cam = Vector((cx + 0.05, hy + 0.05, 0.85))
    camera(cam, h, lens=32, dof=(h - cam).length, fstop=2.8)
    global PUSH
    PUSH = 0.45
    render(OUT)


def shot_s17():
    """'e aí, Valdir': glowing close-up, teeth showing."""
    night(); L = bedroom()
    cx, hy = L["cx"], L["head_y"]
    j = jeff_glow((cx + 0.55, hy - 0.4, 0), math.radians(-150), fc=CREEPY, lean=25)
    eye_lights(j, (cx, hy, 0.8))
    h = head(j)
    d = (Vector((cx, hy, 0.75)) - h).normalized()
    d.z = 0; d = d.normalized()
    cam = h + d * 0.75 + Vector((0, 0, -0.08))
    camera(cam, h + Vector((0, 0, -0.05)), lens=35, dof=0.75, fstop=2.8)
    global UPDATE, PUSH
    PUSH = 0.1
    def upd(f, u):
        k = 0.5 + 0.5 * math.sin(2 * math.pi * 4 * f / 30)
        face(j, {**CREEPY, "jawOpen": 0.06 + 0.12 * k})
    UPDATE = upd
    render(OUT)


def shot_s18():
    """'Depois vá embora, porque…': Valdir awake in bed, eyes wide."""
    night(); L = bedroom(valdir_face=AWAKE)
    cx, hy = L["cx"], L["head_y"]
    h = head(L["v"])
    light("SPOT", h + Vector((0.6, -0.4, 1.0)), 10, (0.5, 0.6, 1.0), target=h, spot=35)
    camera(h + Vector((0.0, -0.42, 0.55)), h + Vector((0, 0.02, 0)), lens=30, dof=0.7, fstop=2.8)
    global UPDATE, PUSH
    PUSH = 0.12
    def upd(f, u):
        if f < 5: face(L["v"], {"eyeBlinkLeft": 1, "eyeBlinkRight": 1, "eyeWideLeft": 0, "eyeWideRight": 0, "browInnerUp": 0, "browOuterUpLeft": 0, "browOuterUpRight": 0})
        else: face(L["v"], {**AWAKE, "eyeBlinkLeft": 0, "eyeBlinkRight": 0})
    UPDATE = upd
    render(OUT)
