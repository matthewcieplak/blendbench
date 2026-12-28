#convenience script for setting up lighting in blender

import bpy
from mathutils import Vector

def add_sun(name, direction, brightness=3.0):
    cleanup_old_lights(name)
    sun = bpy.data.lights.new(name, type="SUN")
    sun.energy = brightness
    sun_obj = bpy.data.objects.new(name, object_data=sun)
    sun_obj.rotation_euler = Vector(direction).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.collection.objects.link(sun_obj)
    return sun_obj

def set_world(color, strength=1.0):
    world = bpy.data.worlds.get("dusk") or bpy.data.worlds.new("dusk")  # reuse
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    if (bg):
        bg.inputs[0].default_value = (*color, 1.0)
        bg.inputs[1].default_value = strength
        bpy.context.scene.world = world

def cleanup_old_lights(name):
    old = bpy.data.objects.get(name)
    if old:
        old_data = old.data
        bpy.data.objects.remove(old, do_unlink=True)
        if old_data and old_data.users == 0:
            bpy.data.lights.remove(old_data)
