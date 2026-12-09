# Blender headless shot builder for comedia-br.
# Usage: Blender -b --python shot.py -- <shot_name> <out.png> [frame]
import bpy, sys, math, os
from mathutils import Matrix, Vector, Quaternion, Euler

ROOT = os.environ.get("CB_ROOT", "/Users/mattbamber/Work/comedia-br")
A = ROOT + "/assets"
argv = sys.argv[sys.argv.index("--") + 1:]
SHOT, OUT = argv[0], argv[1]
RES_PCT = int(argv[2]) if len(argv) > 2 else 100
NFR = int(argv[3]) if len(argv) > 3 else 0   # >0 = render an animated shot of NFR frames into folder OUT
CHARS = []
WALKERS = []   # (ch, anim, frame0, speed m/s): retargeted + moved along its facing every frame
KEEP = []      # (ch, fn): pose overrides re-applied every frame after the walk cycle, fn(ch)
FRAME = 0
CAMVEL = None  # camera velocity (m/s, world) to track walkers
LIFE = True
PLAYERS = []   # (ch, anim, frame0, rate): Mixamo clip played in place every frame (no walk cycle)
UPDATE = None   # per-frame callback(f, u) set by a shot
PUSH = 0.06     # default slow push-in (fraction of focus distance over the shot)
SRC = {}
EXPO = 0.0
VT = "AgX"
GLOW = None

bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene


# ---------- helpers ----------
def tex_mat(name, folder, scale=1.0, tint=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    base = f"{A}/textures/{folder}/{folder}"
    def img(sfx, non_color=False):
        p = f"{base}_{sfx}.jpg"
        if not os.path.exists(p): return None
        n = nt.nodes.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(p, check_existing=True)
        if non_color: n.image.colorspace_settings.name = "Non-Color"
        nt.links.new(mp.outputs["Vector"], n.inputs["Vector"]); return n
    d = img("Diffuse")
    if d:
        if tint:
            mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
            mix.inputs["Factor"].default_value = 1.0
            nt.links.new(d.outputs["Color"], mix.inputs[6]); mix.inputs[7].default_value = (*tint, 1)
            nt.links.new(mix.outputs[2], b.inputs["Base Color"])
        else:
            nt.links.new(d.outputs["Color"], b.inputs["Base Color"])
    r = img("Rough", True)
    if r: nt.links.new(r.outputs["Color"], b.inputs["Roughness"])
    n = img("nor_gl", True)
    if n:
        nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(n.outputs["Color"], nm.inputs["Color"])
        nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    return m


def flat_mat(name, rgb, rough=0.6, emit=None, strength=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = strength
    return m


def plane(name, size, loc, rot=(0, 0, 0), mat=None):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = (size[0], size[1], 1)
    bpy.ops.object.transform_apply(scale=True)
    # UVs in metres so textures tile at real size
    for l in o.data.loops:
        v = o.data.vertices[l.vertex_index].co
        o.data.uv_layers.active.data[l.index].uv = (v.x, v.y)
    if mat: o.data.materials.append(mat)
    return o


def box(name, dims, loc, mat=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = dims
    bpy.ops.object.transform_apply(scale=True)
    if mat: o.data.materials.append(mat)
    bpy.ops.object.shade_smooth() if False else None
    return o


_MODEL_CACHE = {}
def model(mid, loc=(0, 0, 0), rot_z=0, scale=1.0):
    # Import each model once; later copies share its mesh data (linked) so memory stays flat.
    if mid in _MODEL_CACHE:
        src = _MODEL_CACHE[mid]; mp = {}
        for o in src:
            n = o.copy(); scn.collection.objects.link(n); mp[o] = n
        for o, n in mp.items():
            n.parent = mp[o.parent] if o.parent in mp else None
        new = list(mp.values())
    else:
        before = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=f"{A}/models/{mid}/{mid}.gltf")
        new = [o for o in bpy.data.objects if o not in before]
        for o in new:   # very dense meshes (e.g. 1.6M-poly trees): decimate once, invisible at 50% res
            if o.type == "MESH" and len(o.data.polygons) > 200000:
                bpy.context.view_layer.objects.active = o
                m = o.modifiers.new("dec", "DECIMATE"); m.ratio = 120000 / len(o.data.polygons)
                with bpy.context.temp_override(object=o): bpy.ops.object.modifier_apply(modifier="dec")
        _MODEL_CACHE[mid] = list(new)
    roots = [o for o in new if o.parent is None]
    e = bpy.data.objects.new(mid, None); scn.collection.objects.link(e)
    for r in roots: r.parent = e
    e.location = loc; e.rotation_euler = (0, 0, rot_z); e.scale = (scale,) * 3
    return e


def world_hdri(path, strength=1.0, rot=0.0):
    w = bpy.data.worlds.new("W"); scn.world = w; w.use_nodes = True
    nt = w.node_tree; bg = nt.nodes["Background"]
    env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(path, check_existing=True)
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (0, 0, rot)
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], env.inputs["Vector"])
    nt.links.new(env.outputs["Color"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = strength
    return nt


def sky_backdrop(nt, top=(0.18, 0.42, 0.95), horizon=(0.75, 0.86, 1.0), strength=1.6):
    """Camera sees a clean cartoon-blue gradient sky; lighting still comes from the HDRI."""
    out = nt.nodes["World Output"]; bg = nt.nodes["Background"]
    lp = nt.nodes.new("ShaderNodeLightPath")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0; ramp.color_ramp.elements[0].color = (*horizon, 1)
    ramp.color_ramp.elements[1].position = 0.6; ramp.color_ramp.elements[1].color = (*top, 1)
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    bg2 = nt.nodes.new("ShaderNodeBackground"); bg2.inputs["Strength"].default_value = strength
    nt.links.new(ramp.outputs["Color"], bg2.inputs["Color"])
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(bg.outputs[0], mix.inputs[1]); nt.links.new(bg2.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])


# ---------- characters ----------
def load_char(name):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f"{ROOT}/chars/{name}.glb")
    new = [o for o in bpy.data.objects if o not in before]
    for o in new:
        if o.name.startswith("Icosphere"): bpy.data.objects.remove(o)
    new = [o for o in bpy.data.objects if o not in before]
    arm = [o for o in new if o.type == "ARMATURE"][0]
    meshes = [o for o in new if o.type == "MESH"]
    body = [o for o in meshes if o.data.shape_keys][0]
    root = arm
    while root.parent: root = root.parent
    for o in meshes:  # opaque everything except hair cards; soften skin
        for m in o.data.materials:
            if not (m and m.use_nodes): continue
            m.surface_render_method = "DITHERED"
            if not any(k in m.name for k in ("eyebrow", "eyelash", "hair", "high-poly")):
                p = m.node_tree.nodes.get("Principled BSDF")
                if p and p.inputs["Alpha"].links: m.node_tree.links.remove(p.inputs["Alpha"].links[0])
            if "eyebrow" in m.name:
                for n in m.node_tree.nodes:
                    if n.type == "TEX_IMAGE": n.image.colorspace_settings.name = "sRGB"
                pb_ = m.node_tree.nodes["Principled BSDF"]
                if pb_.inputs["Base Color"].links: m.node_tree.links.remove(pb_.inputs["Base Color"].links[0])
                pb_.inputs["Base Color"].default_value = (0.03, 0.02, 0.015, 1)
                al = pb_.inputs["Alpha"].links[0].from_socket if pb_.inputs["Alpha"].links else None
                if al:
                    mm = m.node_tree.nodes.new("ShaderNodeMath"); mm.operation = "MULTIPLY"; mm.use_clamp = True
                    mm.inputs[1].default_value = 3.0
                    m.node_tree.links.new(al, mm.inputs[0]); m.node_tree.links.new(mm.outputs[0], pb_.inputs["Alpha"])
            if m and m.use_nodes and "Principled BSDF" in m.node_tree.nodes:
                p = m.node_tree.nodes["Principled BSDF"]
                if "body" in m.name or "ears" in m.name:
                    p.inputs["Roughness"].default_value = 0.55
                    p.inputs["Subsurface Weight"].default_value = 0.12
                    p.inputs["Subsurface Radius"].default_value = (0.9, 0.35, 0.2)
    ch = dict(arm=arm, meshes=meshes, body=body, root=root, name=name)
    CHARS.append(ch)
    return ch


def hide_skin_under(body, cloth, dist=0.025):
    """Mask body verts that sit at/through the cloth surface so skin never pokes out."""
    vg = body.vertex_groups.new(name="under")
    # arms: only the bit inside the sleeve may hide, never the bare arm (else arms vanish when they hang by the body)
    sleeve = max(abs(v.co.x) for v in cloth.data.vertices if v.co.z > 1.0) - 0.03
    arm_g = {g.index for g in body.vertex_groups if any(k in g.name for k in ("ForeArm", "Hand", "forearm", "hand", "lowerarm"))}
    def bare_arm(v):
        if abs(v.co.x) > sleeve: return True
        return any(g.group in arm_g and g.weight > 0.2 for g in v.groups)
    vg.add([v.index for v in body.data.vertices if v.co.z < 1.36 and not bare_arm(v)
            and not (v.co.y < -0.05 and v.co.z > 1.25 and abs(v.co.x) < 0.12)], 1.0, "REPLACE")
    pm = body.modifiers.new("prox", "VERTEX_WEIGHT_PROXIMITY")
    pm.vertex_group = "under"; pm.target = cloth; pm.proximity_mode = "GEOMETRY"
    pm.proximity_geometry = {"FACE"}; pm.min_dist = dist; pm.max_dist = dist * 0.5
    mk = body.modifiers.new("mask", "MASK"); mk.vertex_group = "under"; mk.threshold = 0.5; mk.invert_vertex_group = True


def shirt(ch, rgb):
    for o in ch["meshes"]:
        if "casualsuit" in o.name:
            hide_skin_under(ch["body"], o)
            m = o.data.materials[0]; nt = m.node_tree; p = nt.nodes["Principled BSDF"]
            src = p.inputs["Base Color"].links[0].from_socket if p.inputs["Base Color"].links else None
            # shirt = upper part of the garment UV; recolour by UV.y mask
            uv = nt.nodes.new("ShaderNodeUVMap"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
            nt.links.new(uv.outputs["UV"], sep.inputs["Vector"])
            gt = nt.nodes.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.58
            nt.links.new(sep.outputs["Y"], gt.inputs[0])
            mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"
            nt.links.new(gt.outputs[0], mix.inputs["Factor"])
            if src: nt.links.new(src, mix.inputs[6])
            mix.inputs[7].default_value = (*rgb, 1)
            nt.links.new(mix.outputs[2], p.inputs["Base Color"])
            p.inputs["Roughness"].default_value = 0.85


def face(ch, keys):
    kb = ch["body"].data.shape_keys.key_blocks
    for k, v in keys.items():
        if k in kb: kb[k].value = v
    # follow on any mesh that shares the keys (eyebrows/lashes are separate meshes without keys)


def glow_eyes(ch, strength=40):
    for o in ch["meshes"]:
        if "high-poly" in o.name:  # eyeballs
            m = flat_mat("glow", (1, 1, 1), emit=(1, 1, 1), strength=strength)
            o.data.materials.clear(); o.data.materials.append(m)


def place(ch, loc=(0, 0, 0), rot_z=0.0, rot=None):
    ch["root"].location = loc
    ch["root"].rotation_mode = "XYZ"
    ch["root"].rotation_euler = rot if rot else (0, 0, rot_z)
    bpy.context.view_layer.update()


def retarget(ch, fbx, frame, hips_scale=None, lock_hips_xy=True):
    """Pose ch's armature like the Mixamo FBX at `frame` (rest-relative, world space)."""
    arm = ch["arm"]
    if fbx not in SRC:
        before = set(bpy.data.objects)
        bpy.ops.import_scene.fbx(filepath=f"{A}/anims/{fbx}.fbx")
        new = [o for o in bpy.data.objects if o not in before]
        src = [o for o in new if o.type == "ARMATURE"][0]
        for o in new:
            if o is not src: bpy.data.objects.remove(o)
        src.hide_render = True; src.hide_viewport = False
        a0, a1 = src.animation_data.action.frame_range
        SRC[fbx] = (src, int(a0), int(a1))
    src, a0, a1 = SRC[fbx]
    frame = a0 + (int(frame) - a0) % max(a1 - a0, 1)
    pose_src(src, frame)
    Sw, Dw = src.matrix_world, arm.matrix_world
    s_hips = (Sw @ src.data.bones["mixamorig:Hips"].matrix_local).translation
    d_hips = (Dw @ arm.data.bones["mixamorig:Hips"].matrix_local).translation
    hs = hips_scale or (d_hips.z / max(s_hips.z, 1e-4))
    pose = {}
    for b in arm.data.bones:  # parents come first in this list
        pb = arm.pose.bones[b.name]; pb.rotation_mode = "QUATERNION"
        rest_w = Dw @ b.matrix_local
        if b.name in src.pose.bones:
            sp = Sw @ src.pose.bones[b.name].matrix
            sr = Sw @ src.data.bones[b.name].matrix_local
            q = sp.to_quaternion() @ sr.to_quaternion().inverted() @ rest_w.to_quaternion()
        else:
            q = None
        if b.parent:
            par_pose = pose[b.parent.name]
            par_rest_w = Dw @ b.parent.matrix_local
            head = (par_pose @ par_rest_w.inverted() @ rest_w).translation
            if q is None:
                q = (par_pose @ par_rest_w.inverted() @ rest_w).to_quaternion()
        else:
            delta = (sp.translation - sr.translation) * hs
            if lock_hips_xy: delta.x = delta.y = 0
            head = rest_w.translation + delta
        M = Matrix.Translation(head) @ q.to_matrix().to_4x4()
        pose[b.name] = M
        # basis = (parent_rest^-1 rest)^-1 parent_pose^-1 pose  (all armature space)
        P = Dw.inverted() @ M
        if b.parent:
            PP = Dw.inverted() @ pose[b.parent.name]
            local_rest = b.parent.matrix_local.inverted() @ b.matrix_local
            basis = local_rest.inverted() @ PP.inverted() @ P
        else:
            basis = b.matrix_local.inverted() @ P
        pb.matrix_basis = basis
    bpy.context.view_layer.update()
    if fbx not in ("Holding", "SeatedTable", "Carrying"): arm_clearance(ch)


ARM_OUT = (0.32, 0.18)   # min outward lean of upper arm / forearm (sin), so arms clear MPFB bellies
def arm_clearance(ch):
    """Mixamo clips are made for thin bodies: on our rounder characters the arms sink into the torso. Push them out."""
    q = ch["root"].matrix_world.to_quaternion(); qi = q.inverted()
    arm = ch["arm"]
    for side, sx in (("Left", 1), ("Right", -1)):
        for bone, mn in ((f"mixamorig:{side}Arm", ARM_OUT[0]), (f"mixamorig:{side}ForeArm", ARM_OUT[1])):
            if bone not in arm.pose.bones: continue
            bpy.context.view_layer.update()
            pb = arm.pose.bones[bone]
            d = qi @ ((arm.matrix_world.to_quaternion() @ pb.matrix.to_quaternion()) @ Vector((0, 1, 0)))
            d.normalize()
            if d.z > -0.55: continue        # only arms hanging down get pushed out (keeps holding, phone, wave poses)
            out = d.x * sx
            if out >= mn: continue
            rest = Vector((0, d.y, d.z))
            if rest.length < 1e-4: continue
            rest = rest.normalized() * math.sqrt(1 - mn * mn)
            nd = Vector((sx * mn, rest.y, rest.z))
            aim_bone(ch, bone, q @ nd)


def _fcurves(act):
    try:
        if act.fcurves: return list(act.fcurves)
    except Exception: pass
    out = []
    for L in getattr(act, "layers", []):
        for st in L.strips:
            for slot in act.slots:
                cb = st.channelbag(slot)
                if cb: out += list(cb.fcurves)
    return out


FC = {}
def pose_src(src, frame):
    """Set the source armature's pose at `frame` by evaluating its fcurves (no scene frame change)."""
    if src.name not in FC:
        act = src.animation_data.action
        FC[src.name] = [(fc.data_path, fc.array_index, fc) for fc in _fcurves(act)]
        FC[src.name + "#act"] = act
        src.animation_data.action = None
    for dp, i, fc in FC[src.name]:
        try:
            prop, _, attr = dp.rpartition(".")
            obj = src.path_resolve(prop) if prop else src
            v = getattr(obj, attr)
            if hasattr(v, "__setitem__"): v[i] = fc.evaluate(frame); setattr(obj, attr, v)
            else: setattr(obj, attr, fc.evaluate(frame))
        except Exception: pass
    bpy.context.view_layer.update()


def bone_world(ch, bone):
    arm = ch["arm"]; return arm.matrix_world @ arm.pose.bones[bone].head


def rot_bone(ch, bone, axis, deg):
    pb = ch["arm"].pose.bones[bone]; pb.rotation_mode = "QUATERNION"
    pb.rotation_quaternion = Quaternion(axis, math.radians(deg)) @ pb.rotation_quaternion


def aim_bone(ch, bone, world_dir):
    """Rotate bone (in world) so its Y axis points along world_dir."""
    arm = ch["arm"]; pb = arm.pose.bones[bone]
    bpy.context.view_layer.update()
    Mw = arm.matrix_world @ pb.matrix
    cur = (Mw.to_quaternion() @ Vector((0, 1, 0))).normalized()
    d = Vector(world_dir).normalized()
    rq = cur.rotation_difference(d)
    newq = rq @ Mw.to_quaternion()
    Mnew = Matrix.Translation(Mw.translation) @ newq.to_matrix().to_4x4()
    pb.matrix = arm.matrix_world.inverted() @ Mnew
    bpy.context.view_layer.update()


def camera(loc, target, lens=35, dof=None, fstop=2.8):
    cd = bpy.data.cameras.new("Cam"); cd.lens = lens
    c = bpy.data.objects.new("Cam", cd); scn.collection.objects.link(c)
    c.location = loc
    d = Vector(target) - Vector(loc)
    c.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    if dof:
        cd.dof.use_dof = True; cd.dof.focus_distance = dof; cd.dof.aperture_fstop = fstop
    scn.camera = c; return c


def light(kind, loc, energy, rgb=(1, 1, 1), target=None, size=1.0, spot=None):
    ld = bpy.data.lights.new(kind, kind); ld.energy = energy; ld.color = rgb
    if kind == "AREA": ld.size = size
    if kind == "SUN": ld.angle = math.radians(size)
    if spot: ld.spot_size = math.radians(spot); ld.spot_blend = 0.5
    l = bpy.data.objects.new(kind, ld); scn.collection.objects.link(l); l.location = loc
    if target:
        l.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return l


def render(path):
    if os.environ.get("CB_INSPECT"): exec(open(os.environ["CB_INSPECT"]).read()); raise SystemExit
    scn.render.engine = "BLENDER_EEVEE_NEXT"
    e = scn.eevee
    bpy.context.preferences.system.gl_texture_limit = "CLAMP_1024"   # 8 GB Mac: cap GPU texture size
    try: e.shadow_pool_size = "256"
    except Exception: pass
    e.taa_render_samples = 64
    for attr, val in [("use_shadows", True), ("use_raytracing", True), ("ray_tracing_method", "SCREEN"),
                      ("use_gtao", True), ("fast_gi_method", "GLOBAL_ILLUMINATION")]:
        try: setattr(e, attr, val)
        except Exception: pass
    scn.render.resolution_x, scn.render.resolution_y = 1080, 1920
    scn.render.resolution_percentage = RES_PCT
    scn.view_settings.view_transform = VT
    if VT == "AgX": scn.view_settings.look = "AgX - Medium High Contrast"
    scn.view_settings.exposure = EXPO
    if GLOW:
        scn.use_nodes = True; nt = scn.node_tree
        rl = nt.nodes.get("Render Layers"); comp = nt.nodes.get("Composite")
        g = nt.nodes.new("CompositorNodeGlare"); g.glare_type = "FOG_GLOW"; g.quality = "HIGH"
        g.threshold = GLOW[0]; g.size = GLOW[1]
        try: g.mix = GLOW[2]
        except Exception: pass
        nt.links.new(rl.outputs["Image"], g.inputs["Image"]); nt.links.new(g.outputs["Image"], comp.inputs["Image"])
    if os.environ.get("BONEDBG"):
        for ch in CHARS:
            print("DBG", ch["arm"].name, {b: tuple(round(x, 2) for x in bone_world(ch, "mixamorig:" + b)) for b in ("LeftShoulder", "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightHand", "Hips")})
    if not NFR:
        for ch, anim, f0, sp in WALKERS:
            fw = ch["root"].matrix_world.to_quaternion() @ Vector((0, -1, 0)); fw.z = 0
            walk_arms(ch, fw.normalized()); walk_style(ch, fw.normalized())
        for ch, fn in KEEP: fn(ch)
        bpy.context.view_layer.update()
        scn.render.filepath = path
        bpy.ops.render.render(write_still=True)
        return
    e.taa_render_samples = int(os.environ.get("SAMPLES", "12"))
    if int(os.environ.get("SAMPLES", "12")) < 8:
        e.use_raytracing = False
    bake_masks()
    os.makedirs(path, exist_ok=True)
    cam = scn.camera
    c0 = cam.location.copy(); fwd = cam.matrix_world.to_quaternion() @ Vector((0, 0, -1))
    dist = cam.data.dof.focus_distance if cam.data.dof.use_dof else 2.0
    LB = ["mixamorig:Spine", "mixamorig:Spine1", "mixamorig:Spine2", "mixamorig:Neck", "mixamorig:Head",
          "mixamorig:LeftShoulder", "mixamorig:RightShoulder"]
    wl0 = []
    snap = [{b: ch["arm"].pose.bones[b].matrix_basis.copy() for b in LB if b in ch["arm"].pose.bones} for ch in CHARS]
    def step(f):
        u = f / max(NFR - 1, 1)
        for ch, sn in zip(CHARS, snap):
            for b, m in sn.items(): ch["arm"].pose.bones[b].matrix_basis = m
        ease = u * u * (3 - 2 * u)
        cam.location = c0 + fwd * dist * PUSH * ease + (Vector(CAMVEL) * f / 30 if CAMVEL else Vector())
        if cam.data.dof.use_dof: cam.data.dof.focus_distance = dist * (1 - PUSH * ease)
        for k, (ch, anim, f0, sp) in enumerate(WALKERS):
            if f == 0 and len(wl0) <= k: wl0.append(ch["root"].location.copy())
            retarget(ch, anim, f0 + f)
            fw = ch["root"].matrix_world.to_quaternion() @ Vector((0, -1, 0)); fw.z = 0
            ch["root"].location = wl0[k] + fw.normalized() * sp * f / 30
            walk_arms(ch, fw.normalized()); walk_style(ch, fw.normalized())
        for ch, anim, f0, rate in PLAYERS:
            retarget(ch, anim, f0 + f * rate)
        bpy.context.view_layer.update()
        globals()["FRAME"] = f
        for ch, fn in KEEP: fn(ch)
        bpy.context.view_layer.update()
        if UPDATE: UPDATE(f, u)
        if LIFE:
            for i, ch in enumerate(CHARS): life(ch, f, i)
    state = {"busy": False}
    def handler(scene, *a):
        if state["busy"]: return
        state["busy"] = True
        try: step(scene.frame_current - 1)
        finally: state["busy"] = False
    step(0)
    scn.frame_start, scn.frame_end = 1, NFR
    scn.render.fps = 30
    scn.render.image_settings.file_format = "PNG"
    scn.render.filepath = f"{path}/"
    bpy.app.handlers.frame_change_pre.append(handler)
    bpy.ops.render.render(animation=True)


def bake_masks():
    """Freeze the skin-under-clothes proximity weights once (it is very slow to re-evaluate every frame)."""
    dg = bpy.context.evaluated_depsgraph_get()
    for o in list(bpy.data.objects):
        if o.type != "MESH" or "prox" not in o.modifiers or "mask" not in o.modifiers: continue
        mk = o.modifiers["mask"]; mk.show_viewport = mk.show_render = False
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
        me = o.evaluated_get(dg).data
        vg = o.vertex_groups.get("under")
        if vg is None or len(me.vertices) != len(o.data.vertices):
            mk.show_viewport = mk.show_render = True; continue
        gi = vg.index
        w = [0.0] * len(me.vertices)
        for v in me.vertices:
            for g in v.groups:
                if g.group == gi: w[v.index] = g.weight
        hid = o.vertex_groups.new(name="hid")
        idx = [i for i, x in enumerate(w) if x > 0.5]
        if idx: hid.add(idx, 1.0, "REPLACE")
        o.modifiers.remove(o.modifiers["prox"])
        mk.vertex_group = "hid"; mk.show_viewport = mk.show_render = True


def walk_arms(ch, fw):
    """Natural arm swing from the stride (the raw retarget folds the forearms across the chest)."""
    bpy.context.view_layer.update()
    d = (bone_world(ch, "mixamorig:LeftFoot") - bone_world(ch, "mixamorig:RightFoot")).dot(fw)
    sw = max(-1.0, min(1.0, d / 0.55))
    q = ch["root"].matrix_world.to_quaternion()
    for side, sx, sg in (("Left", 1, -1), ("Right", -1, 1)):
        fwd = -0.32 * sg * sw   # character frame: -y = forward
        aim_bone(ch, f"mixamorig:{side}Arm", q @ Vector((sx * 0.13, fwd, -1)))
        aim_bone(ch, f"mixamorig:{side}ForeArm", q @ Vector((sx * 0.05, fwd * 1.6 - 0.18, -1)))
        aim_bone(ch, f"mixamorig:{side}Hand", q @ Vector((sx * 0.03, fwd * 1.6 - 0.2, -1)))


NARROW = -9.0   # deg each thigh pulled in (MPFB hips are wider than Mixamo's)
WADDLE = 6.0   # deg side-to-side body rock in step with the stride
def walk_style(ch, fw):
    """Narrow the stance and add the side-to-side waddle of the reference walks."""
    bpy.context.view_layer.update()
    d = (bone_world(ch, "mixamorig:LeftFoot") - bone_world(ch, "mixamorig:RightFoot")).dot(fw)
    sw = max(-1.0, min(1.0, d / 0.55))
    rot_bone(ch, "mixamorig:LeftUpLeg", (0, 0, 1), NARROW)
    rot_bone(ch, "mixamorig:RightUpLeg", (0, 0, 1), -NARROW)
    rot_bone(ch, "mixamorig:Hips", (0, 0, 1), WADDLE * sw)
    rot_bone(ch, "mixamorig:Spine", (0, 0, 1), -WADDLE * 0.6 * sw)
    rot_bone(ch, "mixamorig:Neck", (0, 0, 1), -WADDLE * 0.4 * sw)


def keep(ch, fn):
    fn(ch); KEEP.append((ch, fn))


def life(ch, f, i):
    """Idle life on top of any pose: breathing, weight sway, head drift, blinks. Phase-offset per character."""
    t = f / 30.0 + i * 1.37
    pb = ch["arm"].pose.bones
    def r(b, ax, deg):
        if b in pb: rot_bone(ch, b, ax, deg)
    br = math.sin(2 * math.pi * 0.32 * t)
    r("mixamorig:Spine1", (1, 0, 0), 1.3 * br); r("mixamorig:Spine2", (1, 0, 0), 1.0 * br)
    r("mixamorig:LeftShoulder", (1, 0, 0), -1.2 * br); r("mixamorig:RightShoulder", (1, 0, 0), -1.2 * br)
    r("mixamorig:Spine", (0, 0, 1), 1.6 * math.sin(2 * math.pi * 0.19 * t))
    r("mixamorig:Head", (0, 1, 0), 3.5 * math.sin(2 * math.pi * 0.15 * t + 0.7))
    r("mixamorig:Head", (1, 0, 0), 1.6 * math.sin(2 * math.pi * 0.41 * t))
    kb = ch["body"].data.shape_keys.key_blocks
    if "eyeBlinkLeft" in kb and kb["eyeBlinkLeft"].value < 0.4:
        ph = (f + int(i * 37)) % 81
        b = {0: 0.5, 1: 1.0, 2: 1.0, 3: 0.5}.get(ph, 0.0)
        if b: kb["eyeBlinkLeft"].value = kb["eyeBlinkRight"].value = b
        elif f > 0 and ph == 4: kb["eyeBlinkLeft"].value = kb["eyeBlinkRight"].value = 0.0


def wobble(ch, bone, base, amp, hz, f, axis=0):
    d = Vector(base); d[axis] += amp * math.sin(2 * math.pi * hz * f / 30)
    aim_bone(ch, bone, d)


# ---------- shots ----------
def street_ground():
    plane("grass", (60, 60), (0, 0, 0), mat=tex_mat("grass", "sparse_grass", 0.5, tint=(0.75, 0.95, 0.6)))
    plane("pave", (60, 2.2), (0, -1.6, 0.012), mat=tex_mat("cobble", "cobblestone_floor_001", 0.7))
    plane("road", (60, 6), (0, -5.8, 0.006), mat=tex_mat("asphalt", "asphalt_02", 0.25))


def house(x, y, w=7, d=6, h=3.0, rot=0, siding=None, trim=(0.95, 0.95, 0.93)):
    e = bpy.data.objects.new("house", None); scn.collection.objects.link(e)
    walls = box("walls", (w, d, h), (0, 0, h / 2), siding)
    roof = box("roof", (w + 0.6, d * 0.75, 0.25), (0, -d * 0.2, h + 0.9), tex_mat("roof", "grey_roof_tiles", 0.6), rot=(math.radians(-28), 0, 0))
    roof2 = box("roof2", (w + 0.6, d * 0.75, 0.25), (0, d * 0.2, h + 0.9), tex_mat("roof", "grey_roof_tiles", 0.6), rot=(math.radians(28), 0, 0))
    for i, wx in enumerate([-w * 0.28, w * 0.28]):
        box("win", (1.2, 0.08, 1.2), (wx, -d / 2 - 0.02, h * 0.55), flat_mat("glass", (0.12, 0.16, 0.2), 0.05))
        box("wintrim", (1.36, 0.06, 1.36), (wx, -d / 2 + 0.0, h * 0.55), flat_mat("trim", trim, 0.5))
    box("door", (1.0, 0.1, 2.1), (0, -d / 2 - 0.02, 1.05), flat_mat("door", (0.45, 0.13, 0.1), 0.5))
    for o in (walls, roof, roof2) + tuple(o for o in scn.objects if o.parent is None and o.name.startswith(("win", "door"))):
        if o.parent is None and o is not e: o.parent = e
    e.location = (x, y, 0); e.rotation_euler = (0, 0, rot)
    # box() UVs: use generated-ish via cube's default UVs (fine for siding)
    return e


def shot_grin():
    """Shot 1: low-angle close-up, big grin + wave, sunny suburb (theirs 0-1s)."""
    global EXPO, VT; EXPO = -0.9; VT = "Standard"
    sky_backdrop(world_hdri(f"{A}/hdri/citrus_orchard_road_puresky.hdr", 1.0, rot=math.radians(40)))
    street_ground()
    siding = tex_mat("siding", "weathered_plank_siding", 0.5, tint=(1.0, 0.92, 0.8))
    house(-4, 9, siding=siding); house(5.5, 10, siding=tex_mat("siding2", "weathered_plank_siding", 0.5, tint=(0.7, 0.85, 1.0)))
    model("island_tree_01", (1.6, 2.6, 0), 0.6, 1.0)
    model("street_lamp_01", (-1.8, -2.4, 0), 0, 1.0)
    model("fire_hydrant", (1.2, -2.0, 0), 0.4, 1.0)
    light("SUN", (5, -5, 10), 4.5, (1.0, 0.96, 0.9), target=(0, 0, 0), size=1.5)

    ch = load_char("valdir")
    place(ch, (0, 0, 0), rot_z=0)
    retarget(ch, "Excited", 40)
    # big wave: right arm straight up over head, open hand
    aim_bone(ch, "mixamorig:RightArm", (-0.6, -0.2, 0.9))
    aim_bone(ch, "mixamorig:RightForeArm", (0.1, -0.2, 1))
    aim_bone(ch, "mixamorig:RightHand", (-0.1, -0.25, 1))
    # head + neck straight to camera (Excited pose throws it back)
    for b in ("Hips", "Spine", "Spine1", "Spine2", "Neck", "Head"):
        ch["arm"].pose.bones["mixamorig:" + b].rotation_quaternion = (1, 0, 0, 0)
    for pb in ch["arm"].pose.bones:  # open, flat right hand
        if "RightHand" in pb.name and pb.name != "mixamorig:RightHand": pb.rotation_quaternion = (1, 0, 0, 0)
    rot_bone(ch, "mixamorig:Head", (1, 0, 0), -6)  # chin slightly down into lens
    bpy.context.view_layer.update()
    shirt(ch, (0.92, 0.92, 0.9))
    face(ch, {"mouthSmileLeft": 1, "mouthSmileRight": 1, 
              "jawOpen": 0.26, "mouthStretchLeft": 0.8, "mouthStretchRight": 0.8, "mouthUpperUpLeft": 1.0, "mouthUpperUpRight": 1.0, "mouthShrugUpper": 0.4, "mouthLowerDownLeft": 1.0,
              "mouthLowerDownRight": 1.0, "mouthDimpleLeft": 0.6, "mouthDimpleRight": 0.6, "eyeWideLeft": 0.7, "eyeWideRight": 0.7, "browInnerUp": 0.4,
              "browOuterUpLeft": 0.8, "browOuterUpRight": 0.8, "cheekSquintLeft": 0.2, "cheekSquintRight": 0.2})
    global UPDATE, PUSH
    PUSH = 0.08
    def upd(f, u):
        wobble(ch, "mixamorig:RightForeArm", (0.1, -0.2, 1), 0.28, 2.2, f)
        wobble(ch, "mixamorig:RightHand", (-0.1, -0.25, 1), 0.3, 2.2, f)
    UPDATE = upd
    head = bone_world(ch, "mixamorig:Head")
    tgt = head + Vector((0, 0, 0.12))
    camera(head + Vector((-0.02, -0.46, -0.06)), head + Vector((-0.07, 0, 0.17)), lens=22, dof=0.46, fstop=5.6)
    light("AREA", head + Vector((-0.8, -1.2, 0.4)), 25, (1, 0.97, 0.93), target=head, size=1.5)  # soft fill
    render(OUT)


def bbox(root):
    pts = []
    for o in [root] + list(root.children_recursive):
        if o.type == "MESH":
            pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    return (Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))),
            Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts))))


def soft_box(name, dims, loc, mat, bevel=0.06, sub=2):
    o = box(name, dims, loc, mat)
    bm = o.modifiers.new("bev", "BEVEL"); bm.width = bevel; bm.segments = 4
    sm = o.modifiers.new("sub", "SUBSURF"); sm.levels = sm.render_levels = sub
    for poly in o.data.polygons: poly.use_smooth = True
    return o


def shot_bed():
    """Shot 2: night bedroom, Jefferson stands over sleeping Valdir, glowing eyes (theirs ~25-28s)."""
    global EXPO, GLOW; EXPO = -0.3; GLOW = (3.0, 8, 0.3)
    world_hdri(f"{A}/hdri/dikhololo_night.hdr", 0.05)
    wallm = tex_mat("plaster", "painted_plaster_wall", 0.6, tint=(0.35, 0.42, 0.85))
    plane("floor", (6, 6), (0, 0, 0), mat=tex_mat("wood", "wood_floor", 0.8, tint=(0.6, 0.6, 0.75)))
    plane("ceil", (6, 6), (0, 0, 2.6), rot=(math.pi, 0, 0), mat=flat_mat("ceil", (0.02, 0.025, 0.06), 0.9))
    plane("wall_back", (6, 2.6), (0, 2.6, 1.3), rot=(math.pi / 2, 0, 0), mat=wallm)
    plane("wall_front", (6, 2.6), (0, -1.9, 1.3), rot=(-math.pi / 2, 0, 0), mat=wallm)
    plane("wall_left", (6, 2.6), (-1.5, 0, 1.3), rot=(math.pi / 2, 0, math.pi / 2), mat=wallm)
    plane("wall_right", (6, 2.6), (2.3, 0, 1.3), rot=(math.pi / 2, 0, -math.pi / 2), mat=wallm)
    # window behind Jefferson: deep-blue night glass + white frame
    WX = 1.0
    WY = -1.89
    box("win_glass", (1.5, 0.02, 1.25), (WX, WY, 1.5), flat_mat("night", (0.02, 0.05, 0.3), 0.2, emit=(0.08, 0.16, 0.85), strength=1.2))
    fm = flat_mat("frame", (0.75, 0.78, 0.9), 0.5)
    for dx in (-0.75, 0, 0.75): box("mull", (0.05, 0.06, 1.3), (WX + dx, WY + 0.03, 1.5), fm)
    for dz in (-0.63, 0, 0.63): box("tran", (1.55, 0.06, 0.05), (WX, WY + 0.03, 1.5 + dz), fm)
    light("AREA", (WX, WY + 0.25, 1.6), 90, (0.4, 0.5, 1.0), target=(0.3, 1.0, 0.8), size=1.3)  # moonlight
    light("AREA", (-0.6, 2.2, 2.4), 18, (0.35, 0.4, 0.9), target=(0, 1, 0.6), size=2)  # faint blue fill

    # bed: long axis along Y, head end at +Y against the back wall
    bed = model("old_bed_frame", (0, 0, 0), 0)
    mn, mx = bbox(bed)
    print("BED BBOX", mn, mx)
    sx, sy = mx.x - mn.x, mx.y - mn.y
    if sx > sy:  # make it run along Y
        bed.rotation_euler.z = math.pi / 2; bpy.context.view_layer.update(); mn, mx = bbox(bed)
    bed.location += Vector((-(mn.x + mx.x) / 2, 1.5 - mx.y, 0)); bpy.context.view_layer.update()
    mn, mx = bbox(bed)
    cx, top = (mn.x + mx.x) / 2, 0.5
    W, y0, y1 = min(mx.x - mn.x - 0.08, 1.0), mn.y + 0.08, mx.y - 0.12
    soft_box("mattress", (W, y1 - y0, 0.22), (cx, (y0 + y1) / 2, top - 0.11), flat_mat("sheet", (0.55, 0.58, 0.75), 0.8), 0.05)
    soft_box("pillow", (W * 0.7, 0.42, 0.16), (cx, y1 - 0.3, top + 0.08), flat_mat("pillow", (0.62, 0.64, 0.82), 0.8), 0.07)
    model("painted_wooden_nightstand", (mn.x - 0.35, 1.2, 0), 0)

    # Valdir asleep on his back, head on the pillow, blanket to the shoulders
    v = load_char("valdir")
    head_y = y1 - 0.28
    place(v, (cx, head_y - 1.6, top + 0.13), rot=(-math.pi / 2, 0, 0))
    for side, sx_ in (("Left", 1), ("Right", -1)):
        aim_bone(v, f"mixamorig:{side}Arm", (sx_ * 0.12, -1, -0.05))
        aim_bone(v, f"mixamorig:{side}ForeArm", (sx_ * 0.02, -1, -0.12))
    rot_bone(v, "mixamorig:Neck", (1, 0, 0), 12)
    shirt(v, (0.92, 0.92, 0.9))
    face(v, {"eyeBlinkLeft": 1, "eyeBlinkRight": 1, "jawOpen": 0.22, "mouthFunnel": 0.2})
    by1 = head_y - 0.3
    soft_box("blanket", (W + 0.1, by1 - y0 + 0.05, 0.42), (cx, (y0 + by1) / 2, top + 0.13),
             flat_mat("blanket", (0.05, 0.07, 0.18), 0.95), 0.12, 3)

    # Jefferson standing beside the bed, glowing eyes, staring down at him
    j = load_char("jefferson")
    retarget(j, "Idle", 30)
    place(j, (cx + 0.75, head_y - 0.75, 0), rot_z=math.radians(-153))
    for side, sx_ in (("Left", 1), ("Right", -1)):
        aim_bone(j, f"mixamorig:{side}Arm", (sx_ * 0.12, 0.05, -1))
        aim_bone(j, f"mixamorig:{side}ForeArm", (sx_ * 0.04, -0.12, -1))
        aim_bone(j, f"mixamorig:{side}Hand", (sx_ * 0.02, -0.05, -1))
    rot_bone(j, "mixamorig:Head", (1, 0, 0), 20)
    shirt(j, (0.95, 0.68, 0.05))
    glow_eyes(j, 80)
    face(j, {"eyeWideLeft": 0.5, "eyeWideRight": 0.5, "jawOpen": 0.06})
    global UPDATE, PUSH
    PUSH = 0.1
    gm = [m for m in bpy.data.materials if m.name.startswith("glow")]
    def upd(f, u):
        k = min(1.0, max(0.0, (u - 0.15) / 0.35))
        for m in gm: m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.3 + 80 * k * k
    UPDATE = upd
    bpy.context.view_layer.update()
    jh = bone_world(j, "mixamorig:Head")
    print("DBG vroot", v["root"].name, v["root"].location[:], "vhead", bone_world(v, "mixamorig:Head"), "jroot", j["root"].name, "jhead", jh, "head_y", head_y, "top", top)
    light("SPOT", jh + Vector((-0.5, 0.9, -0.3)), 6, (0.55, 0.6, 1.0), target=jh, spot=25)  # cold rim on face
    light("POINT", jh + Vector((0, 0, 0.02)) + (Vector((cx, head_y, 1.0)) - jh).normalized() * 0.18, 0.35, (0.8, 0.88, 1.0))  # glow spill

    camera((cx - 0.12, head_y + 0.5, 1.05), (cx + 0.45, head_y - 0.9, 0.98), lens=20, dof=1.4, fstop=4)
    render(OUT)


exec(open(ROOT + "/tools/bl/ep02.py").read())
exec(open(ROOT + "/tools/bl/ep03.py").read())
exec(open(ROOT + "/tools/bl/ep04.py").read())
exec(open(ROOT + "/tools/bl/ep05.py").read())
exec(open(ROOT + "/tools/bl/ep06.py").read())
exec(open(ROOT + "/tools/bl/ep07.py").read())
exec(open(ROOT + "/tools/bl/ep08.py").read())
exec(open(ROOT + "/tools/bl/ep09.py").read())
exec(open(ROOT + "/tools/bl/ep10.py").read())
exec(open(ROOT + "/tools/bl/ep11.py").read())
exec(open(ROOT + "/tools/bl/ep12.py").read())
exec(open(ROOT + "/tools/bl/ep13.py").read())
exec(open(ROOT + "/tools/bl/ep14.py").read())
exec(open(ROOT + "/tools/bl/ep15.py").read())
exec(open(ROOT + "/tools/bl/ep16.py").read())
exec(open(ROOT + "/tools/bl/ep17.py").read())
exec(open(ROOT + "/tools/bl/ep18.py").read())
exec(open(ROOT + "/tools/bl/ep19.py").read())
exec(open(ROOT + "/tools/bl/ep20.py").read())
exec(open(ROOT + "/tools/bl/ep21.py").read())
exec(open(ROOT + "/tools/bl/ep22.py").read())
exec(open(ROOT + "/tools/bl/ep23.py").read())
exec(open(ROOT + "/tools/bl/ep24.py").read())
exec(open(ROOT + "/tools/bl/ep25.py").read())
exec(open(ROOT + "/tools/bl/ep26.py").read())
exec(open(ROOT + "/tools/bl/ep27.py").read())
exec(open(ROOT + "/tools/bl/ep28.py").read())
SHOTS = {"grin": shot_grin, "bed": shot_bed, "s01": shot_grin, "s15": shot_bed}
SHOTS.update({k[5:]: v for k, v in globals().items() if k.startswith(("shot_s", "shot_e", "shot_c", "shot_w", "shot_p", "shot_l", "shot_b", "shot_j", "shot_m", "shot_f", "shot_g", "shot_h", "shot_i", "shot_k", "shot_n", "shot_q", "shot_r", "shot_t", "shot_u", "shot_v", "shot_y", "shot_z", "shot_x", "shot_a", "shot_d", "shot_o"))})
SHOTS[SHOT]()
