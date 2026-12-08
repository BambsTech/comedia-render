import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath="/Users/mattbamber/Work/comedia-br/chars/valdir.glb")
for m in bpy.data.materials:
  if not m.use_nodes: continue
  print("MAT",m.name, m.blend_method if hasattr(m,'blend_method') else '', m.surface_render_method)
  for n in m.node_tree.nodes:
    extra = n.image.name+" "+str(n.image.size[:])+" "+n.image.colorspace_settings.name if n.type=='TEX_IMAGE' and n.image else ''
    print("   ",n.type,n.name,extra,[ (l.from_socket.name,l.to_node.name,l.to_socket.name) for o in n.outputs for l in o.links])
for o in bpy.data.objects:
  if o.type=='MESH': print("UV",o.name,[u.name for u in o.data.uv_layers])
