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


    b_section = bpy.data.meshes.new(f"fuselage_section_{n}")
    # def _ring(self, center, axis_u, axis_v, r, seg):
    center = (0.0, 0.0, section[0])
    axis_u = (section[1],0,0)
    axis_v = (section[2],1,0)
    radius = 1.0,
    seg = P["fuselage"]["sides"]
    verts = _ring(center, axis_u, axis_v, radius, seg)
    # verts = verts.extend(_ring((0.0, 0.0, section[0]+1.0), (section[1],0,0), (section[2],1,0), 1.0, P["fuselage"]["sides"], 4))
    #
    # from_pydata(vertices, edges, faces, shade_flat=True)
    # b_section.from_pydata(verts, [], [(0,1)])


    ob = bpy.data.objects.new(f"fuselage_section_{n}", b_section)
    collection.objects.link(ob)

    n = n+1
