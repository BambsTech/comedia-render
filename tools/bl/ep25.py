# EP25 "torcida": celebrated the rival's goal in the wrong stand. Turn it into a stretch. Shots shot_a01..a13.
T25 = ROOT + "/ep25_torcida/tex"
ROW_D, ROW_H = 0.9, 0.45
VSPOT = (0.0, 0.0)                       # Valdir, front row, centre
REALS = {"jefferson": (-0.75, 0), "bruna": (0.75, 0), "seu_jorge": (-0.4, 1), "dona_cida": (0.45, 1)}
SKINS = [(0.85, 0.62, 0.48), (0.55, 0.36, 0.24), (0.35, 0.22, 0.14), (0.95, 0.75, 0.6)]


def kit_mat(name, path, sx=1.0, sy=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; p = nt.nodes["Principled BSDF"]
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(path, check_existing=True)
    uv = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (sx, sy, 1)
    nt.links.new(uv.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], tx.inputs["Vector"])
    nt.links.new(tx.outputs["Color"], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = 0.85
    return m


def shirt_tex(ch, path, sx=6.0, sy=6.0):
    """Like shirt(), but the shirt part of the garment gets a pattern (stripes / hoops) by UV."""
    shirt(ch, (1, 1, 1))
    for o in ch["meshes"]:
        if "casualsuit" in o.name:
            nt = o.data.materials[0].node_tree
            mix = [n for n in nt.nodes if n.type == "MIX"][-1]
            tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(path, check_existing=True)
            uv = nt.nodes.new("ShaderNodeUVMap"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (sx, sy, 1)
            nt.links.new(uv.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], tx.inputs["Vector"])
            nt.links.new(tx.outputs["Color"], mix.inputs[7])


def face_dir(x, y, tx, ty):
    """rot_z for a +Y-facing filler at (x,y) to look at (tx,ty)."""
    return math.atan2(-(tx - x), ty - y)


def stadium(night=False, rows=11, half=13.0, fans=True, rival=False):
    """Concrete terrace rising away from the pitch (-Y), filled with black/white-striped fans facing the pitch (+Y)."""
    if night:
        sky_backdrop(world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.2), top=(0.02, 0.03, 0.16), horizon=(0.12, 0.16, 0.4), strength=1.0)
    else:
        sky_backdrop(world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 0.45))
        light("SUN", (6, 12, 10), 3.2, (1.0, 0.95, 0.86), target=(0, 0, 0), size=2)
    con = flat_mat("concrete25", (0.55, 0.55, 0.56), 0.9); seatm = flat_mat("seat25", (0.08, 0.08, 0.09), 0.5)
    for r in range(rows + 1):
        box(f"step{r}", (2 * half + 2, ROW_D, r * ROW_H + 0.05), (0, -r * ROW_D, (r * ROW_H + 0.05) / 2 - 0.05), con)
        box(f"seat{r}", (2 * half + 2, 0.32, 0.42), (0, -r * ROW_D - 0.3, r * ROW_H + 0.21), seatm)
    box("backwall", (2 * half + 2, 0.4, 3), (0, -(rows + 1) * ROW_D, rows * ROW_H + 1.5), con)
    box("wall25", (2 * half + 2, 0.15, 1.0), (0, 0.65, -0.5), flat_mat("wallb", (0.06, 0.06, 0.06), 0.6))
    box("pitch", (60, 60, 0.1), (0, 31, -1.05), flat_mat("grass25", (0.12, 0.42, 0.14), 0.95))
    for k in range(0, 60, 6): box(f"mow{k}", (60, 3, 0.11), (0, 2 + k, -1.04), flat_mat("grass25b", (0.15, 0.5, 0.17), 0.95))
    box("tline", (60, 0.12, 0.115), (0, 4, -1.03), flat_mat("line25", (0.95, 0.95, 0.95), 0.6))
    # far stand across the pitch + floodlights
    box("farstand", (70, 6, 12), (0, 64, 4), kit_mat("far25", f"{T25}/stripes_bw.png", 60, 4))
    for x in (-30, 30):
        box(f"pole{x}", (0.6, 0.6, 30), (x, 58, 14), flat_mat("pole", (0.4, 0.4, 0.42), 0.5))
        box(f"lamp{x}", (8, 1, 3), (x, 57.6, 29), flat_mat("lamp25", (1, 1, 0.95), 0.2, emit=(1, 1, 0.9), strength=8 if night else 1))
    if night:
        light("SUN", (-6, 30, 20), 2.2, (0.85, 0.9, 1.0), target=(0, 0, 1), size=1)
        light("AREA", (0, 8, 7), 900, (0.9, 0.95, 1.0), target=(0, -2, 1.5), size=10)
    F = []
    if fans:
        stripes = kit_mat("fanshirt", f"{T25}/stripes_bw.png", 3, 1)
        legm = flat_mat("jeans25", (0.08, 0.1, 0.16), 0.8); skins = [flat_mat(f"skin25{i}", s, 0.6) for i, s in enumerate(SKINS)]
        hairm = flat_mat("hair25", (0.03, 0.025, 0.02), 0.7)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.19, depth=0.62, vertices=16); torso = bpy.context.object; torso.data.materials.append(stripes); bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.115, segments=16, ring_count=10); hd = bpy.context.object; bpy.ops.object.shade_smooth()
        legs = box("legs0", (0.3, 0.2, 0.78), (0, 0, 0), legm)
        rnd = __import__("random").Random(25)
        busy = {(round(x, 1), r) for x, r in REALS.values()} | {(VSPOT[0], 0)}
        for r in range(rows):
            for i in range(int(2 * half / 0.62)):
                x = -half + i * 0.62 + (0.3 if r % 2 else 0) + rnd.uniform(-0.08, 0.08)
                if any(abs(x - bx) < 0.5 and r == br for bx, br in busy): continue
                if rnd.random() < 0.08: continue
                y, z = -r * ROW_D + 0.05, r * ROW_H
                e = bpy.data.objects.new(f"fan{r}_{i}", None); scn.collection.objects.link(e); e.location = (x, y, z)
                s = rnd.uniform(0.93, 1.08); e.scale = (s, s, s)
                for src, loc in ((legs, (0, 0, 0.39)), (torso, (0, 0, 1.08)), (hd, (0, 0.0, 1.55))):
                    o = src.copy(); scn.collection.objects.link(o); o.parent = e; o.location = loc
                    if src is hd: o.data = hd.data.copy(); o.data.materials.append(rnd.choice(skins))
                if rnd.random() < 0.7:
                    o = hd.copy(); o.data = hd.data.copy(); o.data.materials.append(hairm); scn.collection.objects.link(o); o.parent = e
                    o.location = (0, -0.02, 1.6); o.scale = (1.04, 1.04, 0.7)
                F.append((e, x, y, rnd.uniform(-2, 2)))
        for o in (torso, hd, legs): o.hide_render = True; o.location = (0, 0, -50)
    light("AREA", (0, 4, 3.0), 260 if not night else 380, (1, 0.96, 0.9), target=(0, 0, 1.4), size=3)
    return F


def fans_turn(F, f0, f1, amt=1.0):
    """All filler fans swing round to stare at Valdir, in sync."""
    def up(f, u=None):
        k = ramp(f0, f1); k = k * k * (3 - 2 * k)
        for e, x, y, j in F:
            e.rotation_euler.z = face_dir(x, y, VSPOT[0], VSPOT[1]) * k * amt + math.radians(j)
    return up


def reals(turn=None, sx=6, sy=6, fc=None):
    R = {}
    for n, (x, r) in REALS.items():
        c = clip(n, "Idle", 20 + int(x * 9), (x, -r * ROW_D, r * ROW_H), math.pi, rate=0.4, fc=fc or DEADPAN)
        shirt_tex(c, f"{T25}/stripes_bw.png", sx, sy); keep(c, arms_down_local)
        if turn is not None:
            def fn(ch, xx=x, yy=-r * ROW_D, t=turn):
                k = ramp(*t); k = k * k * (3 - 2 * k)
                ch["root"].rotation_euler.z = math.pi + face_dir(xx, yy, VSPOT[0], VSPOT[1]) * 0.75 * k
                head_yaw(ch, 0); face(ch, mix(DEADPAN, SHOCK, ramp(t[1] - 2, t[1] + 6)))
            keep(c, fn)
        R[n] = c
    return R


def valdir25(anim="Idle", f0=30, rate=0.5, fc=None, freeze=None, kit="hoops_rb"):
    v = clip("valdir", anim, f0, (VSPOT[0], VSPOT[1], 0), math.pi, rate=rate, fc=fc or DEADPAN)
    shirt_tex(v, f"{T25}/{kit}.png")
    if freeze is not None:
        i = len(PLAYERS) - 1
        def fz(f, u=None):
            ch, an, a0, rt = PLAYERS[i]
            if f >= freeze and rt: PLAYERS[i] = (ch, an, a0 + freeze * rt, 0)
        return v, fz
    return v, None


def chain(*fns):
    fs = [f for f in fns if f]
    def up(f, u=None):
        for g in fs: g(f, u)
    return up


# ---------------- shots (cuts 0 3.8 7.2 8.35 11.1 12.3 15.6 16.85 19.05 20.0 21.0 22.3 25.85 28.1) ----------------
def shot_a01():
    """FRAME 0: Valdir mid-cheer, arms flying, in red/black hoops; the whole striped stand spins round at him in sync. He freezes."""
    F = stadium(); reals(turn=(30, 42))
    v, fz = valdir25("Excited", 5, 1.0, fc=GRIN, freeze=50)
    keep(v, lambda c: face(c, mix(GRIN, STARE, ramp(50, 58))))
    globals()["UPDATE"] = chain(fans_turn(F, 30, 42), fz)
    camera((0.2, 3.1, 1.8), (0, -0.5, 1.4), lens=28, dof=3.2, fstop=4.5)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_a02():
    """'senta rápido e finge que não foi nada': Valdir drops onto the seat, whistles at the sky; everyone still staring."""
    F = stadium(); reals(turn=(-10, -9))
    v, _ = valdir25("Idle", 30, 0.3, fc=dict(DEADPAN, mouthPucker=0.9, mouthFunnel=0.4, eyeLookUpLeft=0.7, eyeLookUpRight=0.7))
    keep(v, lambda c: head_yaw(c, 0, -18))
    globals()["UPDATE"] = fans_turn(F, -10, -9)
    camera((0.6, 3.4, 1.25), (0, -0.6, 1.1), lens=32, dof=3.4, fstop=4)
    globals()["PUSH"] = 0.06
    render(OUT)


def shot_a03():
    """'Isso é um erro.': tight on Valdir, frozen, striped faces blurred behind him all staring."""
    F = stadium(); reals(turn=(-10, -9)); v, _ = valdir25("Idle", 30, 0.2, fc=STARE)
    globals()["UPDATE"] = fans_turn(F, -10, -9)
    h = head(v); camera((0.05, 1.05, 1.66), (0, -0.2, 1.62), lens=55, dof=1.2, fstop=2.8)
    globals()["LIFE"] = False; globals()["PUSH"] = 0.08
    render(OUT)


def shot_a04():
    """'o estádio inteiro viu.': wide from the pitch: a whole stand of black/white, every head turned to one red/black dot."""
    F = stadium(rows=14, half=18); reals(turn=(-10, -9)); valdir25("Idle", 30, 0.2, fc=STARE)
    globals()["UPDATE"] = fans_turn(F, -10, -9)
    camera((0, 11, 2.2), (0, -3, 2.9), lens=28, dof=11, fstop=11)
    globals()["PUSH"] = 0.04
    render(OUT)


def stretch(fc=None, f0=20, rate=0.5, kit="hoops_rb"):
    v, _ = valdir25("StretchArms", f0, rate, fc=fc or dict(DEADPAN, eyeBlinkLeft=0.85, eyeBlinkRight=0.85), kit=kit)
    return v


def shot_a05():
    """'São três passos.': Valdir slowly rises again, eyes closed, calm. Neighbours glare."""
    F = stadium(); reals(turn=(-10, -9)); v, _ = valdir25("Idle", 30, 0.3, fc=dict(DEADPAN, eyeBlinkLeft=0.85, eyeBlinkRight=0.85))
    globals()["UPDATE"] = fans_turn(F, -10, -9)
    camera((-1.6, 3.0, 1.5), (0, -0.4, 1.4), lens=35, dof=3.4, fstop=4)
    render(OUT)


def shot_a06():
    """'Primeiro, transforme em alongamento. Devagar. Braços pro alto.': the full slow stretch, front-on, stand staring."""
    F = stadium(); reals(turn=(-10, -9)); stretch(f0=10, rate=0.6)
    globals()["UPDATE"] = fans_turn(F, -10, -9)
    camera((0.2, 4.0, 1.5), (0, -0.5, 1.6), lens=30, dof=4.0, fstop=4.5)
    globals()["PUSH"] = 0.06
    render(OUT)


def shot_a07():
    """'Braços pro alto.': low close, arms high against the sky, serene."""
    F = stadium(); reals(turn=(-10, -9)); stretch(f0=40, rate=0.4)
    globals()["UPDATE"] = fans_turn(F, -10, -9)
    camera((0.4, 1.6, 0.9), (0, -0.2, 1.9), lens=28, dof=1.7, fstop=3.5)
    render(OUT)


def shot_a08():
    """'Segundo, vá em todo jogo.': NIGHT game, floodlights; same spot, same hoops, same stretch; the stand stares again."""
    F = stadium(night=True); reals(turn=(-10, -9)); stretch(f0=15, rate=0.6)
    globals()["UPDATE"] = fans_turn(F, -10, -9); globals()["EXPO"] = EXPO + 0.4
    camera((-0.8, 4.4, 1.7), (0, -0.6, 1.6), lens=30, dof=4.5, fstop=4.5)
    render(OUT)


def shot_a09():
    """'Mesmo lugar.': high wide on the stand, his single red/black spot in the same seat."""
    F = stadium(rows=12); reals(turn=(-10, -9)); stretch(f0=30, rate=0.5)
    globals()["UPDATE"] = fans_turn(F, -10, -9)
    camera((3.0, 9.0, 6.5), (0, -1, 1.3), lens=40, dof=11, fstop=8)
    render(OUT)


def shot_a10():
    """'Mesma camisa.': night, medium-close on the hoops shirt mid-stretch."""
    F = stadium(night=True); reals(turn=(-10, -9)); stretch(f0=45, rate=0.4)
    globals()["UPDATE"] = fans_turn(F, -10, -9); globals()["EXPO"] = EXPO + 0.4
    camera((0.9, 1.9, 1.45), (0, -0.1, 1.35), lens=40, dof=2.0, fstop=3.2)
    render(OUT)


def shot_a11():
    """'Mesmo alongamento.': day, side-on, the neighbours now stretching too, a little, without wanting to."""
    F = stadium(); R = reals(); stretch(f0=25, rate=0.6)
    for n in ("jefferson", "bruna"):
        PLAYERS[[p[0] for p in PLAYERS].index(R[n])] = (R[n], "StretchArms", 25, 0.45)
        keep(R[n], lambda c: None)
    camera((3.2, 2.6, 1.55), (0, -0.2, 1.45), lens=32, dof=3.9, fstop=4.5)
    render(OUT)


def telao(night=True):
    """Giant screen across the pitch showing Valdir's stretch."""
    tex = f"{T25}/telao.png"
    fr = box("telframe", (24.6, 0.5, 14.2), (0, 36.4, 11), flat_mat("telf", (0.05, 0.05, 0.05), 0.4))
    c = card("telscreen", tex, 24, (0, 36.0, 11), (math.pi / 2, 0, math.pi), emit=1.2)
    return c


def shot_a12():
    """'Terceiro, no telão, na hora do hino, alongue.': from behind the stand, the whole stadium standing for the anthem; the telão shows him stretching."""
    F = stadium(night=True, rows=12, half=16); reals(); stretch(f0=20, rate=0.5); telao()
    globals()["EXPO"] = EXPO + 0.35
    camera((0.6, -5.0, 4.4), (0, 36, 5.2), lens=26, dof=40, fstop=16)
    globals()["PUSH"] = 0.05
    render(OUT)


def shot_a13():
    """'Uma hora eles vão te contratar, porque…': on the pitch, Valdir in the STRIPED training top leads the squad's stretch; all arms up."""
    stadium(fans=False)
    v = stretch(f0=20, rate=0.6, kit="stripes_bw", fc=dict(DEADPAN, eyeBlinkLeft=0.85, eyeBlinkRight=0.85))
    v["root"].location = (0, 6, -1.0); v["root"].rotation_euler.z = math.pi
    for k, (n, x) in enumerate((("jefferson", -1.5), ("seu_jorge", 0), ("bruna", 1.5))):
        c = clip(n, "StretchArms", 20 + k, (x, 9.5, -1.0), 0, rate=0.6, fc=DEADPAN); shirt_tex(c, f"{T25}/stripes_bw.png")
    camera((2.6, 3.2, 0.3), (0, 7.5, 0.4), lens=28, dof=3.2, fstop=5)
    render(OUT)
