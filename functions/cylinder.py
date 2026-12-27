#returns a cylinder made by connecting 2 rings
# verts: list of vertices [[0,1,2],[3,4,5]]
# sections: integer number of faces 6
# closed boolean: whether face is drawn at either end
import bpy
from functions.ring import _ring
from mathutils import Vector
import math

def _cylinder(name, section, section_next, seg=4, draw_faces=True, closed=False,phase=1.0):

    center = Vector((0.0, -section[0], 0.0))
    axis_u = Vector((section[1]/2.0, 0.0, 0.0))
    axis_v = Vector((0.0, 0.0, section[2]/2.0))
    _phase  = phase * math.pi / seg
    radius = 1.0 / math.cos(_phase)  #compensate width/height for phase adjustment
    verts1 = _ring(center, axis_u, axis_v, radius, seg, _phase)

    center_n = Vector((0.0, -section_next[0], 0.0))
    axis_u_n = Vector((section_next[1]/2.0, 0.0, 0.0))
    axis_v_n = Vector((0.0, 0.0, section_next[2]/2.0))
    verts2 = _ring(center_n, axis_u_n, axis_v_n, radius, seg, _phase)

    verts = verts1+verts2

    faces = []
    edges = []

    for i in range(seg+1):
        if (i+1 < seg):
            faces.append([i,i+1,i+seg+1,i+seg])
            edges.append([i,i+1]) #ring 1
            edges.append([i+seg,i+seg+1]) #ring 2
        if i==0 or i==seg:
            edges.append([i,i+seg-1]) #close rings
        if i==seg:
            faces.append([0,i,i+seg-1,seg-1])

    # print(faces)
    # print(edges)

    if draw_faces:
        b_section_faces  = bpy.data.meshes.new(f"{name}_faces")
        b_section_faces.from_pydata(verts, [], faces, shade_flat=True)
        return b_section_faces
    else:
        #b_section_points.from_pydata(verts, [], [], shade_flat=True)
        #b_section_points = bpy.data.meshes.new(f"{name}_points")

        b_section_lines  = bpy.data.meshes.new(f"{name}_lines")
        b_section_lines.from_pydata(verts, edges, [], shade_flat=True)
        return b_section_lines
