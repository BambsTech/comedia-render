# EP08 "ônibus" (own idea #9). 14 shots b01-b14; exec'd inside shot.py after ep03.py (reuses its helpers).
# Street layout as day_street(): pavement x≈0, road centre x=-8.3 (bus lane x≈-2.6), houses at +x.
# Valdir at the stop faces the road (-X) => rot_z = -pi/2. Character-local: x = his left, -y = forward.

BUS_X = -2.7


def bus(y=0.0, x=BUS_X, night_lights=False):
    """Brazilian city bus built from boxes, nose toward -Y. Returns an empty to move it."""
    e = bpy.data.objects.new("bus", None); scn.collection.objects.link(e); e.location = (x, y, 0)
    body = flat_mat("busbody", (0.93, 0.93, 0.9), 0.35)
    stripe = flat_mat("busstripe", (0.05, 0.55, 0.35), 0.4)
    glass = flat_mat("busglass", (0.04, 0.06, 0.08), 0.05)
    tyre = flat_mat("tyre", (0.03, 0.03, 0.03), 0.9)
    parts = [box("bus_body", (2.5, 11.5, 2.6), (0, 0, 1.65), body),
             box("bus_stripe", (2.52, 11.52, 0.35), (0, 0, 0.95), stripe),
             box("bus_winL", (2.54, 9.6, 0.95), (0, 0.6, 2.25), glass),
             box("bus_wind", (2.2, 0.05, 1.3), (0, -5.77, 2.1), glass),
             box("bus_sign", (1.6, 0.06, 0.28), (0, -5.79, 2.82), flat_mat("bussign", (1, 0.7, 0.1), 0.3, emit=(1, 0.65, 0.1), strength=6))]
    parts.append(box("bus_rearwin", (2.1, 0.05, 1.0), (0, 5.77, 2.2), glass))
    parts.append(box("bus_plate", (0.5, 0.05, 0.15), (0, 5.77, 0.6), flat_mat("plate2", (0.9, 0.9, 0.9), 0.3)))
    for hx in (-1.0, 1.0):
        parts.append(box("bus_tail", (0.3, 0.06, 0.25), (hx, 5.78, 0.8), flat_mat("tail", (0.8, 0.05, 0.05), 0.3, emit=(1, 0.05, 0.05), strength=8)))
    for hx in (-0.85, 0.85):
        parts.append(box("bus_head", (0.35, 0.06, 0.18), (hx, -5.79, 0.75), flat_mat("bushead", (1, 1, 0.9), 0.2, emit=(1, 0.95, 0.8), strength=25 if night_lights else 4)))
    for wy in (-3.6, 3.4):
        for wx in (-1.2, 1.2):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.5, depth=0.32, location=(wx, wy, 0.5), rotation=(0, math.pi / 2, 0))
            w = bpy.context.object; w.data.materials.append(tyre); parts.append(w)
    for p in parts:
        p.location = (p.location.x, p.location.y, p.location.z); p.parent = e
    if night_lights:
        l = light("SPOT", (0, -6.2, 0.8), 2500, (1, 0.95, 0.85), target=(0, -20, 0), spot=60); l.parent = e
        l2 = light("AREA", (0, 0, 2.4), 300, (0.7, 0.9, 1.0), size=6); l2.parent = e  # interior glow
    return e


def corcovado(x=-60.0, y=140.0, h=38.0):
    """Distant Corcovado: hazy blue-grey granite peak + Christ the Redeemer on top. Background only, subtle."""
    haze = flat_mat("corc", (0.52, 0.62, 0.70), 1.0)
    bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=1, radius2=0.38, depth=1, location=(x, y, h / 2))
    m = bpy.context.object; m.scale = (h * 0.55, h * 0.35, h); m.rotation_euler = (0, math.radians(-6), 0.4); m.data.materials.append(haze)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=1, radius2=0.3, depth=1, location=(x + h * 0.7, y + 20, h * 0.27))
    m2 = bpy.context.object; m2.scale = (h * 0.8, h * 0.4, h * 0.55); m2.data.materials.append(haze)
    stone = flat_mat("christ", (0.92, 0.92, 0.9), 0.6, emit=(0.9, 0.9, 0.88), strength=0.4)
    top = h * 0.99; sc = h / 13.0
    box("christ_ped", (0.9 * sc, 0.9 * sc, 1.0 * sc), (x, y, top + 0.5 * sc), stone)
    box("christ_body", (0.7 * sc, 0.6 * sc, 3.2 * sc), (x, y, top + 2.6 * sc), stone)
    box("christ_arms", (3.6 * sc, 0.4 * sc, 0.45 * sc), (x, y, top + 3.7 * sc), stone)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3 * sc, location=(x, y, top + 4.5 * sc))
    bpy.context.object.data.materials.append(stone)

def mover(obj, v, a=0.0):
    """Per-frame move: obj.location += v*t (+ a*t² along v), via UPDATE."""
    p0 = obj.location.copy(); v = Vector(v)
    def upd(f, u):
        t = f / 30; obj.location = p0 + v * t + v.normalized() * 0.5 * a * t * t
    globals()["UPDATE"] = upd


def bus_stop(y=0.0):
    """Shelter: roof, back panel, bench, sign pole."""
    metal = flat_mat("stopmetal", (0.15, 0.17, 0.2), 0.4)
    box("stop_roof", (1.6, 3.2, 0.08), (0.9, y, 2.45), metal)
    box("stop_back", (0.05, 3.0, 1.9), (1.62, y, 1.4), flat_mat("stopglass", (0.55, 0.7, 0.75), 0.05))
    box("stop_bench", (0.4, 2.2, 0.06), (1.35, y, 0.48), flat_mat("bench", (0.5, 0.3, 0.15), 0.7))
    for py in (y - 1.5, y + 1.5):
        box("stop_post", (0.08, 0.08, 2.45), (1.6, py, 1.22), metal)
    box("stop_pole", (0.06, 0.06, 2.6), (-0.6, y - 1.9, 1.3), metal)
    box("stop_plate", (0.04, 0.5, 0.35), (-0.6, y - 1.9, 2.45), flat_mat("plate", (0.1, 0.35, 0.8), 0.4))


def arm_out(ch, side="Right"):
    """Hailing the bus: arm straight out toward the road, palm flat."""
    sx = -1 if side == "Right" else 1
    aim_local(ch, f"mixamorig:{side}Arm", (sx * 0.35, -1, 0.22))
    aim_local(ch, f"mixamorig:{side}ForeArm", (sx * 0.3, -1, 0.25))
    aim_local(ch, f"mixamorig:{side}Hand", (sx * 0.25, -1, 0.3))
    for pb in ch["arm"].pose.bones:
        if f"{side}Hand" in pb.name and not pb.name.endswith("Hand"): pb.rotation_quaternion = (1, 0, 0, 0)
    bpy.context.view_layer.update()


def arm_out_proud(ch):
    """Arm out + chin up + tiny sway; the 'never lower it' stance."""
    arm_out(ch)
    rot_bone(ch, "mixamorig:Head", (1, 0, 0), -8)
    rot_bone(ch, "mixamorig:Spine", (0, 0, 1), 2.5 * math.sin(2 * math.pi * 0.7 * FRAME / 30))


def stretch_morph(ch):
    """Ref beat: the hail turns into a fake stretch. 0-0.5 s arm out, 0.5-1.1 s arm sweeps overhead + side bend, then calf-stretch bob."""
    k = min(1.0, max(0.0, (FRAME / 30 - 0.5) / 0.6)); k = k * k * (3 - 2 * k)
    out = Vector((-0.35, -1, 0.22)).normalized(); up = Vector((-0.15, -0.1, 1)).normalized()
    d = (out * (1 - k) + up * k).normalized()
    aim_local(ch, "mixamorig:RightArm", tuple(d)); aim_local(ch, "mixamorig:RightForeArm", tuple((d + Vector((0.2 * k, 0, 0.1))).normalized()))
    aim_local(ch, "mixamorig:RightHand", tuple(d))
    rot_bone(ch, "mixamorig:Spine", (0, 1, 0), 14 * k); rot_bone(ch, "mixamorig:Spine1", (0, 1, 0), 10 * k)
    aim_local(ch, "mixamorig:LeftArm", (0.25, 0.1, -1)); aim_local(ch, "mixamorig:LeftForeArm", (-0.2, -0.4, -0.6))  # hand on hip
    if FRAME / 30 > 1.3:  # bob like a calf stretch, forced smile
        rot_bone(ch, "mixamorig:Hips", (1, 0, 0), 4 * math.sin(2 * math.pi * 1.6 * FRAME / 30))
    bpy.context.view_layer.update()


def eyes_side(ch):
    arm_out(ch) if False else None
    face(ch, {"eyeLookOutLeft": 0.9, "eyeLookInRight": 0.9, "mouthPressLeft": 0.4, "mouthPressRight": 0.4})


def stop_scene(people=True):
    day_street(); bus_stop(2.0)
    if people:
        b = person("bruna", "Idle", 20, (0.95, 2.4, 0), -math.pi / 2, shirt_rgb=RED)
        s = person("seu_jorge", "Idle", 40, (1.3, 1.4, 0), -math.pi / 2 - 0.3)
        return b, s


# ---------- DAY: the stop (0-10 s) ----------
def shot_b01():
    """Frame 0: Valdir at the stop, arm ALREADY out; the bus roars toward us from the far end, not slowing."""
    stop_scene()
    v = person("valdir", "Idle", 30, (-0.2, 2.6, 0), -math.pi / 2, down=False, fc=GRIN); keep(v, arm_out_proud)
    bb = bus(y=19); mover(bb, (0, -9, 0))
    camera((0.9, -2.6, 1.3), (-1.4, 6, 1.55), lens=24, dof=5.4, fstop=6)
    render(OUT)


def shot_b02():
    """'e ele passa direto': low side view, bus blasts past filling frame; Valdir's arm still out behind the blur."""
    stop_scene()
    v = person("valdir", "Idle", 30, (-0.2, 2.6, 0), -math.pi / 2, down=False); keep(v, arm_out)
    bb = bus(y=12); mover(bb, (0, -22, 0))
    camera((-5.6, 0.2, 1.0), (-0.2, 2.6, 1.4), lens=24, dof=5.6, fstop=8)
    render(OUT)


def shot_b03():
    """'finge que tava se alongando': medium on Valdir, the hail sweeps into a stretch; Bruna + Seu Jorge watch."""
    stop_scene()
    v = person("valdir", "Idle", 30, (-0.2, 2.6, 0), -math.pi / 2, down=False); keep(v, stretch_morph)
    camera((-2.3, 1.2, 1.25), (0.2, 2.5, 1.2), lens=26, dof=2.8, fstop=4.5)
    render(OUT)


def shot_b04():
    """'Isso é um erro.': close on his face mid-stretch, eyes slide sideways toward Bruna."""
    stop_scene()
    v = person("valdir", "Idle", 30, (-0.2, 2.6, 0), -math.pi / 2, down=False)
    globals()["FRAME"] = 60; stretch_morph(v); eyes_side(v)
    h = head(v); camera(h + Vector((-0.8, -0.25, -0.05)), h + Vector((0, 0, -0.05)), lens=30, dof=0.85, fstop=3.5)
    render(OUT)


def shot_b05():
    """'o motorista viu': outside the bus, driver's head + shoulders stuck out of his window, looking back past the side mirror at Valdir (arm still out) left at the stop."""
    day_street(); corcovado(x=-140, y=380, h=95)
    bb = bus(y=0)
    body = None
    for o in bb.children:
        if o.name.startswith("bus_body"): o.hide_render = True; body = o.active_material
    X = BUS_X
    box("b_low", (2.5, 11.5, 1.45), (X, 0, 1.075), body)
    box("b_roof", (2.5, 11.5, 0.25), (X, 0, 2.825), body)
    box("b_wallL", (0.05, 11.5, 0.9), (X - 1.22, 0, 2.25), body)
    box("b_wallR", (0.05, 9.7, 0.9), (X + 1.22, 0.85, 2.25), body)
    box("b_front", (2.5, 0.05, 0.9), (X, -5.74, 2.25), body)
    mm = flat_mat("mirr", (0.08, 0.08, 0.08), 0.4)
    box("m_arm", (0.08, 0.6, 0.04), (X + 1.45, -5.7, 2.5), mm); box("m_arm2", (0.5, 0.04, 0.04), (X + 1.45, -5.98, 2.5), mm)
    box("m_glass", (0.06, 0.28, 0.42), (X + 1.72, -5.95, 2.25), flat_mat("mglass", (0.75, 0.85, 0.95), 0.03))
    d = person("seu_jorge", "Idle", 30, (X + 0.7, -4.9, 0.75), 0, fc=GRIN)
    def lean_out(ch):
        aim_local(ch, "mixamorig:Spine1", (0.45, 0.0, 1))
        aim_local(ch, "mixamorig:Spine2", (0.9, 0.0, 1))
        aim_local(ch, "mixamorig:Neck", (0.9, 0.15, 0.8))
        aim_local(ch, "mixamorig:Head", (0.5, 0.15, 1))
        rot_bone(ch, "mixamorig:Head", (0, 1, 0), 70)   # turn to look back down the bus
        rot_bone(ch, "mixamorig:Head", (1, 0, 0), 8 * max(0, math.sin(2 * math.pi * 1.4 * FRAME / 30)))  # impressed nod
        aim_local(ch, "mixamorig:LeftArm", (1, 0.1, -0.2)); aim_local(ch, "mixamorig:LeftForeArm", (0.6, -0.6, -0.3))  # elbow on the sill
    keep(d, lean_out)
    v = person("valdir", "Idle", 30, (X + 1.9, 16, 0), math.pi, down=False); keep(v, arm_out)
    camera((X + 2.5, -2.4, 2.45), (X + 1.3, -5.0, 2.25), lens=30, dof=2.8, fstop=3.5)
    for e in [o for o in bpy.data.objects if o.name.startswith("street_lamp") and o.type == "EMPTY" and o.location.y < 6]:
        for c in e.children_recursive: c.hide_render = True
    render(OUT)


def shot_b06():
    """'São três passos.': wide, the empty stop, Valdir alone, arm still out, the bus a dot far away."""
    stop_scene(people=False); corcovado(x=380, y=330, h=110)
    v = person("valdir", "Idle", 30, (-0.2, 2.6, 0), -math.pi / 2, down=False); keep(v, arm_out_proud)
    bus(y=-60)
    camera((-6.5, -3.0, 2.2), (0.0, 2.6, 1.0), lens=22)
    render(OUT)


# ---------- 'Primeiro': arm out everywhere (10-13 s) ----------
def plain_room(tint):
    day()
    wallm = tex_mat("rplaster", "painted_plaster_wall", 0.6, tint=tint)
    plane("floor", (8, 8), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8))
    box("wallB", (8, 0.2, 3.2), (0, 2.0, 1.6), wallm); box("wallL", (0.2, 8, 3.2), (-2.5, 0, 1.6), wallm)
    light("AREA", (0.5, -2, 2.8), 300, (1, 0.97, 0.92), target=(0, 0.5, 1.2), size=3)


def shot_b07():
    """At home brushing teeth, arm out to the side, dead serious, mirror behind."""
    plain_room((0.75, 0.85, 0.95))
    box("mirror", (1.0, 0.03, 0.8), (0, 1.88, 1.7), flat_mat("mirror", (0.85, 0.9, 0.95), 0.02))
    box("sink", (0.7, 0.45, 0.85), (0, 1.6, 0.42), flat_mat("sink", (0.95, 0.95, 0.95), 0.2))
    v = person("valdir", "Idle", 30, (0, 0.9, 0), math.pi, down=False)
    def brush(ch):
        arm_out(ch, "Left")
        m = head(ch) + Vector((0, 0.12, -0.12))
        aim_bone(ch, "mixamorig:RightArm", (0.1, 0.5, -0.8)); aim_bone(ch, "mixamorig:RightForeArm", m - bone_world(ch, "mixamorig:RightForeArm"))
        rot_bone(ch, "mixamorig:RightHand", (0, 0, 1), 20 * math.sin(2 * math.pi * 4 * FRAME / 30))
    keep(v, brush)
    camera((1.35, 1.55, 1.6), (0, 0.85, 1.5), lens=26, dof=1.5, fstop=4)
    render(OUT)


def shot_b08():
    """At work typing one-handed, other arm out; colleague (Jefferson) stares over the partition."""
    plain_room((0.85, 0.85, 0.8))
    box("desk", (1.6, 0.8, 0.05), (0, 0.6, 0.75), flat_mat("desk", (0.55, 0.4, 0.28), 0.6))
    box("monitor", (0.6, 0.04, 0.4), (0, 0.85, 1.1), flat_mat("mon", (0.05, 0.05, 0.06), 0.2, emit=(0.6, 0.75, 1.0), strength=1.5))
    box("ochair", (0.5, 0.5, 0.45), (0, -0.1, 0.22), flat_mat("ochair", (0.1, 0.1, 0.12), 0.6))
    v = person("valdir", "SeatedTable", 30, (0, 0.05, 0), math.pi, down=False); keep(v, lambda ch: arm_out(ch, "Left"))
    j = person("jefferson", "Idle", 30, (1.5, 0.9, 0), math.pi + 0.6)
    camera((-1.3, -1.8, 1.4), (0, 0.4, 1.0), lens=26, dof=2.3, fstop=4)
    render(OUT)


# ---------- 'Segundo': chase the bus at night (13-21 s) ----------
def shot_b09():
    """Night: bus pulls away, Valdir jogs behind it, arm out. Camera tracks with him."""
    day_street(); corcovado(x=45, y=420, h=95)
    bb = bus(y=-4); bb.rotation_euler = (0, 0, math.pi)  # driving +Y away from camera
    mover(bb, (0, 2.6, 0))
    v = walker("valdir", 10, (BUS_X + 0.4, -12.5, 0), math.pi, fc=GRIN); WALKERS[-1] = (v, "DrunkRun", 10, 2.3)
    keep(v, arm_out)
    tl_ = light("AREA", (BUS_X + 1.5, -15.5, 2.5), 400, (0.6, 0.7, 1.0), target=(BUS_X, -12.5, 1), size=3); tl_.parent = None
    globals()["UPDATE2"] = None
    camera((BUS_X + 1.6, -15.8, 1.45), (BUS_X, -9, 1.35), lens=24); cam_track((0, 2.3, 0))
    render(OUT)


def shot_b10():
    """Stop by stop: he arrives panting at a lit stop just as the bus doors leave; arm out."""
    day_street(); bus_stop(2.0); corcovado(x=-120, y=-400, h=95)
    bb = bus(y=-2); bb.rotation_euler = (0, 0, math.pi); mover(bb, (0, 4.5, 0), a=2)
    v = walker("valdir", 4, (-0.3, -5.5, 0), math.pi); WALKERS[-1] = (v, "Running", 4, 2.45); keep(v, arm_out)
    light("AREA", (0.5, -3.5, 2.6), 300, (0.6, 0.7, 1.0), target=(-0.3, -5, 1), size=3)
    camera((1.2, 0.5, 1.5), (-0.3, -5.0, 1.2), lens=26, dof=5.6, fstop=6)
    render(OUT)


def shot_b11():
    """Inside the bus looking out the rear window: passengers turned round watching Valdir keep pace, arm out."""
    day_street(); corcovado(x=50, y=430, h=95)
    bb = bus(y=0)   # nose -Y, rear end at y=+5.75
    for o in bb.children:
        if o.name.startswith(("bus_body", "bus_winL")): o.hide_render = True
    shell = flat_mat("shell", (0.85, 0.85, 0.82), 0.5)
    box("floor_b", (2.4, 11.4, 0.1), (BUS_X, 0, 0.4), flat_mat("bfloor", (0.25, 0.25, 0.27), 0.8))
    box("roof_b", (2.5, 11.5, 0.08), (BUS_X, 0, 2.95), shell)
    for sx in (-1, 1):
        box("wall_lo", (0.06, 11.5, 0.9), (BUS_X + sx * 1.22, 0, 0.85), shell)
    box("rear_lo", (2.5, 0.06, 0.9), (BUS_X, 5.75, 0.85), shell)
    box("rear_frame", (2.5, 0.06, 0.15), (BUS_X, 5.75, 2.85), shell)
    for sx in (-0.6, 0.6):
        box("seat", (0.9, 0.45, 0.5), (BUS_X + sx, 3.4, 0.7), flat_mat("seatm", (0.15, 0.3, 0.6), 0.7))
    b = person("bruna", "Idle", 20, (BUS_X - 0.6, 4.1, 0.45), math.pi, shirt_rgb=RED)
    c = person("dona_cida", "Idle", 20, (BUS_X + 0.6, 4.1, 0.45), math.pi)
    for p_ in (b, c):
        keep(p_, lambda ch: aim_local(ch, "mixamorig:RightArm", (-0.2, -0.7, 0.4)))  # hand on the seat back
    v = walker("valdir", 6, (BUS_X, 9.5, 0), math.pi, fc=GRIN); WALKERS[-1] = (v, "Jogging", 6, 0.0); keep(v, arm_out)
    light("AREA", (BUS_X, 10.5, 2.2), 250, (1, 0.85, 0.6), target=(BUS_X, 9.5, 1), size=2)  # bus tail glow on him
    camera((BUS_X + 0.2, 0.6, 1.75), (BUS_X, 9.5, 1.3), lens=26, dof=8.9, fstop=8)
    render(OUT)


# ---------- 'Terceiro': the driver's birthday (21-30 s) ----------
def party_room():
    night(-0.3, (2.0, 7, 0.5))
    wallm = tex_mat("pplaster", "painted_plaster_wall", 0.6, tint=(0.95, 0.8, 0.6))
    plane("floor", (9, 9), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8))
    box("pwallB", (9, 0.2, 3.2), (0, 2.6, 1.6), wallm)
    box("ptable", (2.4, 1.0, 0.05), (0, 0.6, 0.78), flat_mat("cloth", (0.95, 0.95, 0.92), 0.8))
    box("ptlegs", (2.2, 0.8, 0.75), (0, 0.6, 0.37), flat_mat("tleg", (0.4, 0.25, 0.15), 0.7))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=0.16, location=(0, 0.55, 0.89))
    bpy.context.object.data.materials.append(flat_mat("cake", (0.95, 0.55, 0.65), 0.6))
    for i in range(5):
        a = i * 2 * math.pi / 5
        box("candle", (0.012, 0.012, 0.09), (0.12 * math.cos(a), 0.55 + 0.12 * math.sin(a), 1.02), flat_mat("cnd", (1, 1, 0.9), 0.3))
        box("flame", (0.012, 0.012, 0.025), (0.12 * math.cos(a), 0.55 + 0.12 * math.sin(a), 1.08), flat_mat("flm", (1, 0.7, 0.2), 0.2, emit=(1, 0.6, 0.15), strength=40))
    light("POINT", (0, 0.55, 1.15), 30, (1, 0.7, 0.35))
    light("AREA", (0, -2.5, 2.6), 120, (1, 0.85, 0.7), target=(0, 0.6, 1.0), size=3)
    for i, (x, rgb) in enumerate([(-1.6, (0.3, 0.5, 0.9)), (1.6, (0.9, 0.5, 0.3)), (-0.9, (0.6, 0.8, 0.4))]):
        box(f"balloon{i}", (0.28, 0.28, 0.34), (x, 2.3, 2.3 + 0.2 * i), flat_mat(f"bal{i}", rgb, 0.3))


def shot_b12():
    """Family sings parabéns around the driver; Valdir walks in from the door, arm out, and stops right behind the cake."""
    party_room()
    d = person("seu_jorge", "SeatedTable", 30, (0, -0.05, 0), 0, fc=GRIN)
    b = person("bruna", "Idle", 30, (-1.0, 0.1, 0), -0.4, shirt_rgb=RED); keep(b, lambda ch: both_up(ch, 0.25))
    c = person("dona_cida", "Idle", 30, (1.0, 0.1, 0), 0.4)
    v = walker("valdir", 10, (-2.6, 1.4, 0), math.pi / 2); WALKERS[-1] = (v, "Walking", 10, 0.9); keep(v, arm_out)
    camera((0.2, -3.1, 1.6), (0, 1.0, 1.15), lens=26, dof=3.4, fstop=5)
    render(OUT)


def shot_b13():
    """Freeze: everyone stops singing, Valdir behind the cake, arm out, eyes glowing; candles flicker."""
    party_room()
    d = person("seu_jorge", "SeatedTable", 30, (0, -0.05, 0), 0, fc={"jawOpen": 0.4})
    v = person("valdir", "Idle", 30, (0, 1.4, 0), 0, down=False); keep(v, arm_out); glow_eyes(v, 60)
    h = head(v); globals()["PUSH"] = 0.25
    camera((0.35, -1.2, 1.75), h + Vector((0, 0, -0.3)), lens=28, dof=2.7, fstop=4)
    render(OUT)


def shot_b14():
    """'Ele finalmente vai parar, porque…': the driver slowly raises his palm like a STOP sign. Hard cut."""
    party_room()
    d = person("seu_jorge", "SeatedTable", 30, (0, -0.05, 0), 0)
    def raise_palm(ch):
        k = min(1.0, FRAME / 40); k = k * k * (3 - 2 * k)
        aim_local(ch, "mixamorig:RightArm", (-0.4, -0.6 * k - 0.1, -0.9 + 1.2 * k))
        aim_local(ch, "mixamorig:RightForeArm", (-0.1, -0.3, -0.5 + 1.5 * k)); aim_local(ch, "mixamorig:RightHand", (0, 0.3 * k, 1))
    keep(d, raise_palm)
    h = head(d)
    camera(h + Vector((0.35, -1.25, -0.15)), h + Vector((0.1, 0, -0.15)), lens=30, dof=1.3, fstop=3.5)
    render(OUT)
