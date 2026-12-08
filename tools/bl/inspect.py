import bpy,sys
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath="/Users/mattbamber/Work/comedia-br/chars/valdir.glb")
for o in bpy.data.objects:
    print("OBJ",o.type,o.name, len(o.data.shape_keys.key_blocks) if o.type=='MESH' and o.data.shape_keys else '')
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
print("BONES",[b.name for b in arm.data.bones][:70])
print("ACTIONS",[a.name for a in bpy.data.actions])
bpy.ops.import_scene.fbx(filepath="/Users/mattbamber/Work/comedia-br/assets/anims/Excited.fbx")
for o in bpy.data.objects:
    if o.type=='ARMATURE' and o!=arm:
        print("FBXARM",o.name,[b.name for b in o.data.bones][:30], o.animation_data.action.name if o.animation_data else None, o.scale[:])
print("ACTIONS2",[(a.name,a.frame_range[:]) for a in bpy.data.actions])
