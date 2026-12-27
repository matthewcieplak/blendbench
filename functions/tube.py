#returns a curved tube between 2 points
# start: vertex(0,0,0) at start
# end: vertex(1,1,1) at end
# radius: tube thickness - 0.01 for cables, 0.15 for truss

import bpy
from mathutils import Vector

def _tube(name, start, end, radius=0.1, resolution=4):
    curve = bpy.data.curves.new(name, type="CURVE")
    curve.dimensions= "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = resolution
    curve.use_fill_caps = True

    splines = curve.splines.new("POLY")
    splines.points.add(1)
    splines.points[0].co = (*Vector(start), 1.0)
    splines.points[1].co = (*Vector(end), 1.0)

    return curve
