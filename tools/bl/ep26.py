# EP26 "elevador": closed the lift doors on someone running for it. Gesture: the button press. Shots shot_d01..d13.
# Lift car at origin, open side faces the lobby (+Y). Characters inside face +Y (rot pi); lobby people face -Y (rot 0).
PANEL = (0.74, 0.55, 1.18)              # call panel on the inner right wall, beside the door
NAVY26 = (0.08, 0.12, 0.3)


def ease(k): return k * k * (3 - 2 * k)


def lift(night=False, doors=None):
    """Steel lift car + lobby. doors(f) -> closed fraction 0..1 (both panels slide in)."""
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.25)
    steel = flat_mat("steel26", (0.62, 0.63, 0.66), 0.28); steel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.85
    wood = flat_mat("wood26", (0.42, 0.27, 0.16), 0.6); floor = flat_mat("lfloor", (0.2, 0.2, 0.22), 0.5)
    # car
    box("cfloor", (1.7, 1.6, 0.05), (0, 0, -0.025), floor)
    box("cceil", (1.7, 1.6, 0.05), (0, 0, 2.35), flat_mat("ceil26", (0.92, 0.92, 0.9), 0.5, emit=(1, 0.97, 0.9), strength=1.2))
    box("cback", (1.7, 0.05, 2.4), (0, -0.8, 1.2), wood)
    for sx in (-1, 1): box(f"cside{sx}", (0.05, 1.6, 2.4), (sx * 0.85, 0, 1.2), steel)
    box("handrail", (1.5, 0.04, 0.04), (0, -0.74, 0.95), steel)
    box("mirror", (1.2, 0.02, 1.0), (0, -0.77, 1.55), flat_mat("mirror26", (0.8, 0.85, 0.9), 0.05))
    # front wall with door opening (x -0.6..0.6) at y=0.8
    lob = flat_mat("lobwall", (0.86, 0.83, 0.76), 0.8)
    for sx in (-1, 1): box(f"front{sx}", (0.6, 0.12, 2.4), (sx * 0.9, 0.86, 1.2), steel)
    box("lintel", (1.8, 0.12, 0.3), (0, 0.86, 2.25), steel)
    pan = box("panel", (0.02, 0.16, 0.42), PANEL, flat_mat("panel26", (0.1, 0.1, 0.11), 0.3))
    btn = flat_mat("btn26", (1, 0.75, 0.3), 0.3, emit=(1, 0.7, 0.25), strength=2)
    for k in range(6): bpy.ops.mesh.primitive_cylinder_add(radius=0.018, depth=0.02, location=(PANEL[0] - 0.015, PANEL[1] + (0.04 if k % 2 else -0.04), PANEL[2] + 0.12 - (k // 2) * 0.08), rotation=(0, math.pi / 2, 0)); bpy.context.object.data.materials.append(btn)
    L = box("doorL", (0.62, 0.04, 2.1), (-0.31, 0.8, 1.05), steel); R = box("doorR", (0.62, 0.04, 2.1), (0.31, 0.8, 1.05), steel)
    # lobby
    box("lobfloor", (12, 12, 0.05), (0, 6.9, -0.025), tex_mat("lobfl", f"{A}/tex/marble") if os.path.isdir(f"{A}/tex/marble") else flat_mat("lobfl", (0.78, 0.74, 0.68), 0.25))
    for sx in (-1, 1): box(f"lobwallF{sx}", (5.4, 0.1, 3.2), (sx * 3.3, 0.95, 1.6), lob)
    box("lobwallFtop", (1.2, 0.1, 1.1), (0, 0.95, 2.65), lob)
    box("lobwallB", (12, 0.1, 3.2), (0, 9.0, 1.6), lob)
    for sx in (-1, 1): box(f"lobside{sx}", (0.1, 8, 3.2), (sx * 4.0, 5, 1.6), lob)
    box("lobceil", (12, 12, 0.05), (0, 5, 3.2), flat_mat("lceil", (0.95, 0.95, 0.93), 0.6))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.28, depth=0.5, location=(-2.6, 2.0, 0.25)); bpy.context.object.data.materials.append(flat_mat("pot", (0.85, 0.82, 0.78), 0.6))
    bpy.ops.mesh.primitive_ico_sphere_add(radius=0.55, location=(-2.6, 2.0, 1.0)); bpy.context.object.data.materials.append(flat_mat("leaf26", (0.12, 0.42, 0.16), 0.8))
    box("mailbox", (1.4, 0.3, 0.9), (2.8, 8.8, 1.3), flat_mat("mail26", (0.55, 0.4, 0.25), 0.6))
    box("doormat", (1.2, 0.8, 0.01), (0, 1.5, 0.005), flat_mat("mat26", (0.25, 0.15, 0.1), 0.95))
    light("AREA", (0, 0, 2.3), 60, (1, 0.96, 0.88), size=1.2)
    light("AREA", (0, 4.5, 3.1), 260, (1, 0.97, 0.9), target=(0, 3, 0), size=4)
    light("AREA", (0.2, 2.6, 1.8), 90, (1, 0.97, 0.92), target=(0, -0.2, 1.4), size=1.5)
    def up(f, u=None):
        k = doors(f) if doors else 0
        L.location.x = -0.62 * (1 - k); R.location.x = 0.62 * (1 - k)
    return up


def press(c, target=PANEL, hold=None, tap=None):
    """Right finger on the panel. tap=(f0, rate): repeated jabs."""
    def fn(ch):
        t = Vector(target) + Vector((-0.02, 0, 0))
        if tap and FRAME >= tap[0]: t += Vector((-0.06 * abs(math.sin((FRAME - tap[0]) * tap[1])), 0, 0))
        hand_to(ch, "Right", t, (0.9, 0.1, 0.1))
    keep(c, fn)


def valdir26(loc=(0.2, 0.0), rgb=None, fc=None, pressing=True, look=0):
    v = clip("valdir", "Idle", 30, (loc[0], loc[1], 0), math.pi, rate=0.35, fc=fc or DEADPAN)
    if rgb: shirt(v, rgb)
    keep(v, lambda c: (aim_local(c, "mixamorig:LeftArm", (0.12, 0.05, -1)), aim_local(c, "mixamorig:LeftForeArm", (0.04, -0.12, -1)), head_yaw(c, look)))
    if pressing: press(v)
    return v


def runner(name="jefferson", y0=7.5, y1=1.25, f0=0, f1=60, rgb=None, fc=None, anim="Running"):
    """Runs at the lift down the lobby (-Y), arm reaching, stops nose-to-door."""
    c = clip(name, anim, 5, (0.1, y0, 0), 0, rate=1.0, fc=fc or dict(SHOCK, jawOpen=0.4))
    if rgb: shirt(c, rgb)
    def fn(ch):
        k = ramp(f0, f1); ch["root"].location.y = y0 + (y1 - y0) * k
        if k > 0.55: aim_local(ch, "mixamorig:RightArm", (-0.2, -1, 0.15)); aim_local(ch, "mixamorig:RightForeArm", (-0.05, -1, 0.1))
    keep(c, fn)
    return c


def stander(name, loc=(0.0, 1.3), rgb=None, fc=None):
    c = clip(name, "Idle", 25, (loc[0], loc[1], 0), 0, rate=0.35, fc=fc or STARE)
    if rgb: shirt(c, rgb)
    keep(c, arms_down_local)
    return c


def closing(f0, f1): return lambda f: ease(max(0, min(1, (f - f0) / max(1, f1 - f0))))


# ---------------- shots (cuts 0 3.7 7.3 8.4 10.6 11.8 15.3 17.6 18.5 19.25 20.7 24.0 25.15 27.3) ----------------
def shot_d01():
    """FRAME 0: from the back of the lift: Jefferson already sprinting at us across the lobby; Valdir's finger on CLOSE; doors shut in his face."""
    up = lift(doors=closing(40, 85)); valdir26(fc=DEADPAN); runner(f0=0, f1=82)
    globals()["UPDATE"] = up
    camera((-0.62, -0.7, 1.65), (0.25, 1.5, 1.35), lens=20, dof=2.4, fstop=5)
    render(OUT)


def shot_d02():
    """'finge que estava apertando o botão de abrir': Valdir jabbing the panel with fake concern; doors closed."""
    up = lift(doors=lambda f: 1); v = valdir26(fc=dict(SHOCK, mouthFrownLeft=0.5, mouthFrownRight=0.5), pressing=False, look=-20); press(v, tap=(0, 0.45))
    globals()["UPDATE"] = up
    camera((-0.45, 0.55, 1.45), (0.55, 0.0, 1.35), lens=24, dof=1.0, fstop=3.2)
    render(OUT)


def shot_d03():
    """'Isso é um erro.': tight on Valdir, deadpan, finger still on the button."""
    up = lift(doors=lambda f: 1); valdir26(fc=DEADPAN)
    globals()["UPDATE"] = up
    camera((0.05, 0.6, 1.62), (0.2, -0.1, 1.6), lens=40, dof=0.65, fstop=2.8)
    globals()["LIFE"] = False; globals()["PUSH"] = 0.1
    render(OUT)


def shot_d04():
    """'ele viu o seu dedo.': lobby side, doors nearly shut: Jefferson's stare through the gap, Valdir's finger on the button inside."""
    up = lift(doors=lambda f: 0.62 + 0.05 * ramp(0, 60)); valdir26(fc=DEADPAN); stander("jefferson", (0.05, 1.25), fc=dict(STARE, browDownLeft=0.7, browDownRight=0.7))
    globals()["UPDATE"] = up
    camera((0.5, -0.35, 1.62), (0.05, 1.25, 1.6), lens=34, dof=1.6, fstop=3.2)
    render(OUT)


def shot_d05():
    """'São três passos.': inside, doors shut, Valdir alone, ding, stares ahead."""
    up = lift(doors=lambda f: 1); valdir26(fc=DEADPAN, pressing=False)
    globals()["UPDATE"] = up
    camera((-0.6, 0.65, 1.5), (0.2, -0.2, 1.45), lens=26, dof=1.2, fstop=4)
    render(OUT)


def shot_d06():
    """'Primeiro, aperte o fechar de novo. Olhando pra ele.': doors open, Jefferson in the doorway; Valdir holds his eye and slowly presses close again."""
    up = lift(doors=closing(55, 95)); valdir26(fc=dict(DEADPAN, eyeSquintLeft=0.4, eyeSquintRight=0.4), look=0)
    stander("jefferson", (0.1, 1.35), fc=STARE)
    globals()["UPDATE"] = up
    camera((-1.7, 2.6, 1.5), (0.1, 0.5, 1.45), lens=24, dof=2.6, fstop=5)
    render(OUT)


def shot_d07():
    """'Segundo, faça isso todo dia.': next morning, new shirt, Jefferson again in a suit with coffee; doors closing on him."""
    up = lift(doors=closing(10, 50)); valdir26(rgb=(0.15, 0.45, 0.8), fc=DEADPAN); stander("jefferson", (0.1, 1.3), rgb=(0.25, 0.25, 0.28), fc=dict(STARE, mouthFrownLeft=0.6, mouthFrownRight=0.6))
    globals()["UPDATE"] = up
    camera((-0.55, -0.6, 1.55), (0.15, 2.0, 1.4), lens=24, dof=2.2, fstop=4.5)
    render(OUT)


def door_on(name, rgb, fc=None, f0=0, f1=22):
    up = lift(doors=closing(f0, f1)); valdir26(fc=DEADPAN); stander(name, (0.1, 1.3), rgb=rgb, fc=fc or STARE)
    globals()["UPDATE"] = up
    camera((-0.45, -0.55, 1.5), (0.1, 1.6, 1.45), lens=26, dof=2.0, fstop=4)
    render(OUT)


def shot_d08():
    """'O porteiro,': Seu Jorge in navy uniform; doors shut on him."""
    door_on("seu_jorge", NAVY26)


def shot_d09():
    """'o síndico,': Jefferson with a clipboard; doors shut on him."""
    door_on("jefferson", (0.9, 0.9, 0.88), fc=dict(STARE, browDownLeft=0.8, browDownRight=0.8))


def shot_d10():
    """'a vizinha do quarto andar.': Dona Cida; doors shut on her."""
    door_on("dona_cida", (0.75, 0.2, 0.45), fc=dict(STARE, mouthPressLeft=0.7, mouthPressRight=0.7), f1=36)


def meeting(gasp=None):
    """Condo meeting in the salão de festas: residents standing in two rows facing Valdir at a lectern with a lift panel on a stand."""
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.3)
    box("mfloor", (10, 10, 0.05), (0, 0, -0.025), flat_mat("mfl", (0.6, 0.45, 0.32), 0.5))
    wall = flat_mat("mwall", (0.9, 0.88, 0.82), 0.8)
    box("mback", (10, 0.1, 3.2), (0, 3.2, 1.6), wall); box("mleft", (0.1, 10, 3.2), (-4, 0, 1.6), wall); box("mright", (0.1, 10, 3.2), (4, 0, 1.6), wall)
    box("mceil", (10, 10, 0.05), (0, 0, 3.2), flat_mat("mceil", (0.95, 0.95, 0.95), 0.6, emit=(1, 1, 1), strength=0.2))
    card("pauta", f"{ROOT}/ep26_elevador/tex/pauta.png", 1.6, (-1.3, 3.13, 1.9), (math.pi / 2, 0, 0))
    box("lectern", (0.6, 0.4, 1.05), (-0.6, 2.2, 0.525), flat_mat("lect", (0.35, 0.22, 0.12), 0.6))
    box("pstand", (0.05, 0.05, 1.1), (0.35, 2.25, 0.55), flat_mat("pst", (0.2, 0.2, 0.2), 0.4))
    box("bigpanel", (0.32, 0.06, 0.5), (0.35, 2.25, 1.3), flat_mat("bpan", (0.62, 0.63, 0.66), 0.3))
    bpy.ops.mesh.primitive_cylinder_add(radius=0.06, depth=0.03, location=(0.35, 2.21, 1.38), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(flat_mat("bigbtn", (1, 0.7, 0.25), 0.3, emit=(1, 0.65, 0.2), strength=3))
    v = clip("valdir", "Idle", 30, (0.0, 2.3, 0), 0, rate=0.35, fc=DEADPAN)
    keep(v, lambda c: (aim_local(c, "mixamorig:LeftArm", (0.12, 0.05, -1)), aim_local(c, "mixamorig:LeftForeArm", (0.04, -0.12, -1)),
                       hand_to(c, "Right", (0.35, 2.17, 1.38), (-0.2, -0.9, 0.1)) if FRAME >= (gasp or 0) - 8 else arms_down_local(c)))
    R = []
    for k, (n, x, y) in enumerate((("jefferson", -1.2, 0.2), ("bruna", 0.0, 0.0), ("seu_jorge", 1.2, 0.25), ("dona_cida", -0.6, -1.0))):
        c = clip(n, "Idle", 20 + 7 * k, (x, y, 0), math.pi, rate=0.35, fc=DEADPAN)
        shirt(c, ((0.85, 0.3, 0.25), (0.2, 0.55, 0.45), (0.25, 0.3, 0.6), (0.8, 0.6, 0.2))[k])
        keep(c, lambda ch: (arms_down_local(ch), face(ch, mix(DEADPAN, SHOCK, ramp(gasp, gasp + 5)) if gasp is not None else DEADPAN)))
        R.append(c)
    light("AREA", (0, 0.5, 3.0), 220, (1, 0.96, 0.9), target=(0, 1.5, 1.2), size=4)
    light("AREA", (0.5, 0.8, 2.0), 60, (1, 0.95, 0.9), target=(0, 2.3, 1.5), size=1.2)
    return v, R


def shot_d11():
    """'Terceiro, na reunião de condomínio, quando te derem a palavra, aperte o botão.': over the residents' shoulders; Valdir at the lectern beside a lift panel on a stand."""
    meeting(gasp=82)
    camera((0.9, -2.8, 1.75), (0, 2.3, 1.35), lens=30, dof=5.1, fstop=5)
    globals()["PUSH"] = 0.06
    render(OUT)


def shot_d12():
    """The press: close on Valdir, finger on the big button, staring them down; reverse: shocked residents."""
    meeting(gasp=0)
    camera((0.6, 0.9, 1.5), (0.15, 2.3, 1.45), lens=32, dof=1.5, fstop=3.2)
    render(OUT)


def shot_d13():
    """'Uma hora eles mudam de prédio, porque…': lobby, residents carrying boxes out past the lift; Valdir inside, finger on CLOSE."""
    up = lift(doors=lambda f: 0)
    valdir26(fc=DEADPAN)
    for k, (n, x) in enumerate((("bruna", -1.3), ("seu_jorge", 1.6), ("dona_cida", -2.4))):
        c = clip(n, "Carrying", 10 + 6 * k, (x, 3.0 + k * 0.6, 0), math.radians(90 if x < 0 else -90), rate=1.0, fc=DEADPAN)
        bx = box(f"mbox{k}", (0.45, 0.35, 0.35), (0, 0, 0), flat_mat("cardboard", (0.7, 0.52, 0.32), 0.9))
        keep(c, lambda ch, b=bx, xx=x: (setattr(ch["root"].location, "x", xx + (1 if xx < 0 else -1) * 0.03 * FRAME),
                                       setattr(b, "location", bone_world(ch, "mixamorig:Spine2") + ch["root"].matrix_world.to_quaternion() @ Vector((0, -0.35, 0)))))
    globals()["UPDATE"] = up
    camera((-0.5, -0.6, 1.5), (0.1, 3.0, 1.3), lens=22, dof=3.2, fstop=5)
    render(OUT)
