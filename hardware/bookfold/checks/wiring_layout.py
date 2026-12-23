"""Draws images/final/bookfold_wiring_layout.png: wire routes over a lid-off top view, plus the hinge crossing.

    python wiring_layout.py
"""
import math, os
import numpy as np, cairocffi as cairo
import render as r

W, H = 2700, 2500
S = 8.0                       # px per mm, top view
VW, VH = 1500, 1500           # top view size in px
VX, VY = 550, 130
FONT = "DejaVu Sans"
base = r.shoot("_base.png", (0, 1, 0), up=(0, 0, -1), scale=VH / 2 / S, hide=("lid", "hatch"), size=(VW, VH), bg=False)
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
c = cairo.Context(surf)
c.set_source_rgb(1, 1, 1); c.paint()
img = cairo.ImageSurface.create_from_png(base)
c.set_source_surface(img, VX, VY); c.paint()
c.set_source_rgba(1, 1, 1, 0.38); c.rectangle(VX, VY, VW, VH); c.fill()
os.remove(base)

P = lambda x, z: (VX + VW / 2 + S * x, VY + VH / 2 + S * z)
INK = (0.1, 0.11, 0.13)
RED, BLK, YEL = (0.86, 0.12, 0.12), (0.08, 0.08, 0.08), (0.93, 0.68, 0.0)
BLU, GRN, PUR, TEAL, ORA = (0.1, 0.4, 0.9), (0.05, 0.6, 0.25), (0.5, 0.2, 0.8), (0.0, 0.55, 0.55), (0.95, 0.45, 0.05)


def text(x, y, s, size=26, col=INK, bold=False, centre=False):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); c.set_source_rgb(*col)
    for i, line in enumerate(s.split("\n")):
        w = c.text_extents(line)[4]
        c.move_to(x - (w / 2 if centre else 0), y + i * size * 1.32); c.show_text(line)


def smooth(pts, rad):
    c.new_path(); c.move_to(*pts[0])
    for a, b, d in zip(pts, pts[1:], pts[2:]):
        u = np.subtract(a, b); v = np.subtract(d, b); lu, lv = np.hypot(*u), np.hypot(*v)
        k = min(rad, lu / 2, lv / 2)
        p, q = b + u / lu * k, b + v / lv * k
        c.line_to(*p); c.curve_to(*(p + (np.array(b) - p) * .6), *(q + (np.array(b) - q) * .6), *q)
    c.line_to(*pts[-1])


def wire(pts, col, width=1.6, side=0.0, dash=None):
    """Route in mm; side shifts it sideways so wires in a bundle sit next to each other."""
    p = np.array(pts, float); out = []
    for i in range(len(p)):
        d = p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)]; d /= np.hypot(*d)
        out.append(P(*(p[i] + side * np.array([-d[1], d[0]]))))
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for extra, k in ((4, (1, 1, 1)), (0, col)):
        smooth(out, 22); c.set_source_rgb(*k); c.set_line_width(width * S + extra)
        c.set_dash([18, 14] if dash and not extra else []); c.stroke()
    c.set_dash([])


def tie(x, z, vertical=True):
    a, b = P(x, z); w, h = (9, 58) if vertical else (58, 9)
    c.rectangle(a - w / 2, b - h / 2, w, h); c.set_source_rgb(0.1, 0.1, 0.1); c.fill()


def call(n, x, z, tx, ty, title, body):
    px, py = P(x, z)
    c.set_source_rgb(0.35, 0.37, 0.4); c.set_line_width(2.5)
    c.move_to(tx + (440 if tx < VX else -15), ty - 8); c.line_to(px, py); c.stroke()
    c.arc(px, py, 21, 0, 7); c.set_source_rgb(*INK); c.fill(); text(px, py + 9, str(n), 25, (1, 1, 1), True, True)
    text(tx, ty, f"{n}  {title}", 26, INK, True); text(tx, ty + 36, body, 21, (0.25, 0.27, 0.3))


# ---- camera ribbon (under the battery)
a, b = P(-20, -6), P(74, 6)
c.rectangle(a[0], a[1], b[0] - a[0], b[1] - a[1]); c.set_source_rgba(0.95, 0.95, 0.9, 0.55); c.fill_preserve()
c.set_source_rgb(0.4, 0.4, 0.35); c.set_line_width(3); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
# ---- motor wires, three each
for s in (1, -1):
    for rt in ([(43, 66), (43, 37), (36, 31.5), (36, 21), (30, 19.6), (-16, 19.0), (-27, 16.8), (-28, 13.5)],
               [(-43, 66), (-43, 37), (-36, 31.5), (-36, 21), (-38, 18), (-48, 13.5)]):
        for k in (-1.7, 0, 1.7):
            wire([(x, z * s) for x, z in rt], YEL, 1.3, k)
# ---- power
wire([(-14, 3), (-17.5, 6), (-17.5, 15), (-13, 22.6), (13, 22.6), (17, 20.8), (12, 20.8)], BLK, 1.5, 0.9)
wire([(-14, 3), (-17.5, 6), (-17.5, 15), (-13, 22.6), (13, 22.6), (17, 20.8), (12, 20.8)], RED, 1.5, -0.9)
for col, k in ((RED, -0.9), (BLK, 0.9)):
    wire([(-14, 20.8), (-22, 21.8), (-54, 21.8), (-60, 17), (-62, 10)], col, 1.5, k)
    wire([(-60, -4), (-57, -6), (-52, -6)], col, 1.5, k)
    wire([(-62, -14), (-58, -13), (-54, -9)], col, 1.0, k * .8)
# ---- signal
for i, k in enumerate((-1.2, -0.4, 0.4, 1.2)):
    wire([(53, -9), (49.5, -20.5), (30, -21.5), (-15, -21.5), (-22, -17), (-24, -9)], BLU, 0.7, k)
    wire([(53, -13), (48, -18.5), (-15, -18.6), (-21, -14), (-24, -6)], TEAL, 0.7, k)
for k in (-.4, .4):
    wire([(84, 18), (76, 21.8), (52, 23.4), (22, 23.4), (16, 17.3), (-19, 17), (-23, 9)], PUR, 0.7, k)
    wire([(-60, 8), (-55, 9), (-50, 8)], GRN, 0.7, k)
    wire([(-59, -8), (-56.5, -15.2), (-66, -16.5), (-70, -12)], ORA, 0.7, k)
wire([(-84, 13), (-80, 6)], RED, 0.7)
for x, z in ((36, 34), (-36, 34)):
    for s in (1, -1): tie(x, z * s, False)
for x, z in ((2, -20), (30, -20), (28, 20), (-34, 21.8)): tie(x, z)
# ---- compass keep-out
px, py = P(63, 0)
c.arc(px, py, 34 * S, 0, 7); c.set_source_rgb(0.85, 0.1, 0.45); c.set_line_width(4); c.set_dash([16, 12]); c.stroke(); c.set_dash([])

text(60, 70, "Book-fold wiring layout (lid off, seen from above, front to the right)", 42, INK, True)
L, R = 40, VX + VW + 90
call(1, -14, 0, L, 200, "Battery leads", "Leave at the rear end of the pack,\nthen forward to the XT30.")
call(2, 0, 20.8, L, 360, "XT30, loose at the side", "Leave 40 mm of slack behind it so it\npulls up through the battery hatch.")
call(3, -40, 21.8, L, 540, "Battery feed, 18 AWG", "Red and black twisted together,\nabove the shelf, to the switch board.")
call(4, -69, 6, L, 720, "Power switch board", "The small slide switch on the back wall\ntells it to connect the battery.\nReally off: no drain when stored.")
call(5, -54, -6, L, 920, "Feed to flight controller", "As short as possible.\n470 uF capacitor across the pads.")
call(6, -66, -15.5, L, 1080, "5 V supply to the Pi", "Down through the shelf cutout.\nThe Pi sits under the flight controller.")
call(7, -52, 8, L, 1240, "Receiver", "Antenna up the back wall,\naway from the ribbon.")
call(8, -39, 0, L, 1400, "Flight controller to Pi", "3 wires straight down through\nthe hole in the shelf.")
call(9, 63, 0, R, 200, "GPS and compass", "Taped under the lid at the front.\nPink ring: 34 mm. No battery wire\ngoes inside it.")
call(10, 36, -28, R, 430, "Hinge crossings (4)", "3 motor wires each, 24 AWG or thinner\nsilicone. 12 mm slack loop between\nthe two zip ties. See below.")
call(11, 10, -20, R, 620, "Quiet side", "GPS/compass (blue) and floor sensor\n(teal). No battery wire on this side.")
call(12, 60, -10, R, 780, "Floor sensor", "Looks down through the window.")
call(13, 30, 4, R, 900, "Camera ribbon", "Flat under the battery foam, up between\nbattery and floor sensor, over the sensor,\ndown to the camera. Fold the spare\nlength flat on top of the sensor.")
call(14, 85, 18, R, 1130, "Status light", "Data from Pi GPIO18.")
call(15, 78, 21.9, R, 1240, "Front lid screws", "Use brass or nylon here. Steel is too\nclose to the compass.")
call(16, 20, 19.6, R, 1400, "Front motor wires", "Along the floor by the wall. Twist or\nbraid each set of three.")

# ================= hinge section
def section(ox, oy, deg, title, note):
    k = 15.0
    Q = lambda z, y: (ox + k * (z - 26), oy - k * y)
    a = math.radians(deg)
    F = lambda z, y: Q(26 + (z - 26) * math.cos(a) + y * math.sin(a), -(z - 26) * math.sin(a) + y * math.cos(a))
    def shape(pts, tf, col):
        c.new_path(); [c.line_to(*tf(*q)) for q in pts]; c.close_path(); c.set_source_rgb(*col); c.fill()
    g1, g2 = (0.33, 0.35, 0.39), (0.55, 0.58, 0.63)
    shape([(12, 0), (26, 0), (26, 1.6), (12, 1.6)], Q, g1)
    shape([(24.4, 1.6), (26, 1.6), (26, 4.5), (24.4, 4.5)], Q, g1)
    shape([(24.4, 9.5), (26, 9.5), (26, 13), (24.4, 13)], Q, g1)
    shape([(29.6, -4.5), (30.8, -4.5), (30.8, -14), (29.6, -14)], F, g2)
    shape([(33.8, 0), (35, 0), (35, -14), (33.8, -14)], F, g2)
    c.arc(*Q(26, 0), 3.5 * k, 0, 7); c.set_source_rgb(*g1); c.fill()
    c.arc(*Q(26, 0), 1.19 * k, 0, 7); c.set_source_rgb(0.8, 0.62, 0.15); c.fill()
    # wire: fixed at the wall port and the pod notch, same length both ways
    n = F(31.1, -2.0); st = Q(26, 6.5); inside = Q(15, 6.0); out = F(41, -3.2)
    if deg == 0:
        c1, c2 = Q(33.5, 12.6), Q(35.6, 4.5)
    else:
        c1, c2 = Q(32.4, 6.6), Q(32.6, 1.0)
    for extra, col in ((5, (1, 1, 1)), (0, YEL)):
        c.new_path(); c.move_to(*inside); c.line_to(*st); c.curve_to(*c1, *c2, *n); c.line_to(*out)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col); c.set_line_width(1.6 * k + extra); c.stroke()
    for q in (Q(20, 6.2), F(37, -2.7)):
        c.arc(*q, 13, 0, 7); c.set_source_rgb(0.08, 0.08, 0.08); c.fill()
    text(ox - 250, oy - 265, title, 30, INK, True); text(ox - 250, oy + 285, note, 22, (0.25, 0.27, 0.3))

y0 = 1700
c.set_source_rgb(0.8, 0.82, 0.85); c.set_line_width(3); c.move_to(40, y0 - 35); c.line_to(W - 40, y0 - 35); c.stroke()
text(60, y0 + 25, "Hinge crossing, looking from the front (right-hand pod)", 34, INK, True)
section(420, 2090, 0, "Open: wire makes a loose loop", "Shortest path 10 mm. Black dots are zip ties.")
section(1130, 2090, 90, "Closed: loop mostly used up", "Shortest path 17 mm. Leave at least 22 mm\nbetween the wall port and the pod notch.")
text(1640, y0 + 85, "Build rules", 30, INK, True)
text(1640, y0 + 130, "1. Zip tie the wires on both sides of the hinge, so the loop\n    bends and the solder joints never move.\n"
     "2. Loop goes above the hinge, never under it. Check it cannot\n    reach a prop: hold it down with your finger and spin the\n    prop by hand (battery out).\n"
     "3. Fold each pod 20 times before the first power-up, then\n    check the wires for rubbing.\n"
     "4. Battery current only runs behind the XT30. Keep red and\n    black twisted: their magnetic fields cancel.\n"
     "5. After assembly, calibrate the compass, then run ArduPilot's\n    CompassMot test (props reversed, drone held down). Under\n    30 % interference is good, over 60 % means reroute.\n"
     "6. Lock the camera focus in flight: its focus motor has small\n    magnets about 20 mm from the compass.", 23, (0.2, 0.22, 0.25))
surf.write_to_png(os.path.join(r.OUT, "bookfold_wiring_layout.png"))
