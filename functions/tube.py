#returns a curved tube between 2 points
# start: vertex(0,0,0) at start
# end: vertex(1,1,1) at end
# radius: tube thickness - 0.01 for cables, 0.15 for truss

import bpy
from mathutils import Vector

def _tube(name, start, end, radius=0.1, resolution=4, overlap=0.0):
    start, end = Vector(start), Vector(end)
    d = end - start
    if overlap > 0.0 and d.length > 1e-9:
        d = d.normalized()
        start = start - d * overlap   # reach past the joints; the caps end up
        end = end + d * overlap       # buried inside the neighboring tubes

    curve = bpy.data.curves.new(name, type="CURVE")
    curve.dimensions= "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = resolution
    curve.use_fill_caps = True

    splines = curve.splines.new("POLY")
    splines.points.add(1)
    splines.points[0].co = (*start, 1.0)
    splines.points[1].co = (*end, 1.0)

    return curve
