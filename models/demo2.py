import os
import sys
import bpy
from enum import Enum
import math
from mathutils import Vector

#since this file is run from an exec() in side blender scripts, need to locate the root for libraries
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from functions.ring import _ring

class FuselageTypes(Enum):
    SOLID = 1
    HOLLOW = 2
    NACELLE = 3
    OPEN_TOP = 4
    OPEN_BOTTOM = 5

#top level craft parameters
P = {
    "fuselage" : {
        "sides" : 8, #rectangle or n-sided cylinder
        "sections" : [ #stations along fuselage, zed position, width, height, type
            [0.0, 3.0, 1.2, FuselageTypes.NACELLE],
            [2.0, 1.5, 1.0, FuselageTypes.OPEN_TOP],
            [4.0, 0.75, 0.5, FuselageTypes.HOLLOW],
            [4.75, 0.3, 0.2, FuselageTypes.SOLID]
        ]
    }
}


#name of the model - all parts in this collection will be deleted and re-generated
COLL = "blendbench_demo"



#instantiate or reset top-level part collection
collection = bpy.data.collections.get(COLL)

if collection is None:
    print('adding collection')
    collection = bpy.data.collections.new(COLL)
    bpy.context.scene.collection.children.link(collection)
for part in list(collection.objects):
    print(f"removed {part}")
    bpy.data.objects.remove(part, do_unlink=True)

#generate fuselage
n = 0
for section in P["fuselage"]["sections"]:
    if len(P["fuselage"]["sections"]) <= n+1:
        continue

    section_next = P["fuselage"]["sections"][n+1]

    b_section_points = bpy.data.meshes.new(f"fuselage_section_{n}_points")
    b_section_lines  = bpy.data.meshes.new(f"fuselage_section_{n}_lines")
    b_section_faces  = bpy.data.meshes.new(f"fuselage_section_{n}_faces")
    # def _ring(self, center, axis_u, axis_v, r, seg):
    center = Vector((0.0, -section[0], 0.0))
    axis_u = Vector((section[1]/2.0, 0.0, 0.0))
    axis_v = Vector((0.0, 0.0, section[2]/2.0))
    radius = 1.0
    seg = P["fuselage"]["sides"]
    verts1 = _ring(center, axis_u, axis_v, radius, seg)

    center_n = Vector((0.0, -section_next[0], 0.0))
    axis_u_n = Vector((section_next[1]/2.0, 0.0, 0.0))
    axis_v_n = Vector((0.0, 0.0, section_next[2]/2.0))
    radius = 1.0
    seg = P["fuselage"]["sides"]
    verts2 = _ring(center_n, axis_u_n, axis_v_n, radius, seg)

    verts = verts1+verts2
    #print(verts)
    # from_pydata(vertices, edges, faces, shade_flat=True)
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
    print(edges)

    #draw points
    b_section_points.from_pydata(verts, [], [], shade_flat=True)
    ob2 = bpy.data.objects.new(f"fuselage_section_{n}_points", b_section_points)
    collection.objects.link(ob2)

    #draw lines
    b_section_lines.from_pydata(verts, edges, [], shade_flat=True)
    ob = bpy.data.objects.new(f"fuselage_section_{n}_lines", b_section_lines)
    collection.objects.link(ob)

    #draw points
    b_section_faces.from_pydata(verts, [], faces, shade_flat=True)
    ob3 = bpy.data.objects.new(f"fuselage_section_{n}_faces", b_section_faces)
    #ob3.data.materials.append(canvas)
    collection.objects.link(ob3)



    # [[n,n+1,n+seg+1,n+]]

    n = n+1
