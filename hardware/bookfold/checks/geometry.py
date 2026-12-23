"""Book-fold drone geometry, for checking fit, folding and balance without SolidWorks.

Printed parts are the STL exports. Bought parts are simple shapes at datasheet size.
World frame (mm): origin at the spine, x forward, y up, z to the right-hand pod.
Hinge axes run along x at y 0, z +/-26.
"""
import os
import numpy as np, trimesh, manifold3d as M
from manifold3d import Manifold

HERE = os.path.dirname(os.path.abspath(__file__))
EXPORT = os.path.join(HERE, "..", "export")
MESHES = os.path.join(HERE, "meshes")
PETG = 1.27e-3   # g/mm3
BRASS = 8.5e-3


def load(path, corner):
    """STL exports are shifted to start at 0; corner puts the low corner back where it belongs."""
    t = trimesh.load(path)
    t.merge_vertices()
    m = Manifold(M.Mesh(np.asarray(t.vertices, np.float32), np.asarray(t.faces, np.uint32)))
    return m.translate(list(corner))


def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def rod_x(r, x0, x1, y, z):
    return Manifold.cylinder(x1 - x0, r, r, 48).rotate([0, 90, 0]).translate([x0, y, z])


def rod_z(r, z0, z1, x, y):
    return Manifold.cylinder(z1 - z0, r, r, 48).translate([x, y, z0])


def to_trimesh(m):
    g = m.to_mesh()
    return trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts, process=False)


# ---------------- printed parts
def printed():
    e = lambda n: os.path.join(EXPORT, f"bookfold_{n}.STL")
    return {
        "spine": load(e("spine"), (-88, -3.5, -29.5)),
        "shelf": load(e("fc_shelf"), (-86, 12, -23.5)),
        "lid": load(e("lid"), (-88, 28.6, -26)),
        "hatch": load(e("battery_hatch"), (-20.6, 28.0, -18.2)),
    }


def pod_part():
    return load(os.path.join(EXPORT, "bookfold_duct_half.STL"), (-3, 0, -9.4))


def motor_in_pod(x):
    return load(os.path.join(MESHES, "motor.stl"), (-28.15, 0, -37.14)).translate([x, 3.5, 48])


def place(m, side):
    """Pod part coordinates -> world, open (flat). side 1 = +z pod, 2 = -z pod."""
    if side == 1:
        return m.translate([-84, -25, 26])
    return m.rotate([0, 180, 0]).translate([84, -25, -26])


def fold(m, side, deg):
    s = 1 if side == 1 else -1
    return m.translate([0, 0, -26 * s]).rotate([deg * s, 0, 0]).translate([0, 0, 26 * s])


def pins():
    return rod_x(1.19, -88, 88, 0, 26) + rod_x(1.19, -88, 88, 0, -26)


# ---------------- bought parts: name -> (shape, grams)
def camera():
    """Camera Module 3 Wide: local x = down the board, y = across, lens towards -z."""
    c = (box(0, 23.86, 0, 25, 8, 9) + box(9, 19.8, 7.1, 17.9, 3, 8)
         + rod_z(4.4, 2.7, 5, 14.4, 12.5) + rod_z(3.4, 0, 2.8, 14.4, 12.5)
         + box(1.7, 9, 8, 18.2, 6, 8) + box(17.6, 23.5, 1, 24, 9, 11.4))
    for hx in (2, 14.5):
        for hy in (2, 23):
            c -= rod_z(1.1, 7, 12, hx, hy)
    a = np.zeros((3, 4))
    a[:, :3] = [[0, 0, -1], [-1, 0, 0], [0, 1, 0]]
    return c.translate([-14.4, -12.5, 0]).transform(a).rotate([0, 0, -15]).translate([86.9, 12.4, 0])


def bought():
    m = lambda n, c: load(os.path.join(MESHES, n + ".stl"), c)
    return {
        "pi": (m("pi", (-34.5, 0, -15)).translate([-53, 4, 0]), 10.5),
        "fc": (m("fc", (-18.5, -1.3, -18)).rotate([0, 180, 0]).translate([-39, 16.6, 0]), 10),
        "battery": (box(-14, 49, 2.6, 23.6, -15, 15), 70),
        "xt30": (box(-14, 12, 11, 19.5, 17.5, 24), 4),
        "gps_compass": (m("gps", (-11, 0, -11)).translate([63, 20.8, 0]), 7.8),
        "floor_sensor": (box(51.5, 68.5, 1.65, 16.15, -14.65, 14.65), 4.5),
        "camera": (camera(), 4),
        "status_led": (rod_x(4.55, 85.4, 86.38, 15, 18) + box(86.38, 87.9, 12.5, 17.5, 15.5, 20.5), 0.5),
        "power_switch": (box(-79, -58.7, 13.7, 17.8, -11.5, 11.5), 2.7),
        "bec": (box(-77, -59, 18.2, 22.7, -14, 1), 2),
        "receiver": (box(-75, -60, 18.2, 22.7, 2.5, 14), 2),
        "capacitor": (rod_x(4, -72.8, -57.8, 24.5, -19), 2),
        "slide_switch": (box(-86.38, -81, 20.5, 24.5, 8, 18) + box(-89.4, -86.38, 21.5, 23.5, 12, 14), 0.7),
    }


# loose weight with no shape: grams, where it roughly sits
LOOSE = {"clasp magnets": (1.2, (0, -24, 0)), "wiring and screws": (12, (-20, 8, 0)), "foam and tape": (2, (10, 10, 0))}
