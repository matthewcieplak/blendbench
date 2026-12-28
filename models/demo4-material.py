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
from functions.init_collection import init_collection
from materials.material import part_material
from functions.sun import add_sun, set_world

#name of the model - all parts in this collection will be deleted and re-generated
COLL = "blendbench_demo"
collection = init_collection(COLL)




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

            [1.2, 1.0, 1.0, FuselageTypes.HOLLOW],
            [2.0, 1.2, 1.0, FuselageTypes.SOLID],
            [4.0, 1.5, 1.8, FuselageTypes.SOLID],
            [5.0, 1.5, 1.8, FuselageTypes.SOLID],
            [6.0, 1.2, 1.5, FuselageTypes.HOLLOW],
            [8.0, 0.5, 0.8, FuselageTypes.HOLLOW],
            [8.2, 0.2, 0.2, FuselageTypes.SOLID]
        ]
    }
}

steel  = part_material("steel",  (0.10, 0.10, 0.11), metallic=1.0, roughness=0.35)
canvas = part_material("canvas", (0.85, 0.78, 0.62), roughness=0.90)

#generate fuselage
n = 0
for section in P["fuselage"]["sections"]:
    if len(P["fuselage"]["sections"]) <= n+1:
        continue

    section_next = P["fuselage"]["sections"][n+1]


    if section[3] == FuselageTypes.HOLLOW:
        tubes = _cylinder(f"fuselage_section_{n}", section, section_next, seg=P["fuselage"]["sides"], draw_faces=False, cylinder_type=CylinderTypes.TRUSS,tube_radius=0.02)
        for tube in tubes:
            ob = bpy.data.objects.new(f"{tube.name}", tube)
            ob.data.materials.append(steel)
            collection.objects.link(ob)
    else:
        cylinder = _cylinder(f"fuselage_section_{n}", section, section_next, seg=P["fuselage"]["sides"], draw_faces=True, cylinder_type=CylinderTypes.SOLID)
        ob = bpy.data.objects.new(f"fuselage_section_{n}", cylinder)
        ob.data.materials.append(canvas)
        collection.objects.link(ob)


    n = n+1



add_sun('blendbench_sun', (0.5,-0.5,0.8), 2.5)
set_world((0.8,0.4,0.1))
