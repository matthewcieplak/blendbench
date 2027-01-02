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
from functions.utils import bpy_from_pydata

def _wing(name, sides, sections, orientation, draw_ribs=False, draw_spars=False, draw_faces=True, symmetrical=False, tube_radius=0.001):

    #generate fuselage
    n = 0
    objects = []
    airfoils = []
    edges = []
    spars = []
    faces = []

    for section in sections:
        s_name = f"{name}_s{n}"
        # print(s_name)
        airfoil = _airfoil(section[0], section[1], section[2], section[3], section[4], sections=sides)
        airfoils.extend(airfoil)
        # airfoil = _airfoil(f"wing_section_section_{n}", section, seg=P["fuselage"]["sides"])
        # print(section[0])
        if draw_ribs:
            for i in range (sides):
                if symmetrical:
                    idx = n * sides * 2 + i
                    edges.append([idx,idx+1]) #draw top
                    if (i == sides-1):
                        z=1
                        edges.append([idx+sides, idx-i]) #connect last point to first point in rib
                    else:
                        edges.append([idx+sides,idx+sides+1]) # draw bottom
                else:
                    idx = n*sides+1
                    edges.append([idx,idx+1])

        #draw spars and faces
        if n > 0:
            for i in range (sides+1):
                if symmetrical:
                    idx = n * sides * 2 + i
                    idx_prev = (n-1) * sides * 2 + i
                    spars.append([idx, idx_prev]) #draw top
                    if i < sides:
                        faces.append([idx,idx+1,idx_prev+1,idx_prev]) #draw top face
                        if i == sides-1:
                            faces.append([idx+sides,idx-sides+1,idx_prev-sides+1, idx_prev+sides]) #final bottom face
                        else:
                            faces.append([idx+sides,idx+sides+1,idx_prev+sides+1,idx_prev+sides]) #bottom face
                    if i > 0 and i < sides:
                        spars.append([idx+sides, idx_prev+sides]) #draw bottom spars
                else:
                    idx = n*sides+1
                    spars.append([idx,idx+1])

            if symmetrical and n==len(sections):
                z=2
                #draw final flat face enclosing wingtip
                    # faces.append



        # #draw faces
        # for i in range (sides+1):
        #     faces.append([i,i+1,i+sides+1,i+sides])


        n = n + 1


    if (draw_ribs):
        b_section_rib = bpy.data.meshes.new(f"{name}_ribs")
        b_section_rib.from_pydata(airfoils, edges, [], shade_flat=False)
        ob_rib = bpy.data.objects.new(f"{s_name}_ribs", b_section_rib)
        objects.append(ob_rib)

    if (draw_spars):
        b_section_spar = bpy.data.meshes.new(f"{name}_spars")
        b_section_spar.from_pydata(airfoils, spars, [], shade_flat=False)
        ob_spar = bpy.data.objects.new(f"{name}_spars", b_section_spar)
        objects.append(ob_spar)

    if (draw_faces):
        b_section_faces  = bpy.data.meshes.new(f"{name}_faces")
        bpy_from_pydata(b_section_faces, airfoils, [], faces, shade_flat=True)
        # b_section_faces.from_pydata()
        ob_faces = bpy.data.objects.new(f"fuselage_section_{n}", b_section_faces)
        objects.append(ob_faces)

#     if draw_spars:
#         verts = []
#         edges = []
#         for i in range (sides):
#             if (i < sides):
#                 verts.append = airfoils[i][i]
#                 edges.append([i,i+1])
#             if symmetrical:
#                 if (i == sides-1):
#                     edges.append([i+sides,0])
#                 else:
#                     edges.append([i+sides,i+sides+1])
#
#         b_section_ribs = bpy.data.meshes.new(f"{s_name}")
#         b_section_ribs.from_pydata(airfoil, edges, [], shade_flat=False)
#         ob = bpy.data.objects.new(f"{s_name}", b_section_ribs)
#         ribs.append(ob)


        # b_section_lines.from_pydata(verts, chord_edges, [], shade_flat=True)
        # print(airfoil)

        # b_section_points = bpy.data.meshes.new(f"airfoil_points")
        # b_section_points.from_pydata(airfoil, [], [], shade_flat=True)
        # ob = bpy.data.objects.new(f"airfoil_points_{n}", b_section_points)



    return objects
