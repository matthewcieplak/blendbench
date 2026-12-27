import bpy

#instantiate or reset top-level part collection
def init_collection(name):
    collection = bpy.data.collections.get(name)

    if collection is None:
        print('Initialized collection')
        collection = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(collection)
    for part in list(collection.objects):
        print(f"removing {part}")

        data = part.data
        bpy.data.objects.remove(part, do_unlink=True)
        if data is not None and data.users == 0:
            if isinstance(data, bpy.types.Mesh):
                bpy.data.meshes.remove(data)
            elif isinstance(data, bpy.types.Curve):
                bpy.data.curves.remove(data)
    return collection
