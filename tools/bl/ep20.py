# EP20 "pix": PIX to the wrong person. Rival look, reuses ep17/ep19 sets. exec'd by shot.py after ep19.py. Shots shot_u01..u17.
T20 = ROOT + "/ep20_pix/tex"
MARIA_SHIRT = (0.55, 0.3, 0.85)
PANIC = dict(STARE, jawOpen=0.22, browInnerUp=0.9, eyeWideLeft=1.0, eyeWideRight=1.0)


def ui20(name, w, loc, rz=0.0):
    return card(name, f"{T20}/{name}.png", w, loc, (math.pi / 2, 0, rz), emit=0.35)


def maria_room():
    tia_room()
    for o in bpy.data.objects:
        if o.name.startswith("tback"): o.data.materials[0] = flat_mat("mwall", (0.78, 0.86, 1.0), 0.7)


def maria_seated(fc=None):
    c = person("bruna", "SittingChair", 30, (0, 0.55, 0), 0, down=False, shirt_rgb=MARIA_SHIRT, fc=fc or DEADPAN)
    sit_at(c, (0, 0.5, 0.5)); lap_arms(c); keep(c, chair_legs)
    return c


def maria_phone_card(img, w, loc, fc=None, f0=2):
    maria_room()
    c = maria_seated(fc)
    ph = make_phone("mphone"); cd = ui20(img, w, loc)
    keep(c, lambda c_: (phone_low(c_, ph, jab=False, nod=8), pop_card(cd, f0, f0 + 6)))
    camera((0.3, -1.75, 1.2), (0.0, 0.5, 1.12), lens=35, dof=2.3, fstop=6)
    return c


def bags(c):
    """Shopping bags hanging from both hands (call from a keep fn after the walk cycle)."""
    cols = [SAT["pink"], SAT["yellow"], SAT["teal"], SAT["orange"]]
    out = []
    for i, side in enumerate(("Left", "Right")):
        for k in range(2):
            b = box(f"bag{i}{k}", (0.32, 0.12, 0.38), (0, 0, 0), flat_mat(f"bagm{i}{k}", cols[i * 2 + k], 0.6)); out.append((b, side, k))
    def fn(c_):
        bpy.context.view_layer.update()
        q = c_["root"].matrix_world.to_quaternion()
        for b, side, k in out:
            b.location = hand_pt(c_, side) + q @ Vector(((0.08 if side == "Left" else -0.08) * (1 + k * 1.6), 0.02 * k, -0.24))
            b.rotation_euler = q.to_euler()
    keep(c, fn)


def maquininha(c, side="Left"):
    m = box("maq", (0.08, 0.025, 0.16), (0, 0, 0), flat_mat("maqb", (0.1, 0.1, 0.12), 0.3))
    s = card("maqs", f"{T20}/maq.png", 0.065, (0, 0, 0), (math.pi / 2, 0, 0), emit=0.6)
    def fn(c_):
        q = c_["root"].matrix_world.to_quaternion()
        t = bone_world(c_, "mixamorig:Spine2") + q @ Vector((0.05 if side == "Left" else -0.05, -0.48, 0.05))
        hand_to(c_, side, t, (0, -1, 0.2)); bpy.context.view_layer.update()
        p = hand_pt(c_, side) + q @ Vector((0, -0.06, 0.06))
        m.location = p; m.rotation_euler = (q @ Quaternion((1, 0, 0), math.radians(-15))).to_euler()
        s.location = p + q @ Vector((0, -0.014, 0.03)); s.rotation_euler = (q @ Quaternion((1, 0, 0), math.radians(90 - 15))).to_euler()
    keep(c, fn)


def paulista(screen=True):
    street_city()
    tower(10, 66, 22, 12, 70, (0.92, 0.94, 0.98), "pscreen_t")
    if screen:
        box("pframe", (21, 0.8, 12.6), (10, 59.6, 30), flat_mat("pfr", (0.05, 0.05, 0.06), 0.3))
        card("paul", f"{T20}/paulista.png", 20, (10, 59.15, 30), (math.pi / 2, 0, 0), emit=1.4)


# ---------------- shots ----------------
# cuts: 0 1.42 2.14 4.48 5.32 6.04 7.16 9.04 10.56 12.08 13.90 14.82 17.52 18.60 20.22 22.84 24.82 | 25.6
def frame0_u(full=False):
    v, j = sala_pair(vfc=PANIC, jfc=DEADPAN)
    ph = make_phone(); cd = ui20("ui_pixsent", 0.9, (0.02, 0.15, 1.56))
    keep(v, lambda c: (phone_low(c, ph, jab=False, nod=10), pop_card(cd, -10 if full else 0, 1 if full else 6)))
    keep(j, lambda c: head_yaw(c, 22))
    camera((0.0, -1.75, 1.12), (0.0, 0.6, 1.08), lens=32, dof=2.35, fstop=6)
    globals()["PUSH"] = 0.08


def shot_u01():
    """FRAME 0: Valdir on the sofa, phone in both hands, face dropping; PIX ENVIADO R$ 500 para MARIA S. pops above."""
    frame0_u(); render(OUT)


def shot_u02():
    """'pra pessoa errada': the bank screen, R$ 500,00 para MARIA S. in red."""
    maria_room()
    c = maria_seated(dict(GRIN, jawOpen=0.12))
    ph = make_phone("mphone"); keep(c, lambda c_: phone_low(c_, ph, jab=False, nod=6))
    camera((0.3, -1.6, 1.2), (0.0, 0.5, 1.12), lens=35, dof=2.1, fstop=6)
    render(OUT)


def shot_u03():
    """'a maioria manda mensagem pedindo pra devolver': Valdir typing, the 'pode devolver, por favor?' bubble."""
    v, j = sala_pair(vfc=dict(DEADPAN, browInnerUp=0.7), jfc=DEADPAN)
    ph = make_phone(); cd = ui20("ui_msg", 0.85, (-0.3, 0.1, 1.62))
    keep(v, lambda c: (phone_low(c, ph), pop_card(cd, 2, 8)))
    camera((-0.15, -1.55, 1.2), (-0.3, 0.6, 1.0), lens=35, dof=2.2, fstop=5)
    render(OUT)


def shot_u04():
    """'devolver.': Maria in her armchair reads it. 'Visualizado'."""
    maria_phone_card("ui_seen", 0.7, (0.0, 0.1, 1.62), dict(DEADPAN, mouthPressLeft=0.5, mouthPressRight=0.5), 0); render(OUT)


def shot_u05():
    """'Erro.': tight on Valdir, dead still."""
    v, j = sala_pair(vfc=DEADPAN)
    h = head(v)
    camera(h + Vector((0, -1.0, -0.02)), h + Vector((0, 0, -0.06)), lens=50, dof=1.0, fstop=4)
    globals()["PUSH"] = 0.14
    render(OUT)


def shot_u06():
    """'Ela já gastou.': Maria strides down the bright avenue with four shopping bags."""
    street_city()
    m = walker("bruna", 6, (10, 3.6, 0), 0, fc=dict(GRIN, jawOpen=0.05), rgb=MARIA_SHIRT)
    bags(m)
    camera((10, -1.5, 1.4), (10, 3.6, 1.1), lens=38, dof=5.1, fstop=8)
    cam_track((0, -0.9, 0)); globals()["PUSH"] = 0.0
    render(OUT)


def shot_u07():
    """'A solução tem três etapas.': Valdir walks at camera, same avenue."""
    street_city()
    walker("valdir", 6, (10, 3.6, 0), 0, fc=DEADPAN)
    camera((10, -1.5, 1.45), (10, 3.6, 1.2), lens=38, dof=5.1, fstop=8)
    cam_track((0, -0.9, 0)); globals()["PUSH"] = 0.0
    render(OUT)


def shot_u08():
    """'Primeiro, mande um PIX': kitchen, Valdir standing, typing with intent."""
    kitchen()
    v = person("valdir", None, 30, (0.0, 0.5, 0), 0, fc=dict(DEADPAN, browDownLeft=0.5, browDownRight=0.5))
    ph = make_phone(); keep(v, lambda c: phone_low(c, ph, nod=14))
    camera((0.0, -1.9, 1.5), (0.0, 0.5, 1.35), lens=35, dof=2.4, fstop=6)
    render(OUT)


def shot_u09():
    """'de um centavo por dia': screen, R$ 0,01, descrição devolve, repetir todo dia ON."""
    kitchen()
    v = person("valdir", None, 30, (0.0, 0.5, 0), 0, fc=dict(DEADPAN, browDownLeft=0.7, browDownRight=0.7))
    ph = make_phone(); keep(v, lambda c: phone_low(c, ph, nod=14))
    camera((0.0, -0.75, 1.42), (0.0, 0.5, 1.3), lens=40, dof=1.25, fstop=4)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_u10():
    """'Na descrição: devolve.': Maria's phone, a stack of R$ 0,01 'devolve' PIXs."""
    maria_phone_card("ui_cents", 0.62, (0.0, 0.05, 1.75), dict(STARE, mouthFrownLeft=0.5, mouthFrownRight=0.5), 0); render(OUT)


def shot_u11():
    """'Segundo,': Valdir walks up the path to her yellow house."""
    yellow_house(door_open=False)
    walker("valdir", 6, (0, -1.8, 0), math.pi, fc=DEADPAN)
    camera((0.0, -4.6, 1.55), (0.0, 2.2, 1.3), lens=35, dof=2.9, fstop=8)
    cam_track((0, 0.9, 0)); globals()["PUSH"] = 0.0
    render(OUT)


def shot_u12():
    """'vá até a casa dela todo dia, no mesmo horário': doorway, Maria opens, Valdir already there, hand out."""
    yellow_house(door_open=True)
    person("bruna", None, 30, (0.1, 2.05, 0), -0.53, shirt_rgb=MARIA_SHIRT, fc=dict(STARE, mouthFrownLeft=0.6, mouthFrownRight=0.6))
    v = person("valdir", None, 30, (-0.42, 1.2, 0), 2.61, fc=DEADPAN)
    keep(v, lambda c: hand_to(c, "Left", bone_world(c, "mixamorig:Spine2") + Vector((0.25, 0.45, -0.05)), (0, 0.3, 0.3)))
    camera((1.7, -0.6, 1.5), (-0.2, 1.7, 1.4), lens=35, dof=2.8, fstop=5)
    render(OUT)


def shot_u13():
    """'Com a maquininha.': straight-on, Valdir holds the card machine out at the lens: R$ 500,00 APROXIME."""
    yellow_house(door_open=True)
    v = person("valdir", None, 30, (0.0, 0.6, 0), 0, fc=DEADPAN)
    maquininha(v)
    camera((0.0, -0.6, 1.45), (0.0, 0.6, 1.3), lens=35, dof=0.95, fstop=4)
    globals()["PUSH"] = 0.1
    render(OUT)


def shot_u14():
    """'Terceiro,': aerial down the Paulista-style avenue onto a giant LED screen: DEVOLVE, MARIA + her PIX key."""
    paulista()
    camera((10, -22, 22), (10, 60, 27), lens=35, dof=None)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_u15():
    """'alugue o telão da Avenida Paulista e coloque a chave PIX dela': street level, Valdir arms up under the screen."""
    paulista()
    v = person("valdir", None, 30, (10, 8, 0), 0, fc=dict(GRIN, jawOpen=0.08))
    keep(v, lambda c: both_up(c))
    m = person("bruna", None, 30, (12.5, 30, 0), 0, shirt_rgb=MARIA_SHIRT, fc=dict(STARE, mouthFrownLeft=0.7, mouthFrownRight=0.7))
    camera((10, 2.5, 1.2), (10, 59, 24), lens=24, dof=None)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_u16():
    """'Agora ela te manda PIX todo dia,': Maria in her armchair sending HIM money, stack of R$ 20 / 50 / 100 / 500 'toma, sai daqui'."""
    maria_phone_card("ui_paid", 0.62, (0.0, 0.05, 1.75), dict(DEADPAN, mouthFrownLeft=0.7, mouthFrownRight=0.7), 0)
    render(OUT)


def shot_u17():
    """'porque…': hard cut back to frame 0 so it loops."""
    frame0_u(full=True); render(OUT)
