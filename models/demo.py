import os
import sys
import bpy
from enum import Enum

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
        "sides" : 4, #rectangle or n-sided cylinder
        "sections" : [ #stations along fuselage, zed position, width, height, type
            [0.0, 1.5, 1.0, FuselageTypes.NACELLE],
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
    collection = bpy.data.collections.new(COLL)
for part in list(collection.objects):
    bpy.data.objects.remove(part, do_unlink=True)

#generate fuselage
n = 0
for section in P["fuselage"]["sections"]:


    b_section = bpy.ops.mesh.primitive_cylinder_add(
        radius=section[0],
        depth=section[2],
        vertices=P["fuselage"]["sides"],
        rotation=[0.0, -1.0,0.0],
        location=[0.0, 0.0, section[2]]
    )
    n = n+1
