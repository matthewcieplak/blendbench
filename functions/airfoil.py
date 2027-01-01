import math
#returns an airfoil shaped symmetrical ring of vertices per NACA 00XX formula
#NACA 00XX formula
# y = 5t[0.2959 * sqrt(x) - 0.1250 x - 0.3516x^2 + [.2843 x^3 - 0.1015 x^4]]
# where x is horizontal coordinate from leading edge to trailing
# and t = thickness (0.15 = 15% ratio thickness to length)
#
# length: distance from leading edge to trailing
# thickness: thickest part of wing
# position_x: distance from centerline
# offset_y: vertical position, altitude
# offset_x: leading edge offset from zero
#
def _airfoil(position_x, length, thickness, offset_y, offset_z, sections=4):
    verts = []
    verts2 = []
    for s in range(sections+1):
        # z = s * 1.0 /(sections) #x in the formula
        z = math.pow(s * 1.0 / sections, 2)
        y = 5 * thickness * (0.2959 * math.sqrt(z) - 0.1250 * z - 0.3516 * math.pow(z,2) + 0.2843 * math.pow(z,3) - 0.1015 * math.pow(z,4))
        verts.append( [z*length + offset_z, position_x, y+offset_y,]);
        if not (s == 0 or s==sections):
            verts2.append([z*length + offset_z, position_x, -y+offset_y,]); #todo skip first and last vertex in bottom foil, make optional

    verts2.reverse()
    # verts.append(verts2)
    verts.extend(verts2)
    return verts

# 1__2__3__4
