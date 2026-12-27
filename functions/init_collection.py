import bpy

#instantiate or reset top-level part collection
def init_collection(name):
    collection = bpy.data.collections.get(name)
    n_parts, n_mesh, n_curve = (0,0,0)

    if collection is None:
        print('Initialized collection')
        collection = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(collection)
    else:
        print('Re-initializing collection')

    for part in list(collection.objects):
        data = part.data
        bpy.data.objects.remove(part, do_unlink=True)

        if data is not None and data.users == 0:
            n_parts+=1
            if isinstance(data, bpy.types.Mesh):
                bpy.data.meshes.remove(data)
                n_mesh+=1
            elif isinstance(data, bpy.types.Curve):
                bpy.data.curves.remove(data)
                n_curve+=1

    print(f"Cleaned up {n_parts} parts ({n_mesh} meshes, {n_curve} curves)")
    return collection
