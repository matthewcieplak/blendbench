### blendgen/reloader.py - run inside blender scripting tab, then alt+A
### set TARGET to watch model_name.py,  re-run on save
### run stop_reloader() in script console to halt
### launch blender via terminal to debug
import os
import sys
import types
import bpy
TARGET = os.path.abspath("/home/extralife/Games/blendbench/models/demo.py")
STATE = "blendbench_reloader"
mod = sys.modules.setdefault(STATE, types.ModuleType(STATE))

_mtime = [0.0]

def log(msg=""):
    print(f"[blender_reloader.py] {msg}")

log("init")

def _tick():
    try:
        mtime = os.path.getmtime(TARGET)
        if mtime != _mtime[0]:
            _mtime[0] = mtime
            namespace = {"__file__": TARGET, "__name__": "__main__"}
            log(f"opening {TARGET}")
            with open(TARGET) as f:
                exec(compile(f.read(), TARGET, "exec"), namespace)
    except Exception as e:
        log(f"error: {e!r}")
    return 1.0

def stop_reloader():
    try:
        bpy.app.timers.unregister(mod.tick)
    except Exception:
        log("no previous scripts to stop")
    mod.tick = None
    log("stopped")

stop_reloader() # halt other instance
mod.mtime = 0.0
mod.tick = _tick
bpy.app.timers.register(_tick, first_interval=0.5, persistent=True)
log(f"watching {TARGET}")
_tick()
