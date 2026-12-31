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
from functions.cylinder import _cylinder, CylinderTypes
from functions.airfoil import _airfoil
# from functions.wing import _wing
from functions.init_collection import init_collection
from materials.material import part_material
from functions.sun import add_sun, set_world

#name of the model - all parts in this collection will be deleted and re-generated
COLL = "blendbench_demo"
collection = init_collection(COLL)


class WingTypes(Enum):
    SOLID = 1
    FRAME = 2
    OPEN_BOTTOM = 5
#top level craft parameters
P = {
    "wing" : {
        "sides" : 8, #rectangle or n-sided cylinder
        "sections" : [ #stations along fuselage: position_x, length, thickness, offset_y, offset_z, type
            [0.5, 1.1, 0.25, 1.0, 0.2],
            [1.5, 1.2, 0.2,  1.0, 0.2],
            [2.5, 0.9, 0.15, 1.0, 0.3],
            [3.5, 0.5, 0.1,  1.0, 0.4]
        ],
        "orientation" : Vector((0.0,1.0,0.0)),
        "type" : WingTypes.SOLID,
        "draw_ribs" : True,
        "draw_spars" : True
    }
}

steel  = part_material("steel",  (0.10, 0.10, 0.11), metallic=1.0, roughness=0.35)
canvas = part_material("canvas", (0.85, 0.78, 0.62), roughness=0.90)

#generate fuselage
n = 0
for section in P["wing"]["sections"]:
    name = f"wing_section_{n}"

    airfoil = _airfoil(section[0], section[1], section[2], section[3], section[4], sections=P["wing"]["sides"])
    # airfoil = _airfoil(f"wing_section_section_{n}", section, seg=P["fuselage"]["sides"])

    if P["wing"]["draw_ribs"]:
        edges = []
        num_sides = P["wing"]["sides"]
        for i in range (num_sides):
            if (i < num_sides):
                edges.append([i,i+1])
            if P["wing"]["type"] == WingTypes.SOLID:
                if (i == num_sides-1):
                    edges.append([i+num_sides,0])
                    print(i)
                else:
                    # print(i)
                    edges.append([i+num_sides,i+num_sides+1])



        print(edges)
        b_section_ribs = bpy.data.meshes.new(f"{name}_ribs")
        b_section_ribs.from_pydata(airfoil, edges, [], shade_flat=True)
        ob = bpy.data.objects.new(f"{name}_ribs", b_section_ribs)
        collection.objects.link(ob)

        print('excess')
    # b_section_lines.from_pydata(verts, chord_edges, [], shade_flat=True)
    # print(airfoil)

    b_section_points = bpy.data.meshes.new(f"airfoil_points")
    b_section_points.from_pydata(airfoil, [], [], shade_flat=True)
    ob = bpy.data.objects.new(f"airfoil_points_{n}", b_section_points)
    # ob.data.materials.append(steel)
    collection.objects.link(ob)


    n = n+1



add_sun('blendbench_sun', (0.5,-0.5,0.8), 2.5)
set_world((0.8,0.4,0.1))
