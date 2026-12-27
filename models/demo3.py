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
            [0.0, 1.8, 1.2, FuselageTypes.HOLLOW],
            [2.0, 1.5, 1.0, FuselageTypes.OPEN_TOP],
            [4.0, 0.75, 0.5, FuselageTypes.HOLLOW],
            [4.75, 0.3, 0.2, FuselageTypes.SOLID]
        ]
    }
}

#name of the model - all parts in this collection will be deleted and re-generated
COLL = "blendbench_demo"
collection = init_collection(COLL)

#generate fuselage
n = 0
for section in P["fuselage"]["sections"]:
    if len(P["fuselage"]["sections"]) <= n+1:
        continue

    section_next = P["fuselage"]["sections"][n+1]


    if section[3] == FuselageTypes.HOLLOW:
        tubes = _cylinder(f"fuselage_section_{n}", section, section_next, seg=P["fuselage"]["sides"], draw_faces=False, cylinder_type=CylinderTypes.TRUSS,tube_radius=0.01)
        for tube in tubes:
            ob = bpy.data.objects.new(f"fuselage_section_tube_{n}_{tube.name}", tube)
            collection.objects.link(ob)
    else:
        cylinder = _cylinder(f"fuselage_section_{n}", section, section_next, seg=P["fuselage"]["sides"], draw_faces=True, cylinder_type=CylinderTypes.SOLID)
        ob = bpy.data.objects.new(f"fuselage_section_{n}", cylinder)
        collection.objects.link(ob)


    n = n+1
