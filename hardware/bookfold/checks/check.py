"""Checks the book-fold frame: parts that clash, clashes through the fold, weight and balance.

    pip install numpy trimesh manifold3d
    python check.py
"""
import itertools, sys
import numpy as np
import geometry as g

TINY = 0.05   # mm3, below this is export rounding
CLICK = 3.0   # mm3, the hinge click bumps are meant to rub
fail = []

fixed = dict(g.printed(), pins=g.pins())
bought = g.bought()
fixed.update({k: v[0] for k, v in bought.items()})
for a, b in itertools.combinations(fixed, 2):
    v = (fixed[a] ^ fixed[b]).volume()
    if v > TINY:
        fail.append(f"{a} clashes with {b}: {v:.2f} mm3")

pod = g.pod_part()
motors = g.motor_in_pod(41) + g.motor_in_pod(127)
if (pod ^ motors).volume() > TINY:
    fail.append("motor or prop clashes with the pod")


def folded(deg):
    return [g.fold(g.place(p, s), s, deg) for s in (1, 2) for p in (pod, motors)]


print("Fold (0 = flat, 90 = closed):")
for deg in (0, 2, 4, 6, 8, 10, 15, 20, 25, 30, 45, 60, 75, 85, 90):
    moving = folded(deg)
    hits = {k: sum((q ^ f).volume() for q in moving) for k, f in fixed.items()}
    hits = {k: v for k, v in hits.items() if v > TINY}
    between = ((moving[0] + moving[1]) ^ (moving[2] + moving[3])).volume()
    click = set(hits) == {"spine"} and 2 <= deg <= 27 and hits["spine"] < 2 * CLICK
    if between > TINY:
        fail.append(f"pods hit each other at {deg} deg")
    if hits and not click:
        fail.append(f"{deg} deg: {hits}")
    print(f"  {deg:3d} deg  " + ("click bumps rubbing" if click else "clear" if not hits else str(hits)))
over = sum((q ^ fixed["spine"]).volume() for q in folded(-3))
print(f"  -3 deg  {'stopped by the stop arms' if over > 20 else 'NOT STOPPED'}")
if over <= 20:
    fail.append("stop arms do not stop the pods past flat")

rows = [(n, m.volume() * g.PETG, g.to_trimesh(m).center_mass) for n, m in g.printed().items()]
rows.append(("hinge pins", g.pins().volume() * g.BRASS, np.zeros(3)))
for s in (1, 2):
    p = g.place(pod, s)
    rows.append((f"pod {s}", p.volume() * g.PETG, g.to_trimesh(p).center_mass))
    for x in (41, 127):
        rows.append(("motor + prop", 11.5, g.to_trimesh(g.place(g.motor_in_pod(x), s)).center_mass))
rows += [(n, w, g.to_trimesh(m).center_mass) for n, (m, w) in bought.items()]
rows += [(n, w, np.array(c, float)) for n, (w, c) in g.LOOSE.items()]
total = sum(r[1] for r in rows)
com = sum(r[1] * r[2] for r in rows) / total
print("\nWeight and centre of mass (x forward, y up, z right; motor centre is x 0, z 0):")
for n, w, c in rows:
    print(f"  {n:18s}{w:6.1f} g   x {c[0]:6.1f}  y {c[1]:6.1f}  z {c[2]:6.1f}")
print(f"  {'TOTAL':18s}{total:6.1f} g   x {com[0]:6.2f}  y {com[1]:6.2f}  z {com[2]:6.2f}")
if np.hypot(com[0], com[2]) > 3:
    fail.append(f"centre of mass is {np.hypot(com[0], com[2]):.1f} mm off the motor centre")

print("\n" + ("ALL CHECKS PASS" if not fail else "PROBLEMS:\n  " + "\n  ".join(fail)))
sys.exit(bool(fail))
