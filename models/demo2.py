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
from functions.cylinder import _cylinder

class FuselageTypes(Enum):
    SOLID = 1
    HOLLOW = 2
    NACELLE = 3
    OPEN_TOP = 4
    OPEN_BOTTOM = 5
#top level craft parameters
P = {
    "fuselage" : {
        "sides" : 16, #rectangle or n-sided cylinder
        "sections" : [ #stations along fuselage, zed position, width, height, type
            [0.0, 2.0, 1.2, FuselageTypes.NACELLE],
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

    cylinder = _cylinder(f"fuselage_section_{n}", section, section_next, seg=P["fuselage"]["sides"], draw_faces=True)

    ob = bpy.data.objects.new(f"fuselage_section_{n}", cylinder)
    collection.objects.link(ob)


    n = n+1
