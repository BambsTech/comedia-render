import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath="/Users/mattbamber/Work/comedia-br/chars/valdir.glb")
h=bpy.data.objects['Human']
print("KEYS",[k.name for k in h.data.shape_keys.key_blocks])
for o in bpy.data.objects:
  if o.type=='MESH': print("MAT",o.name,[m.name for m in o.data.materials], [round(v,2) for v in o.dimensions])
arm=bpy.data.objects['Human.rig']; print("ARM",arm.matrix_world.to_euler(), arm.scale[:], arm.data.bones['mixamorig:Head'].head_local, arm.data.bones['mixamorig:Hips'].head_local)
