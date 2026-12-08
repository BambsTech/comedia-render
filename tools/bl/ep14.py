# EP14 "puxe": you push the PUXE door in front of the bakery queue. Bakery -> 6 a.m. every day -> office party with the door.
# exec'd by shot.py after ep13.py. Shots shot_i01..i13. Reuses copa() (ep11), point_at (ep11), clip (ep10), walker (ep03).
T14 = ROOT + "/ep14_puxe/tex"
DX, DY = -3.0, 0.0      # bakery door: in the left wall, hinge at y=-0.45, faces +X (inside) / -X (outside)
DW, DH = 0.9, 2.1
DOOR = {}


def make_door(loc, rot_z, name="pdoor"):
    """Glass-top shop door with PUXE sticker on both faces + push bar. Returns the hinge pivot (rotate .z to rattle/open)."""
    piv = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(piv)
    piv.location = loc; piv.rotation_euler = (0, 0, rot_z)
    fr = flat_mat("dfr", (0.12, 0.12, 0.13), 0.35); glass = flat_mat("dglass", (0.75, 0.85, 0.9), 0.05, emit=(0.85, 0.92, 1.0), strength=0.25)
    parts = [box("dstile1", (0.06, 0.05, DH), (0.03, 0, DH / 2), fr), box("dstile2", (0.06, 0.05, DH), (DW - 0.03, 0, DH / 2), fr),
             box("drailT", (DW, 0.05, 0.08), (DW / 2, 0, DH - 0.04), fr), box("dpanel", (DW, 0.05, 0.75), (DW / 2, 0, 0.375), fr),
             box("drailM", (DW, 0.05, 0.3), (DW / 2, 0, 1.35), fr),
             box("dbar", (DW * 0.7, 0.05, 0.04), (DW / 2, -0.06, 1.0), flat_mat("dbarm", (0.8, 0.8, 0.82), 0.2))]
    for sgn, nm in ((-1, "puxeA"), (1, "puxeB")):
        c = card(nm, f"{T14}/puxe.png", 0.6, (DW / 2, sgn * 0.03, 1.35), (math.pi / 2, 0, 0 if sgn < 0 else math.pi)); parts.append(c)
    for o in parts:
        o.parent = piv
    return piv


def rattle(piv, base, amp=3.0, hz=5.0):
    """Door shakes against its frame (it never opens: wrong way)."""
    def fn(c):
        piv.rotation_euler.z = base + math.radians(amp * max(0, math.sin(2 * math.pi * hz * FRAME / 30)))
    return fn


def push_pose(c, hi=1.0):
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(c, f"mixamorig:{side}Arm", (sx * 0.12, -1, 0.05 * hi))
        aim_local(c, f"mixamorig:{side}ForeArm", (sx * 0.02, -1, 0.25))
        aim_local(c, f"mixamorig:{side}Hand", (0, -0.4, 1))


def padaria(dawn=False, queue=True, qfc=None):
    """Brazilian padaria: counter with glass vitrine + pão francês, price board, sign, door in the left wall to the street."""
    global EXPO, VT
    if dawn:
        night(-0.55, (2.5, 7, 0.35))
    else:
        world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.45); EXPO = -1.0; VT = "AgX"
    plane("pfloor", (6, 6), (0, 0.5, 0), mat=checker_mat())
    plane("street", (6, 10), (-6.0, 0, -0.01), mat=tex_mat("calc", "concrete_floor", 0.9, tint=(0.8, 0.78, 0.75)) if False else flat_mat("calc", (0.55, 0.55, 0.55), 0.9))
    plane("pceil", (6, 6), (0, 0.5, 2.9), rot=(math.pi, 0, 0), mat=flat_mat("pceilm", (0.96, 0.95, 0.9), 0.9))
    up = tex_mat("pwall", "painted_plaster_wall", 0.6, tint=(1.0, 0.9, 0.7)); tile = flat_mat("ptile", (0.95, 0.95, 0.93), 0.15)
    box("pwback", (6, 0.1, 2.9), (0, 3.0, 1.45), up)
    box("pwright", (0.1, 6, 2.9), (3.0, 0.5, 1.45), up); box("pwfront", (6, 0.1, 2.9), (0, -2.5, 1.45), up)
    # left wall with the door opening (y in [-0.45, 0.45])
    for nm, y0, y1 in (("pwl1", -2.5, -0.5), ("pwl2", 0.5, 3.0)):
        box(nm, (0.1, y1 - y0, 2.9), (DX, (y0 + y1) / 2, 1.45), up)
    box("pwl3", (0.1, 1.0, 0.8), (DX, 0, 2.5), up)
    for k in range(9): box(f"ptl{k}", (0.005, 5.9, 0.006), (2.94, 0.5, 0.12 * (k + 1)), flat_mat("pgr", (0.7, 0.7, 0.68), 0.5))
    box("pwrt", (0.1, 6, 1.05), (2.95, 0.5, 0.52), tile)
    # counter + vitrine along the back wall
    wood = flat_mat("pcw", (0.45, 0.28, 0.15), 0.55)
    box("pcount", (4.0, 0.7, 1.0), (0.6, 2.2, 0.5), wood)
    box("pvit", (3.8, 0.6, 0.35), (0.6, 2.2, 1.18), flat_mat("pvitm", (0.8, 0.9, 0.95), 0.05, emit=(0.95, 0.95, 0.9), strength=0.6))
    pao = flat_mat("pao", (0.85, 0.55, 0.22), 0.6)
    for i in range(18):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(-1.1 + 0.2 * (i % 9) + 0.05 * (i // 9), 2.15 + 0.12 * (i // 9), 1.08))
        o = bpy.context.object; o.scale = (1.5, 0.9, 0.7); o.data.materials.append(pao)
    box("pshelf", (3.6, 0.35, 0.04), (0.6, 2.8, 1.75), wood)
    for i in range(10):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.08, location=(-1.0 + 0.36 * i, 2.8, 1.84)); o = bpy.context.object; o.scale = (1.4, 1, 0.8); o.data.materials.append(pao)
    card("psign", f"{T14}/sign.png", 2.2, (0.6, 2.94, 2.4), (math.pi / 2, 0, 0))
    card("pprecos", f"{T14}/precos.png", 0.9, (2.94, 1.4, 1.75), (math.pi / 2, 0, math.pi / 2 + math.pi))
    for lx, ly in ((0.6, 1.2), (-1.2, 0.2), (1.6, 0.2)): lamp_hang(lx, ly)
    light("AREA", (0.5, -1.5, 2.6), 160 if not dawn else 110, (1, 0.95, 0.85), target=(0, 1.0, 1.0), size=2.5)
    DOOR["piv"] = make_door((DX, -0.45, 0), math.radians(90))
    if not dawn: light("AREA", (-4.5, 0, 2.2), 200, (0.95, 0.97, 1.0), target=(DX, 0, 1.2), size=2)
    Q = {}
    if queue:
        for nm, x, rgb in (("bruna", 1.6, RED), ("seu_jorge", 0.9, (0.25, 0.35, 0.6)), ("dona_cida", 0.2, (0.75, 0.2, 0.25)), ("jefferson", -0.5, None)):
            Q[nm] = person(nm, "Idle", 30 + int(x * 7), (x, 1.45, 0), math.radians(-90), shirt_rgb=rgb, down=False, fc=qfc or DEADPAN)
    return Q


VOUT = (-3.55, 0.0)   # Valdir outside, at the glass


# ---------------- shots ----------------
def shot_i01():
    """FRAME 0 HOOK: through the door from inside, Valdir big and front-on, pushing the PUXE door, mega grin; door rattles."""
    padaria(queue=False)
    v = person("valdir", "Idle", 30, (VOUT[0], VOUT[1], 0), math.radians(90), down=False, fc=MEGA); keep(v, push_pose)
    keep(v, rattle(DOOR["piv"], math.radians(90)))
    h = head(v)
    camera((-2.0, 0.05, 1.55), h + Vector((0, 0, -0.15)), lens=26, dof=1.5, fstop=4)
    globals()["PUSH"] = 0.12
    render(OUT)


def shot_i02():
    """'na frente da fila da padaria': wide inside, the queue all turn and stare at the door; Valdir pushing outside."""
    Q = padaria()
    v = person("valdir", "Idle", 30, (VOUT[0], VOUT[1], 0), math.radians(90), down=False, fc=GRIN); keep(v, push_pose)
    keep(v, rattle(DOOR["piv"], math.radians(90)))
    camera((2.4, -1.9, 1.7), (-0.8, 0.8, 1.2), lens=20, dof=3.2, fstop=5)
    render(OUT)


def shot_i03():
    """'a maioria ri sem graça, puxa e entra quietinha': door open, Valdir walks in head down past the queue."""
    Q = padaria()
    DOOR["piv"].rotation_euler.z = math.radians(90 + 70)
    v = walker("valdir", 14, (-2.6, 0.0, 0), math.radians(-90), fc=DEADPAN); WALKERS[-1] = (v, "Walking", 14, 0.45)
    keep(v, lambda c: aim_local(c, "mixamorig:Head", (0, -0.7, 1)))
    camera((0.6, -1.6, 1.5), (-1.6, 0.2, 1.1), lens=24, dof=2.6, fstop=4)
    render(OUT)


def shot_i04():
    """'Isso é um erro.': Valdir medium close inside the bakery, pointing at camera, deadpan."""
    padaria(queue=False)
    v = person("valdir", "Idle", 30, (0.2, 0.6, 0), 0, down=False, fc=DEADPAN)
    cam = Vector((0.2, -0.55, 1.5))
    keep(v, lambda c: point_at(c, cam))
    h = head(v)
    camera(cam, h + Vector((0, 0, -0.15)), lens=30, dof=1.1, fstop=2.8)
    render(OUT)


def shot_i05():
    """'Veja bem, a porta tá errada, não você.': close on the PUXE sticker, Valdir's finger tapping it from outside."""
    padaria(queue=False)
    v = person("valdir", "Idle", 30, (VOUT[0], VOUT[1], 0), math.radians(90), down=False, fc=DEADPAN)
    st = Vector((DX + 0.04, 0.0, 1.35))
    keep(v, lambda c: point_at(c, st + Vector((-0.02 - 0.03 * max(0, math.sin(2 * math.pi * 2 * FRAME / 30)), 0.1, 0.05))))
    camera((-2.25, -0.35, 1.45), st + Vector((0, 0.03, 0.02)), lens=30, dof=0.8, fstop=3.5)
    render(OUT)


def shot_i06():
    """'São três passos.': Valdir inside at the counter, front-on, grin, the queue behind him."""
    padaria(qfc=DEADPAN)
    v = person("valdir", "Idle", 30, (0.4, 0.55, 0), 0, down=False, fc=GRIN)
    h = head(v)
    camera(h + Vector((0.05, -1.4, -0.1)), h + Vector((0, 0, -0.3)), lens=26, dof=1.4, fstop=3.5)
    render(OUT)


def shot_i07():
    """'Primeiro, empurre de novo. Mais forte.': outside on the pavement, Valdir from behind/side, both hands on the glass, shoving hard."""
    padaria(qfc=DEADPAN)
    v = person("valdir", "Idle", 30, (VOUT[0] + 0.05, VOUT[1], 0), math.radians(90), down=False, fc=MEGA); keep(v, push_pose)
    keep(v, rattle(DOOR["piv"], math.radians(90), amp=5.0, hz=7.0))
    camera((-4.6, -1.3, 1.5), (DX, 0.1, 1.2), lens=24, dof=1.9, fstop=4)
    render(OUT)


def shot_i08():
    """'Olhando pra fila.': inside, the queue in the foreground staring; through the glass Valdir pushing, head turned to them."""
    Q = padaria()
    v = person("valdir", "Idle", 30, (VOUT[0], VOUT[1], 0), math.radians(90), down=False, fc=GRIN)
    def pose(c):
        push_pose(c); aim_local(c, "mixamorig:Head", (-0.6, 0.15, 1))
    keep(v, pose); keep(v, rattle(DOOR["piv"], math.radians(90)))
    camera((-0.7, 0.95, 1.6), (DX, 0.0, 1.45), lens=30, dof=2.4, fstop=4)
    render(OUT)


def shot_i09():
    """'Segundo, volte todo dia. Seis da manhã.': dawn, clock on 6:00 on the wall, Valdir pushing again outside."""
    padaria(dawn=True, queue=False); globals()["EXPO"] = -1.6
    card("clock6", f"{T14}/clock6.png", 0.45, (2.94, -0.6, 2.2), (math.pi / 2, 0, -math.pi / 2))
    v = person("valdir", "Idle", 30, (VOUT[0], VOUT[1], 0), math.radians(90), down=False, fc=DEADPAN); keep(v, push_pose)
    keep(v, rattle(DOOR["piv"], math.radians(90)))
    camera((-0.6, -1.6, 1.7), (-2.2, 0.3, 1.5), lens=20, dof=3.0, fstop=6)
    render(OUT)


def pao_chapa(x, y, z):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=0.012, location=(x, y, z)); bpy.context.object.data.materials.append(flat_mat("pcpl", (0.94, 0.94, 0.92), 0.25))
    for dx in (-0.05, 0.05):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(x + dx, y, z + 0.02)); o = bpy.context.object; o.scale = (0.8, 1.4, 0.35)
        o.data.materials.append(flat_mat("pchapa", (0.92, 0.62, 0.25), 0.4))
        box(f"mant{dx}", (0.05, 0.05, 0.004), (x + dx, y, z + 0.043), flat_mat("mant", (1.0, 0.92, 0.45), 0.3))


def shot_i10():
    """'Pão na chapa. Empurre.': pão na chapa on the counter in the foreground; door rattles in the background with Valdir outside."""
    padaria(queue=False)
    box("pbalc", (1.2, 0.5, 0.05), (-1.6, 0.9, 1.0), flat_mat("pbal", (0.45, 0.28, 0.15), 0.5)); box("pbalb", (1.1, 0.4, 1.0), (-1.6, 0.95, 0.5), flat_mat("pbal2", (0.4, 0.24, 0.13), 0.55))
    pao_chapa(-1.55, 0.85, 1.03)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=0.1, location=(-1.3, 0.95, 1.08)); bpy.context.object.data.materials.append(flat_mat("media", (0.85, 0.7, 0.5), 0.2))
    v = person("valdir", "Idle", 30, (VOUT[0], VOUT[1], 0), math.radians(90), down=False, fc=DEADPAN); keep(v, push_pose)
    keep(v, rattle(DOOR["piv"], math.radians(90), amp=5, hz=7))
    camera((-1.25, 0.95, 1.22), (-1.6, 0.8, 1.03), lens=30, dof=0.45, fstop=2.0)
    render(OUT)


def festa():
    """Office party in the copa: banner, balloons, cake; the copa's own door leaf removed so we can install ours."""
    copa()
    for o in list(bpy.data.objects):
        if o.name.startswith(("dleaf", "dpiv", "cork", "poster")): bpy.data.objects.remove(o, do_unlink=True)
    card("banner", f"{T14}/banner.png", 2.2, (-1.2, BACK_Y - 0.01, 2.35), (math.pi / 2, 0, 0))
    cols = [(0.9, 0.15, 0.25), (0.15, 0.45, 0.9), (0.98, 0.75, 0.1), (0.15, 0.7, 0.35)]
    for k, (x, y, z) in enumerate(((-2.3, 2.1, 2.3), (-2.1, 1.9, 2.0), (2.3, 2.0, 2.2), (2.1, 2.2, 1.9), (-0.2, 2.2, 2.5))):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16, location=(x, y, z)); o = bpy.context.object; o.scale.z = 1.2
        o.data.materials.append(flat_mat(f"bal{k}", cols[k % 4], 0.2))
    rtable(-1.2, 0.6, w=1.2, cloth=True)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.16, depth=0.14, location=(-1.2, 0.6, RT + 0.07)); bpy.context.object.data.materials.append(flat_mat("bolo", (0.98, 0.9, 0.85), 0.4))


def shot_i11():
    """'Terceiro, festa da firma. Leve a porta.': Valdir walks into the office party carrying the PUXE door, grin; colleagues turn."""
    festa()
    j = person("jefferson", "Idle", 30, (-1.9, 0.0, 0), math.radians(-60), down=False, fc=DEADPAN)
    b = person("bruna", "Idle", 40, (-0.5, 0.0, 0), math.radians(60), shirt_rgb=RED, down=False, fc=DEADPAN)
    v = walker("valdir", 14, (0.6, 1.0, 0), 0, fc=MEGA); WALKERS[-1] = (v, "Walking", 14, 0.4)
    d = make_door((0, 0, 0), 0, "cdoor")
    def carry(c):
        for side, sx in (("Left", 1), ("Right", -1)):
            if side == "Left": aim_local(c, "mixamorig:LeftArm", (0.9, -0.1, -0.4)); aim_local(c, "mixamorig:LeftForeArm", (0.3, -0.3, 1))
        bpy.context.view_layer.update()
        q = c["root"].matrix_world.to_quaternion()
        d.location = c["root"].matrix_world.translation + q @ Vector((0.32, -0.45, 0.1))
        d.rotation_euler.z = c["root"].matrix_world.to_euler().z + math.pi / 2
    keep(v, carry)
    camera((0.2, -2.5, 1.6), (0.6, 0.2, 1.2), lens=22, dof=2.6, fstop=4)
    render(OUT)


def shot_i12():
    """'Instale na entrada e diga: puxe.': the PUXE door installed in the copa doorway; Valdir beside it pointing at the sticker, deadpan to camera."""
    festa()
    make_door((DOOR_X - DOOR_W / 2, BACK_Y - 0.05, 0), 0, "cdoor")
    v = person("valdir", "Idle", 30, (0.2, 1.7, 0), 0, down=False, fc=DEADPAN)
    keep(v, lambda c: point_at(c, Vector((DOOR_X - 0.05, BACK_Y - 0.1, 1.35))))
    camera((0.6, -0.6, 1.55), (0.7, 2.0, 1.3), lens=24, dof=2.4, fstop=4)
    render(OUT)


def shot_i13():
    """'Todo mundo vai empurrar, porque…': Jefferson and Bruna shove the installed door from the corridor side, it rattles; Valdir grins front."""
    festa()
    p = make_door((DOOR_X - DOOR_W / 2, BACK_Y - 0.05, 0), 0, "cdoor")
    keep_fn = rattle(p, 0.0, amp=4, hz=6)
    j = person("jefferson", "Idle", 30, (DOOR_X - 0.2, BACK_Y + 0.45, 0), 0, down=False, fc=DEADPAN); keep(j, push_pose); keep(j, keep_fn)
    b = person("bruna", "Idle", 40, (DOOR_X + 0.25, BACK_Y + 0.5, 0), 0, shirt_rgb=RED, down=False, fc=DEADPAN); keep(b, push_pose)
    v = person("valdir", "Idle", 30, (-0.35, 1.2, 0), 0, down=False, fc=MEGA)
    h = head(v)
    camera(h + Vector((0.35, -1.6, -0.05)), (0.5, 1.9, 1.25), lens=22, dof=1.6, fstop=4)
    render(OUT)
