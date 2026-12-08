# EP12 "tchau": our own topic (say tchau, both walk the same way), set in the shopping mall, ends in a samba.
# exec'd by shot.py after ep11.py. Shots shot_g01..g12. Reuses mall() / clip() from ep10.
BRUNA_RGB = (0.8, 0.12, 0.15)
CAP_RGB = (0.1, 0.45, 0.25)


def bruna(anim="Idle", fr=40, loc=(0, 0, 0), rot=0.0, fc=None, walk=False):
    if walk:
        return walker("bruna", fr, loc, rot, fc=fc or DEADPAN, rgb=BRUNA_RGB)
    return person("bruna", anim, fr, loc, rot, shirt_rgb=BRUNA_RGB, fc=fc or DEADPAN)


def cap(ch, rgb=CAP_RGB):
    """Baseball cap riding on the head (KEEP)."""
    root = bpy.data.objects.new("cap", None); bpy.context.collection.objects.link(root)
    m = flat_mat("capm", rgb, 0.6)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.112, location=(0, 0, 0)); o = bpy.context.object; o.scale = (1, 1.08, 0.62); o.data.materials.append(m); o.parent = root
    bpy.ops.mesh.primitive_cylinder_add(radius=0.1, depth=0.012, location=(0, -0.1, -0.025)); o = bpy.context.object; o.scale = (0.85, 1.0, 1); o.data.materials.append(m); o.parent = root
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.014, location=(0, 0, 0.07)); o = bpy.context.object; o.data.materials.append(m); o.parent = root

    def fn(c):
        bpy.context.view_layer.update()
        hb = c["arm"].pose.bones["mixamorig:Head"]; Mw = c["arm"].matrix_world @ hb.matrix
        q = Mw.to_quaternion()
        # head bone Y = up through the skull, -Z = face forward (Mixamo); place the cap on top, brim to the face
        root.location = Mw.translation + q @ Vector((0, 0.175, 0.0))
        root.rotation_euler = (q @ Quaternion((1, 0, 0), -math.pi / 2)).to_euler()
    keep(ch, fn)
    return root


def pockets(c):
    """Patting his trouser pockets, head down."""
    k = math.sin(2 * math.pi * 2.2 * FRAME / 30)
    for side, sx in (("Left", 1), ("Right", -1)):
        aim_local(c, f"mixamorig:{side}Arm", (sx * 0.3, 0.05, -1))
        aim_local(c, f"mixamorig:{side}ForeArm", (sx * 0.05, -0.45 - 0.25 * k * sx, -1))
        aim_local(c, f"mixamorig:{side}Hand", (sx * 0.1, -0.2, -1))
    aim_local(c, "mixamorig:Head", (0, -0.6, 1))


# ---------------- shots (cuts: 0 1.28 3.2 6.8 8.2 10.85 12.3 16.05 19.1 20.2 22.35 23.9 | 26.65) ----------------
def shot_g01():
    """FRAME 0 HOOK: Valdir big and front-on in the mall, grin, waving tchau at Bruna (her back in the foreground)."""
    mall(people=True)
    v = person("valdir", "Idle", 30, (0.15, 1.3, 0), math.radians(-8), fc=MEGA); keep(v, wave_local)
    b = bruna(loc=(-0.42, 0.45, 0), rot=math.radians(172)); keep(b, wave_local)
    h = head(v)
    camera((-0.1, 0.05, 1.5), h + Vector((-0.1, 0, -0.25)), lens=24, dof=(h - Vector((-0.1, 0.05, 1.5))).length, fstop=4)
    globals()["PUSH"] = 0.15
    render(OUT)


def shot_g02():
    """'e os dois vão pro mesmo lado': both walk off side by side toward camera, a metre apart, staring ahead."""
    mall(people=True)
    v = walker("valdir", 8, (0.5, 1.9, 0), 0, fc=STARE)
    b = bruna(fr=8, loc=(-0.5, 1.9, 0), walk=True)
    camera((0, -0.5, 1.45), (0, 1.9, 1.2), lens=24, dof=2.4, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def shot_g03():
    """'a maioria das pessoas finge que esqueceu alguma coisa e volta': Valdir pats his pockets, then turns round. Bruna watches."""
    mall(people=True)
    v = person("valdir", "Idle", 30, (0.3, 1.2, 0), 0, fc=DEADPAN)
    b = bruna(loc=(-0.45, 1.35, 0), rot=math.radians(-25))
    aim_local(b, "mixamorig:Head", (0.35, -0.2, 1))
    def pose(c):
        if FRAME < 60: pockets(c)
    keep(v, pose)
    def upd(f, u):
        k = min(1.0, max(0.0, (f - 60) / 22.0)); k = k * k * (3 - 2 * k)
        v["root"].rotation_euler.z = math.pi * 0.95 * k
    globals()["UPDATE"] = upd
    camera((0.15, -0.45, 1.45), (0.1, 1.25, 1.2), lens=24, dof=1.7, fstop=4)
    render(OUT)


def shot_g04():
    """'Isso é um erro.': Valdir medium close, pointing straight at camera, deadpan."""
    mall(people=True)
    v = person("valdir", "Idle", 30, (0, 1.0, 0), 0, fc=DEADPAN)
    cam = Vector((0.05, -0.15, 1.55))
    keep(v, lambda c: point_at(c, cam + Vector((-0.1, 0, -0.1))))
    camera(cam, (0, 1.0, 1.45), lens=26, dof=1.2, fstop=4)
    render(OUT)


def shot_g05():
    """'Veja bem, o tchau já foi gasto.': side two-shot walking across the mall; Bruna glances at him, he stares ahead."""
    mall(people=False)
    v = walker("valdir", 12, (-1.35, 1.45, 0), math.radians(90), fc=STARE)
    b = bruna(fr=12, loc=(-0.75, 0.75, 0), rot=math.radians(90), walk=True)
    keep(b, lambda c: rot_bone(c, "mixamorig:Head", (0, 1, 0), 35))
    camera((-0.95, -1.0, 1.4), (-0.95, 1.1, 1.3), lens=26, dof=2.1, fstop=4); cam_track((0.9, 0, 0))
    render(OUT)


def shot_g06():
    """'São três passos.': Valdir struts at camera, arm locked across his chest, grin."""
    mall(people=True)
    v = walker("valdir", 6, (0.1, 1.6, 0), 0, fc=GRIN); keep(v, strut_lock)
    camera((0.15, -0.6, 0.95), (0.1, 1.9, 1.5), lens=24, dof=2.6, fstop=5.6); cam_track((0, -0.9, 0))
    render(OUT)


def shot_g07():
    """'Primeiro, acerte o passo. Mesmo pé. Mesmo braço.': low wide, both walking at camera in perfect sync."""
    mall(people=False)
    v = walker("valdir", 20, (0.4, 1.9, 0), 0, fc=STARE)
    b = bruna(fr=20, loc=(-0.4, 1.9, 0), walk=True)
    camera((0, -0.5, 0.4), (0, 1.9, 1.0), lens=20, dof=2.4, fstop=5.6); cam_track((0, -0.9, 0))
    globals()["PUSH"] = 0.0
    render(OUT)


def shot_g08():
    """'Segundo, mesma loja. Mesmo boné.': both front-on by a shop window, matching green caps, deadpan."""
    mall(people=True)
    v = person("valdir", "Idle", 30, (1.55, 1.3, 0), math.radians(20), fc=DEADPAN); cap(v)
    b = bruna(loc=(1.0, 1.15, 0), rot=math.radians(20)); cap(b)
    camera((0.75, -0.55, 1.5), (1.3, 1.25, 1.45), lens=28, dof=1.95, fstop=4)
    globals()["PUSH"] = 0.12
    render(OUT)


def fitting_rooms():
    """Two fitting-room booths side by side, red curtains, a gap in the middle."""
    wall = flat_mat("fwall", (0.95, 0.92, 0.86), 0.6); dark = flat_mat("fwood", (0.35, 0.22, 0.14), 0.5)
    plane("ffloor", (6, 6), (0, 0, 0.0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.8, 0.7, 0.6)))
    box("fback", (2.4, 0.1, 2.4), (0, 1.3, 1.2), wall)
    for x in (-1.0, 0.0, 1.0): box(f"fpost{x}", (0.06 if x == 0 else 0.1, 1.1, 2.2), (x, 0.8, 1.1), dark)
    box("ftop", (2.1, 0.08, 0.08), (0, 0.32, 2.15), dark)
    cur = flat_mat("fcurt", (0.65, 0.06, 0.12), 0.9)
    for side in (-1, 1):
        x0, x1 = side * 0.97, side * 0.2
        n = 9
        for k in range(n):
            x = x0 + (x1 - x0) * (k + 0.5) / n
            box(f"fold{side}{k}", (abs(x1 - x0) / n + 0.01, 0.05, 1.9), (x, 0.32 + 0.025 * ((k % 2) * 2 - 1), 1.18), cur)
    box("fmirror", (0.6, 0.02, 1.2), (-1.6, 1.24, 1.3), flat_mat("fmir", (0.8, 0.85, 0.9), 0.05))
    light("AREA", (0, -1.0, 2.6), 220, (1, 0.96, 0.9), target=(0, 0.8, 1.2), size=2.5)
    light("AREA", (0, 0.8, 2.35), 60, (1, 0.95, 0.85), target=(0, 0.8, 0), size=1.5)
    world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.25)
    globals()["EXPO"] = -1.0; globals()["VT"] = "AgX"


def shot_g09():
    """'Mesmo provador.': two fitting-room curtains; both heads (caps on) poke out into the middle gap at once."""
    fitting_rooms()
    v = person("valdir", "Idle", 30, (0.36, 0.7, 0), 0, fc=DEADPAN); cap(v)
    b = bruna(loc=(-0.36, 0.7, 0), rot=0); cap(b)
    def lean(sx):
        return lambda c: [aim_local(c, f"mixamorig:{bn}", (sx * d, 0, 1)) for bn, d in (("Spine", 0.25), ("Spine1", 0.5), ("Spine2", 0.6), ("Neck", 0.45))]
    keep(v, lean(-1)); keep(b, lean(1))
    camera((0, -0.55, 1.5), (0, 0.6, 1.45), lens=30, dof=1.15, fstop=4)
    globals()["PUSH"] = 0.1
    render(OUT)


def escalator(H=2.0, R=3.5):
    """Upper floor at z=H for y<0; escalator rising toward -Y from the ground floor."""
    box("mezz", (12, 6, 0.25), (0, -3.0, H - 0.125), flat_mat("mezz", (0.86, 0.82, 0.74), 0.12))
    box("mezzedge", (12, 0.05, 1.0), (0, 0.0, H + 0.5), flat_mat("mglass", (0.75, 0.85, 0.9), 0.05))
    ang = math.atan2(H, R); L = math.hypot(H, R)
    steel = flat_mat("esteel", (0.55, 0.57, 0.6), 0.3); dk = flat_mat("estep", (0.18, 0.18, 0.2), 0.5)
    n = 30
    for k in range(n):
        t = (k + 0.5) / n; y = R * (1 - t); z = H * t
        box(f"step{k}", (1.1, R / n + 0.01, 0.05), (0, y, z), dk)
        box(f"stepn{k}", (1.1, 0.012, H / n), (0, y - R / n / 2, z - H / n / 2), steel)
    for sx in (-0.62, 0.62):
        for nm, dims, dz, m in (("eside", (0.04, L, 0.9), 0.45, flat_mat("eglass", (0.75, 0.85, 0.9), 0.05)),
                                ("erail", (0.08, L, 0.07), 0.92, flat_mat("erailm", (0.05, 0.05, 0.05), 0.4)),
                                ("eskirt", (0.12, L, 0.4), -0.15, steel)):
            o = box(nm, dims, (sx, R / 2, H / 2 + dz), m); o.rotation_euler = (-ang, 0, 0)
    return H, R


def shot_g10():
    """'Terceiro, a escada rolante.': from the top, both ride up side by side toward camera, staring ahead."""
    mall(people=True); H, R = escalator()
    y0 = 2.0; z0 = H * (1 - y0 / R)
    v = person("valdir", "Idle", 30, (0.26, y0, z0), 0, fc=STARE); cap(v)
    b = bruna(loc=(-0.26, y0 + 0.12, z0 - 0.07), rot=0); cap(b)
    v0, b0 = v["root"].location.copy(), b["root"].location.copy()
    def upd(f, u):
        d = 0.28 * f / 30
        v["root"].location = v0 + Vector((0, -d, d * H / R)); b["root"].location = b0 + Vector((0, -d, d * H / R))
    globals()["UPDATE"] = upd
    camera((0.35, 0.25, H + 1.25), (0, 1.3, z0 + 1.25), lens=24, dof=1.75, fstop=5.6)
    globals()["PUSH"] = 0.0
    render(OUT)


def shot_g11():
    """'Lá em cima, samba.': upper floor; the two of them sambando, grin."""
    mall(people=False)
    v = clip("valdir", "SambaPocoto", 60, (0.4, 1.2, 0), math.radians(-10), fc=MEGA); cap(v)
    b = clip("bruna", "SambaDefile", 30, (-0.45, 1.3, 0), math.radians(10), fc=GRIN); shirt(b, BRUNA_RGB); cap(b)
    camera((0, -0.9, 1.3), (0, 1.25, 1.05), lens=24, dof=2.15, fstop=4)
    globals()["PUSH"] = 0.2
    render(OUT)


def shot_g12():
    """'Agora ninguém precisa dar tchau, porque…': wide from above; shoppers join the samba around them -> hard cut."""
    mall(people=False)
    v = clip("valdir", "SambaPocoto", 120, (0.35, 1.5, 0), 0, fc=MEGA); cap(v)
    b = clip("bruna", "SambaDefile", 90, (-0.4, 1.6, 0), 0, fc=GRIN); shirt(b, BRUNA_RGB); cap(b)
    for nm, an, fr, loc, r in (("jefferson", "SambaDefile", 10, (1.3, 2.6, 0), -0.3), ("dona_cida", "SambaPocoto", 200, (-1.3, 2.7, 0), 0.3),
                               ("seu_jorge", "SambaPocoto", 330, (0.0, 3.4, 0), 0.0)):
        c = clip(nm, an, fr, loc, r, fc=GRIN)
        if nm == "jefferson": shirt(c, YELLOW)
    camera((0, -2.4, 2.6), (0, 2.0, 0.9), lens=22, dof=3.8, fstop=5.6)
    globals()["PUSH"] = -0.15
    render(OUT)
