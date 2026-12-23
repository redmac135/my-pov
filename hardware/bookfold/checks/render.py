"""Renders the README pictures and the wiring layout from the exports.

    pip install pyvista cairocffi numpy trimesh manifold3d
    python render.py
"""
import os, math
import numpy as np, pyvista as pv, cairocffi as cairo
import geometry as g

OUT = os.path.join(g.HERE, "..", "images", "final")
pv.OFF_SCREEN = True
pv.global_theme.allow_empty_mesh = True
FRAME, PROP = "#4a4e55", "#e9ecef"
COL = {"spine": FRAME, "shelf": "#6b7280", "lid": "#5a5f67", "hatch": "#7b828c", "pins": "#c9a227", "pi": "#2e7d32", "fc": "#1f2937",
       "battery": "#3b82f6", "xt30": "#facc15", "gps_compass": "#d6cbb4", "floor_sensor": "#0f766e", "camera": "#166534",
       "status_led": "#ffffff", "power_switch": "#b45309", "bec": "#7c3aed", "receiver": "#db2777", "capacitor": "#0ea5e9", "slide_switch": "#ef4444"}


def poly(m):
    t = g.to_trimesh(m)
    return pv.PolyData(np.asarray(t.vertices, float), np.c_[np.full(len(t.faces), 3), t.faces].ravel())


FIXED = {k: poly(v) for k, v in dict(g.printed(), pins=g.pins()).items()}
FIXED.update({k: poly(v[0]) for k, v in g.bought().items()})
POD, MOT = g.pod_part(), [g.motor_in_pod(41), g.motor_in_pod(127)]


def scene(deg=0, hide=(), size=(1800, 1100), pods=True, bg=True):
    p = pv.Plotter(off_screen=True, window_size=size, lighting="three lights")
    p.set_background("#f3f4f6" if bg else "white", top="white" if bg else None)
    items = [(m, COL[k]) for k, m in FIXED.items() if k not in hide]
    if pods:
        for s in (1, 2):
            items.append((poly(g.fold(g.place(POD, s), s, deg)), FRAME))
            items += [(poly(g.fold(g.place(m, s), s, deg)), PROP) for m in MOT]
    for m, c in items:
        p.add_mesh(m, color=c, smooth_shading=False, ambient=0.25, diffuse=0.75, specular=0.1)
        e = m.clean().extract_feature_edges(35, boundary_edges=False, non_manifold_edges=False)
        if e.n_points:
            p.add_mesh(e, color="#15171a", line_width=1.4)
    p.enable_anti_aliasing("ssaa")
    return p


def shoot(name, view, up=(0, 1, 0), centre=(0, 0, 0), scale=None, zoom=1.25, **kw):
    p = scene(**kw)
    c = np.array(centre, float)
    p.camera_position = [tuple(c + 700 * np.array(view) / np.linalg.norm(view)), tuple(c), up]
    p.enable_parallel_projection()
    if scale:
        p.camera.parallel_scale = scale
    else:
        p.reset_camera(); p.camera.zoom(zoom)
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    p.screenshot(path); p.close()
    return path


ISO = (0.9, 0.75, 0.85)
if __name__ == "__main__":
    shoot("bookfold_assembly_isometric.png", ISO)
    shoot("bookfold_assembly_top.png", (0, 1, 0), up=(0, 0, -1))
    shoot("bookfold_assembly_bottom.png", (0, -1, 0), up=(0, 0, 1))
    shoot("bookfold_assembly_front.png", (1, 0, 0))
    shoot("bookfold_assembly_right.png", (0, 0, 1))
    shoot("half_folded/bookfold_assembly_isometric.png", ISO, deg=45)
    shoot("closed/bookfold_assembly_isometric.png", ISO, deg=90, zoom=1.05)
    shoot("closed/bookfold_assembly_front.png", (1, 0, 0), deg=90)
    shoot("lid_off/bookfold_assembly_isometric.png", (0.75, 1.0, 0.65), hide=("lid", "hatch"))
    shoot("lid_off/bookfold_assembly_top.png", (0, 1, 0), up=(0, 0, -1), hide=("lid", "hatch"))
    shoot("lid_off/spine_inside.png", (-0.55, 1.0, 0.75), hide=("lid", "hatch"), pods=False, zoom=1.35)
