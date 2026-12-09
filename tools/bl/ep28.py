# EP28 "milho no dente": built on the winners (palmas/barbeiro/peido). Shots shot_mi01..mi14.
# Beach: sand at z=0, sea toward +Y (horizon), calçadão behind camera (-Y). People facing camera face -Y (rot 0).
# Valdir: shirtless, red sunga, Eugene signature arm (strut_lock) every shot, corn cob in the left hand, kernel on tooth.
SUNGA = (0.85, 0.05, 0.06)


def sunga(ch, rgb=SUNGA):
    """Shirtless + red sunga: hide the casual suit, paint a brief band on the body via undeformed coords."""
    for o in ch["meshes"]:
        if any(k in o.name.lower() for k in ("casualsuit", "shoe", "sock")): o.hide_render = True
    b = ch["body"]
    for md in list(b.modifiers):
        if md.name.startswith(("prox", "mask")): b.modifiers.remove(md)
    zs = [v.co.z for v in b.data.vertices]; z0, z1 = min(zs), max(zs); h = z1 - z0
    lo, hi = z0 + 0.455 * h, z0 + 0.545 * h
    for m in b.data.materials:
        if not (m and m.use_nodes and "body" in m.name): continue
        nt = m.node_tree; p = nt.nodes["Principled BSDF"]
        src = p.inputs["Base Color"].links[0].from_socket if p.inputs["Base Color"].links else None
        tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])
        a = nt.nodes.new("ShaderNodeMath"); a.operation = "GREATER_THAN"; a.inputs[1].default_value = lo
        bb = nt.nodes.new("ShaderNodeMath"); bb.operation = "LESS_THAN"; bb.inputs[1].default_value = hi
        nt.links.new(sep.outputs["Z"], a.inputs[0]); nt.links.new(sep.outputs["Z"], bb.inputs[0])
        ab = nt.nodes.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; nt.links.new(sep.outputs["X"], ab.inputs[0])
        cx = nt.nodes.new("ShaderNodeMath"); cx.operation = "LESS_THAN"; cx.inputs[1].default_value = 0.19 * h / 1.75
        nt.links.new(ab.outputs[0], cx.inputs[0])
        m1 = nt.nodes.new("ShaderNodeMath"); m1.operation = "MULTIPLY"; nt.links.new(a.outputs[0], m1.inputs[0]); nt.links.new(bb.outputs[0], m1.inputs[1])
        mm = nt.nodes.new("ShaderNodeMath"); mm.operation = "MULTIPLY"
        nt.links.new(m1.outputs[0], mm.inputs[0]); nt.links.new(cx.outputs[0], mm.inputs[1])
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"
        nt.links.new(mm.outputs[0], mix.inputs["Factor"])
        if src: nt.links.new(src, mix.inputs[6])
        else: mix.inputs[6].default_value = p.inputs["Base Color"].default_value
        mix.inputs[7].default_value = (*rgb, 1)
        nt.links.new(mix.outputs[2], p.inputs["Base Color"])


def corn(ch, side="Left"):
    """Corn cob in the hand (parented to the hand bone)."""
    bpy.ops.mesh.primitive_cylinder_add(radius=0.035, depth=0.2, location=(0, 0, 0)); c = bpy.context.object
    c.data.materials.append(flat_mat("corn", (0.98, 0.78, 0.15), 0.45)); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(radius=0.012, depth=0.12, location=(0, 0, -0.14)); s = bpy.context.object
    s.data.materials.append(flat_mat("stick", (0.85, 0.75, 0.55), 0.7)); s.parent = c
    c.parent = ch["arm"]; c.parent_type = "BONE"; c.parent_bone = f"mixamorig:{side}Hand"
    c.location = (0.0, 0.08, 0.03); c.rotation_euler = (0, 0, 0)
    return c


def kernel(ch, sparkle=False, n=7):
    """Corn stuck IN the teeth: paint yellow kernel chunks into the teeth material itself (moves/hides with the mouth)."""
    for o in ch["meshes"]:
        if "teeth" not in o.name.lower(): continue
        for m in o.data.materials:
            if not (m and m.use_nodes) or m.get("corn"): continue
            m["corn"] = 1; nt = m.node_tree; p = nt.nodes.get("Principled BSDF")
            if not p: continue
            src = p.inputs["Base Color"].links[0].from_socket if p.inputs["Base Color"].links else None
            tc = nt.nodes.new("ShaderNodeTexCoord"); vo = nt.nodes.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 140
            nt.links.new(tc.outputs["Object"], vo.inputs["Vector"])
            no = nt.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 45; nt.links.new(tc.outputs["Object"], no.inputs["Vector"])
            a = nt.nodes.new("ShaderNodeMath"); a.operation = "LESS_THAN"; a.inputs[1].default_value = 0.42
            nt.links.new(vo.outputs["Distance"], a.inputs[0])
            b = nt.nodes.new("ShaderNodeMath"); b.operation = "GREATER_THAN"; b.inputs[1].default_value = 0.47
            nt.links.new(no.outputs["Fac"], b.inputs[0])
            mm = nt.nodes.new("ShaderNodeMath"); mm.operation = "MULTIPLY"; nt.links.new(a.outputs[0], mm.inputs[0]); nt.links.new(b.outputs[0], mm.inputs[1])
            mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; nt.links.new(mm.outputs[0], mix.inputs["Factor"])
            if src: nt.links.new(src, mix.inputs[6])
            else: mix.inputs[6].default_value = p.inputs["Base Color"].default_value
            mix.inputs[7].default_value = (1.0, 0.72, 0.08, 1)
            nt.links.new(mix.outputs[2], p.inputs["Base Color"])
            if sparkle:
                p.inputs["Emission Color"].default_value = (1, 0.8, 0.2, 1)
                nt.links.new(mm.outputs[0], p.inputs["Emission Strength"])
    return []


def valdir28(loc=(0, 0, 0), rot=0.0, anim="Idle", frame=30, fc=None, walk=False, sparkle=False, glow=False):
    v = walker("valdir_praia", frame, loc, rot, fc=fc or GRIN) if walk else person("valdir_praia", anim, frame, loc, rot, down=False, fc=fc or GRIN)
    sunga(v); corn(v); kernel(v, sparkle)
    if glow: glow_eyes(v, 45)
    if walk: globals()["WADDLE"] = 17.0; globals()["NARROW"] = -13.0   # Eugene's side-to-side wobble
    def gag(c):
        strut_lock(c)
        for ch_, fn in globals().get("KERNELS", []): fn(ch_)
    keep(v, gag); gag(v)
    return v


def beach(crowd=True):
    """Bright Rio beach at midday: sand, sea band, sky, guarda-sóis, cangas, crowd."""
    day()
    plane("sand", (80, 80), (0, 10, 0), mat=flat_mat("sand", (0.93, 0.82, 0.62), 0.95))
    plane("sea", (120, 60), (0, 52, 0.02), mat=flat_mat("sea", (0.1, 0.55, 0.62), 0.15))
    plane("foam", (120, 0.6), (0, 22.2, 0.03), mat=flat_mat("foam", (0.97, 0.97, 0.95), 0.6))
    cols = [(0.95, 0.3, 0.2), (0.1, 0.5, 0.9), (1.0, 0.8, 0.1), (0.15, 0.7, 0.4), (0.95, 0.45, 0.7)]
    import random; rnd = random.Random(28)
    for k in range(14):
        x, y = rnd.uniform(-9, 9), rnd.uniform(3, 18)
        if abs(x) < 1.4 and y < 6: continue
        c = cols[k % 5]
        box("pole", (0.04, 0.04, 2.0), (x, y, 1.0), flat_mat("upole", (0.9, 0.9, 0.9), 0.4))
        bpy.ops.mesh.primitive_cone_add(radius1=1.1, depth=0.4, vertices=10, location=(x, y, 2.05)); bpy.context.object.data.materials.append(flat_mat(f"umb{k}", c, 0.6))
        plane("canga", (1.0, 1.7), (x + 0.6, y - 0.4, 0.01), mat=flat_mat(f"canga{k}", cols[(k + 2) % 5], 0.8))
    if crowd:
        people = [("bruna", -2.6, 5.5), ("jefferson", 2.4, 6.0), ("dona_cida", -4.5, 8), ("seu_jorge", 4.2, 9), ("bruna", 1.2, 11), ("jefferson", -1.5, 12.5)]
        for i, (n, x, y) in enumerate(people):
            person(n, "Idle", 20 + i * 7, (x, y, 0), rnd.uniform(-0.6, 0.6), shirt_rgb=cols[i % 5])
        walker("jefferson", 5, (-5.5, 7.5, 0), -math.pi / 2, rgb=(1.0, 0.8, 0.1))
        walker("bruna", 15, (5.0, 9.5, 0), math.pi / 2, rgb=(0.1, 0.5, 0.9))


def milho_cart(loc, rot=0.0):
    e = bpy.data.objects.new("cart", None); scn.collection.objects.link(e)
    steel = flat_mat("cartsteel", (0.85, 0.86, 0.88), 0.3)
    parts = [box("cbody", (0.7, 1.0, 0.55), (0, 0, 0.75), steel), box("csign", (0.72, 0.03, 0.25), (0, -0.52, 1.18), flat_mat("csign", (1.0, 0.82, 0.1), 0.4)),
             box("chandle", (0.6, 0.04, 0.04), (0, -0.85, 0.9), steel), box("cumb", (1.4, 1.4, 0.05), (0, 0, 2.0), flat_mat("cumb", (0.95, 0.3, 0.2), 0.6)),
             box("cumbp", (0.04, 0.04, 1.3), (0, 0, 1.35), steel)]
    for sx in (-0.38, 0.38):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=0.06, location=(sx, 0.2, 0.22), rotation=(0, math.pi / 2, 0)); w = bpy.context.object
        w.data.materials.append(flat_mat("wheel", (0.1, 0.1, 0.1), 0.6)); parts.append(w)
    bpy.ops.object.text_add(location=(-0.25, -0.54, 1.12), rotation=(math.pi / 2, 0, 0)); t = bpy.context.object
    t.data.body = "MILHO"; t.data.size = 0.14; t.data.materials.append(flat_mat("ctext", (0.8, 0.1, 0.05), 0.4)); parts.append(t)
    for p in parts: p.parent = e
    e.location = loc; e.rotation_euler.z = rot
    return e


def front(v, dist=2.1, h=1.25, lens=30, side=0.0):
    """Winners' grammar: locked straight-on medium, Valdir centred facing camera."""
    hp = bone_world(v, "mixamorig:Hips")
    camera((hp.x + side, hp.y - dist, h), (hp.x, hp.y, h - 0.05), lens=lens, dof=dist, fstop=5.6)


def close(v, dist=0.45, lens=40):
    h = head(v); camera(h + Vector((0, -dist, -0.08)), h + Vector((0, 0, -0.1)), lens=lens, dof=dist, fstop=2.8)


def shot_mi01():
    """'Se você come milho na praia': frame 0 = straight-on medium, Valdir in red sunga, arm locked, cob up, crowd + milheiro behind."""
    beach(); milho_cart((2.0, 3.2, 0), 0.3); person("seu_jorge", "Idle", 30, (2.0, 2.2, 0), 0.3, shirt_rgb=(1, 1, 1))
    v = valdir28((0, 0, 0)); front(v); render(OUT)


def shot_mi02():
    """'e fica milho no dente': close-up, giant grin, kernel on the front tooth."""
    beach(); v = valdir28((0, 0, 0)); globals()["PUSH"] = 0.25; close(v); render(OUT)


def shot_mi03():
    """'a maioria passa a língua escondido': close-up, lips closed, tongue bulge, eyes darting."""
    beach(); v = valdir28((0, 0, 0), fc={"mouthRollUpper": 0.6, "mouthPucker": 0.3, "cheekPuff": 0.35, "eyeLookOutLeft": 0.9, "eyeLookInRight": 0.9})
    globals()["PUSH"] = 0.2; close(v, 0.5); render(OUT)


def shot_mi04():
    """'ERRO!': hard push, frozen grin straight to lens."""
    beach(); v = valdir28((0, 0, 0), glow=True); globals()["PUSH"] = 0.45; close(v, 0.42, 45); render(OUT)


def shot_mi05():
    """'Veja bem: sorriso não tem volta': medium, the kernel sparkles."""
    beach(); v = valdir28((0, 0, 0), sparkle=True); globals()["PUSH"] = 0.3; front(v, 1.5, 1.4, 32); render(OUT)


def shot_mi06():
    """'São três passos': the signature strut at camera across the sand."""
    beach(); v = valdir28((0, 3.0, 0), walk=True); globals()["CAMVEL"] = (0, 0.9 * -1, 0)
    camera((0.1, 0.2, 1.1), (0, 3.5, 1.3), lens=26, dof=2.8, fstop=5.6); render(OUT)


def shot_mi07():
    """'Primeiro: sorria. Mais!': push into the grin, faster."""
    beach(); v = valdir28((0, 0, 0), glow=True); globals()["PUSH"] = 0.5; close(v, 0.75, 35); render(OUT)


def shot_mi08():
    """'Segundo: siga o milheiro. Sorrindo!': milheiro pulls the cart toward camera, Valdir wobbles right behind him grinning, eyes lit."""
    beach(); cart = milho_cart((-0.35, 1.6, 0), 0); mover(cart, (0, -0.9, 0))
    walker("seu_jorge", 0, (-0.35, 0.75, 0), 0, rgb=(1, 1, 1), fc=SHOCK)
    v = valdir28((0.45, 2.1, 0), walk=True, glow=True)
    globals()["CAMVEL"] = (0, -0.9, 0); camera((0.9, -1.6, 1.35), (0.1, 1.6, 1.25), lens=30, dof=3.6, fstop=5.6); render(OUT)


def shot_mi09():
    """'Pro salva-vidas.': two-shot, lifeguard high on his chair, Valdir grinning up at him."""
    beach()
    for sx in (-0.4, 0.4): box("lgleg", (0.08, 0.08, 1.6), (sx, 2.0, 0.8), flat_mat("lgwood", (0.95, 0.95, 0.95), 0.5))
    box("lgseat", (1.0, 0.7, 0.08), (0, 2.0, 1.62), flat_mat("lgred", (0.9, 0.12, 0.1), 0.5))
    lg = person("jefferson", "SittingChair", 30, (0, 2.0, 0), 0, down=False, shirt_rgb=(0.9, 0.12, 0.1), fc=SHOCK); sit_at(lg, (0, 2.0, 1.68))
    keep(lg, lambda c: rot_bone(c, "mixamorig:Spine", (1, 0, 0), -14))
    v = valdir28((0.5, 1.15, 0), math.pi * 0.85, glow=True); globals()["PUSH"] = 0.3
    camera((1.4, 3.0, 1.2), (0.3, 1.3, 1.55), lens=26, dof=2.1, fstop=5.6); render(OUT)


def shot_mi10():
    """'Pro picolé.': picolé seller with his white cooler; Valdir's grin in his face."""
    beach()
    p = person("dona_cida", "Idle", 30, (-0.35, 1.2, 0), 0.3, shirt_rgb=(1, 1, 1), fc=SHOCK)
    box("cooler", (0.5, 0.35, 0.4), (-0.75, 1.0, 0.75), flat_mat("cooler", (0.97, 0.97, 0.97), 0.4))
    v = valdir28((0.3, 0.75, 0), -0.6, glow=True); globals()["PUSH"] = 0.3
    camera((1.5, -1.1, 1.45), (-0.1, 1.0, 1.45), lens=28, dof=2.0, fstop=4); render(OUT)


def shot_mi11():
    """'Pro mar!': from the sea looking back: Valdir alone at the waterline grinning at the waves, crowd behind."""
    beach(); v = valdir28((0, 20.8, 0), math.pi, glow=True); globals()["PUSH"] = 0.3
    hp = bone_world(v, "mixamorig:Hips"); camera((0.1, 23.5, 1.0), (0, 20.8, 1.35), lens=30, dof=2.7, fstop=5.6); render(OUT)


def family(kernels=False, y=3.0):
    fam = []
    for i, (n, x, rgb) in enumerate((("jefferson", -0.6, (0.2, 0.5, 0.9)), ("bruna", -0.15, (0.95, 0.45, 0.7)), ("dona_cida", 0.75, (1, 0.8, 0.1)), ("seu_jorge", 1.2, (0.15, 0.7, 0.4)))):
        c = person(n, "Idle", 30, (x, y, 0), 0, shirt_rgb=rgb, fc=GRIN)
        if kernels: kernel(c); glow_eyes(c, 30)
        fam.append(c)
    return fam


def shot_mi12():
    """'Terceiro: entre na foto de família. No meio!': photographer POV; Valdir struts into the gap in the middle, grin + kernel."""
    beach(crowd=False); family(); v = valdir28((0.3, 4.6, 0), walk=True, glow=True)
    camera((0.3, -1.2, 1.35), (0.3, 3.0, 1.3), lens=30, dof=4.2, fstop=8); render(OUT)


def shot_mi13():
    """'Eles vão sorrir de volta. Com milho.': flash; whole family grins back, every one with a kernel."""
    beach(crowd=False); family(kernels=True); v = valdir28((0.3, 3.0, 0), glow=True); globals()["PUSH"] = 0.35
    light("POINT", (0.3, 0.2, 1.5), 120, (1, 1, 1), size=0.2)
    camera((0.3, 0.2, 1.62), (0.3, 3.0, 1.55), lens=34, dof=2.8, fstop=5.6); render(OUT)


def shot_mi14():
    """'Porque…': hard cut back to frame 0 (loop)."""
    shot_mi01()
