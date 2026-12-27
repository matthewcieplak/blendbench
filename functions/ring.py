#returns a ring of vertices centered around a point
# center: vertex(0,0,0) at ring centroid
# axis_u: vector across the ring (X)
# axis_v: vector across the ring (Y)
# r: ring radius
# seg: number of segments
import math

def _ring(center, axis_u, axis_v, r, seg):
    return [
        (
            center[0] + r * (axis_u[0] * math.cos(t) + axis_v[0] * math.sin(t)),
            center[1] + r * (axis_u[1] * math.cos(t) + axis_v[1] * math.sin(t)),
            center[2] + r * (axis_u[2] * math.cos(t) + axis_v[2] * math.sin(t)),
        )
        for t in (2 * math.pi * i / seg for i in range(seg))
    ]
