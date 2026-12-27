#returns a ring of vertices centered around a point
# center: vertex(0,0,0) at ring centroid
# axis_u: vector across the ring (X)
# axis_v: vector across the ring (Y)
# r: ring radius
# seg: number of segments
import math
from mathutils import Vector

def _ring(center, axis_u, axis_v, r, seg):
    return [center + (axis_u * math.cos(t) + axis_v * math.sin(t)) * r
            for t in (2 * math.pi * i / seg for i in range(seg))]
