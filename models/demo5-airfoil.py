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

from functions.airfoil import _airfoil
from functions.wing import _wing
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
        "sides" : 5, #rectangle or n-sided cylinder
        "sections" : [ #stations along fuselage: position_x, length, thickness, offset_y, offset_z
            [0.5, 1.1, 0.25, 1.0, 0.2],
            [1.5, 1.2, 0.2,  1.0, 0.2],
            [2.5, 0.9, 0.15, 1.0, 0.3],
            [3.5, 0.5, 0.1,  1.0, 0.4],
            [3.6, 0.2, 0.05,  1.0, 0.5],
            [3.63, 0.05, 0.02,  1.0, 0.56]
        ],
        "orientation" : Vector((0.0,1.0,0.0)),
        "type" : WingTypes.SOLID,
        "draw_ribs" : True,
        "draw_spars" : True,
        "symmetrical" : True
    }
}

steel  = part_material("steel",  (0.10, 0.10, 0.11), metallic=1.0, roughness=0.35)
canvas = part_material("canvas", (0.85, 0.78, 0.62), roughness=0.90)

wing = _wing("wing_1", P["wing"]["sides"], P["wing"]["sections"], P["wing"]["orientation"], draw_spars=P["wing"]["draw_spars"], draw_ribs=P["wing"]["draw_ribs"], symmetrical=P["wing"]["symmetrical"])

for obj in wing:
    collection.objects.link(obj)
    # rib.material.



add_sun('blendbench_sun', (0.5,-0.5,0.8), 2.5)
set_world((0.8,0.4,0.1))
