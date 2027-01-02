import bpy

def bpy_from_pydata(mesh, verts, edges, faces, **kwargs):
    for edge in edges:
        for vert in edge:
            if vert < 0:
                raise Exception(f"Invalid edge vertex index {vert} in from_pydata!")
                return False

    for face in faces:
        for vert in face:
            if vert < 0:
                raise Exception(f"Invalid face vertex index {vert} in from_pydata!")
                return False

    return mesh.from_pydata(verts, edges, faces, kwargs)
