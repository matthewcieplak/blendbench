# returns a wing made of airfoil sections
# name: object name for blender
# sides: number of faces subdivided on top of the foil
# sections: List of section parameters [position_x, length, thickness, offset_y, offset_z]
# orientation: Vector() describing root to wingtip axis #TODO - implement
# draw_ribs=True: whether airfoil points are connected with line segments (or tubes?)
# draw_spars=True: whether airfoils are drawn connected laterally
# symmetrical=False: whether to enclose the bottom surface
# tube_radius: how thick to make the tubes drawn for ribs and spars
import bpy
import math
from mathutils import Vector
from enum import Enum
from functions.tube import _tube
from functions.airfoil import _airfoil

def _wing(name, sides, sections, orientation, draw_ribs=True, draw_spars=True, symmetrical=False, tube_radius=0.001):

    #generate fuselage
    n = 0
    ribs = []

    for section in sections:
        s_name = f"{name}_s{n}"
        print(s_name)
        airfoil = _airfoil(section[0], section[1], section[2], section[3], section[4], sections=sides)
        # airfoil = _airfoil(f"wing_section_section_{n}", section, seg=P["fuselage"]["sides"])
        print(section[0])
        if draw_ribs:
            edges = []
            for i in range (sides):
                if (i < sides):
                    edges.append([i,i+1])
                if symmetrical:
                    if (i == sides-1):
                        edges.append([i+sides,0])
                    else:
                        edges.append([i+sides,i+sides+1])

            b_section_ribs = bpy.data.meshes.new(f"{s_name}")
            b_section_ribs.from_pydata(airfoil, edges, [], shade_flat=False)
            ob = bpy.data.objects.new(f"{s_name}", b_section_ribs)
            ribs.append(ob)


        # b_section_lines.from_pydata(verts, chord_edges, [], shade_flat=True)
        # print(airfoil)

        # b_section_points = bpy.data.meshes.new(f"airfoil_points")
        # b_section_points.from_pydata(airfoil, [], [], shade_flat=True)
        # ob = bpy.data.objects.new(f"airfoil_points_{n}", b_section_points)

        n = n+1

    return ribs
