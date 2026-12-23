# Book-fold selfie drone, v1

A quadcopter whose four 76 mm props sit fully inside rounded duct pods.
The two pods hinge off a central spine and fold down like a book. Closed,
the flat outer rims of the pods face out, so it stands on a shelf like a book.

![Open](images/final/bookfold_assembly_isometric.png)
![Half folded](images/final/half_folded/bookfold_assembly_isometric.png)
![Closed](images/final/closed/bookfold_assembly_isometric.png)

![Inside the spine](images/final/lid_off/spine_inside.png)

Everything, including the battery, GPS and camera, sits inside the spine,
so the top is flat. More views and the wiring layout are in `images/final/`.

## Size and weight

| | Open | Closed |
|---|---|---|
| Length (front to back) | 176 mm | 176 mm |
| Width | 236 mm | 52 mm across the pods, 65 mm at the four stop-arm tips |
| Height | 57 mm | 124 mm |

- Motor layout 86 x 148 mm. 76 mm props in 80 mm bores (2 mm tip gap).
- Printed plastic 149 cm3, about 189 g in PETG (pods 54 g each).
- All-up weight **about 384 g**. Over 250 g: register the drone and fly
  with a Transport Canada Basic certificate.

## Lift and safety factor

| | |
|---|---|
| Thrust, 1404 3800KV on 4S, 3 in prop | about 300 g per motor (T-Hobby test data) |
| Total thrust | about 1200 g (1000 g if the duct props come in 15% low) |
| All-up weight | about 384 g |
| Thrust-to-weight | **2.6 to 3.1** |
| Hover throttle | roughly 35-40% |

2.5 is the usual minimum for a camera quad that has to fight gusts; 3 is
comfortable. These are open-air numbers: the duct can add or cost a few
percent, so only a test on our own pod settles it. If the thrust test on one motor comes in under 250 g, switch
to the T-Motor 1604 3800KV (same mount, sold at Rotor Village).

## Centre of mass

Every part in the SolidWorks assembly has a material close to its real
weight, and `checks/check.py` adds it all up with the exact weights.

| | Forward (x) | Up (y) | Right (z) |
|---|---|---|---|
| Middle of the four motors | 0 | -6 mm (prop plane) | 0 |
| Centre of mass, `check.py` (384 g) | 1.0 mm | 2.6 mm | 0.2 mm |
| Centre of mass, SolidWorks (367 g, no wires or screws) | 0.8 mm | 2.2 mm | 0.2 mm |

- **Horizontal** is what matters: off-centre weight makes two motors work
  harder all the time. 1 mm is nothing. Slide the battery on its foam to
  fine-tune, then balance the drone on two fingertips under the hinges.
- **Vertical:** 9 mm above the props. Fine for a multirotor; the flight
  controller does the balancing, not a low centre of mass.

## Parts

| File | Qty | Notes |
|---|---|---|
| `cad/parts/bookfold_spine.SLDPRT` | 1 | Main box, 176 x 52 x 30 mm. Pi standoffs, shelf posts, battery rails, camera ribs (15 deg down), floor-sensor window, click posts, rear slots for the SD card and power switch |
| `cad/parts/bookfold_duct_half.SLDPRT` | 2 | Same part both sides. Duct ring round each prop, open struts, vent windows below the props, stop arms with click bumps |
| `cad/parts/bookfold_lid.SLDPRT` | 1 | Flat lid, 4 countersunk M2.5 screws, vents over the flight controller |
| `cad/parts/bookfold_battery_hatch.SLDPRT` | 1 | Snaps into the lid. Two front tongues, rear latch, fingernail groove |
| `cad/parts/bookfold_fc_shelf.SLDPRT` | 1 | Holds the flight controller, switch board, 5 V supply and receiver above the Pi |
| `cad/parts/bookfold_hinge_pin_2x176.SLDPRT` | 2 | 3/32 in brass rod cut to 176 mm |
| `cad/reference/*` | | Bought parts at datasheet size, to check fit |

`export/` has STL for printing and STEP for other CAD tools. Small parts
(screws, magnets, wire) are all in `BOM.csv`.

### Equipment and supplies (end of `BOM.csv`)

- **Equipment** (reusable tools): soldering iron with stand, hex drivers
  1.5/2.0/2.5 mm, flush cutters and tweezers, wire strippers, 2.5 mm and
  7/64 in drill bits.
- **Supplies** (used up in the build): 63/37 solder, flux pen, 20 and 26 AWG
  silicone wire, heat shrink, CA glue, mounting tape, zip ties, Kapton tape.
- Charging needs the XT60-to-XT30 adapter (in Ground gear) because the
  charger output is XT60.

Assumed you already have: a multimeter, a computer, a USB-C data cable (FC setup in
Mission Planner) and a microSD card reader (to flash the Pi).

**Cutting the brass rod:** a junior hacksaw or rotary tool. File the ends round.

## Joints and limits

`cad/bookfold_assembly.SLDASM`: spine fixed; each pod has a concentric
mate on its hinge, a distance mate along it, and a Limit Angle mate
(0 to 90 deg), so you can drag the pods through the fold. No Lock mates.
Electronics are placed with plane and distance mates; the camera uses two
tilted planes in the spine.

- **Cannot pass flat.** Two stop arms on each pod rest on the spine floor
  when the pod is flat. Lift pushes them down harder, so thrust holds the
  drone open. About 2 MPa at full thrust in a plastic good for 40+.
- **Clicks open.** A bump on each stop arm snaps past a small post in the
  spine at about 4 to 25 deg. The arm tip is slit so it flexes 0.6 mm.
  It is part of the print: no magnets, no extra piece. By calculation each
  pod is held by about 180 N·mm against 33 N·mm of its own weight, and
  folds with about 2 N at the rim. If it is too stiff or too loose, change
  "Click bumps 0.8" in the pod.
- **Folds the full 90 deg** with nothing touching except the click bumps.
- **Closed.** One 1/4 in magnet in each pod's outer end holds the book
  shut (opposite poles facing).

## Print tolerances (built into the CAD)

The printed parts are modelled at their **print size**: holes are drawn
oversize so they come out right after the usual FDM shrink of holes
(about 0.1-0.2 mm on diameter in PETG). Print at 100% scale, no XY hole
compensation in the slicer.

| Fit | Drawn | Real part | Result |
|---|---|---|---|
| Hinge pin in pod knuckles | 2.8 mm | 2.38 mm rod | free spin |
| Hinge pin in spine rods | 2.6 mm | 2.38 mm rod | snug; a drop of CA at the ends locks it |
| Clasp magnet pocket | 6.7 x 2.8 deep | 6.35 x 2.54 mm | glue in, flush |
| Lid lip in spine | 172.2 x 48.2 | 172.8 x 48.8 | 0.3 mm per side |
| Battery hatch in lid | 70.4 x 36.4 | 71 x 37 | 0.3 mm per side, latch hooks 0.6 mm under |
| Battery in spine | 63 x 30 x 21 mm pack | 64.6 long, 31 wide | 1 mm foam below, 5 mm foam stuck under the hatch |
| Stop arm in wall slot | 20 mm | 21 mm | 0.5 mm per side |
| Motor screws | 2.4 mm | M2 | clearance |
| Lid and shelf holes | 2.8 mm | M2.5 | clearance |
| FC standoffs | 2.5 mm | M3 | self-tapping |
| Lid, shelf and Pi posts | 2.1 mm | M2.5 | self-tapping |
| Camera ribs | 1.6 mm | M2 | self-tapping |

If your printer runs tight, ream the pod pin holes with a 7/64 in (2.8 mm)
drill rather than scaling the part.

## Printing

**What to send the print shop:** just the STL files in `export/`. They
turn STL into printer instructions (G-code) themselves, because G-code is
specific to their printer and slicer, so there is nothing else to make.
If they ask for STEP or 3MF instead, the STEP files are in the same folder.

| File | Print | Orientation | Supports |
|---|---|---|---|
| `export/bookfold_duct_half.STL` | 2 (same part both sides) | open side down, hinge knuckles up | yes, under the hinge knuckles and stop arms only |
| `export/bookfold_spine.STL` | 1 | floor down | yes, under the floor (see note) |
| `export/bookfold_lid.STL` | 1 | flat plate down, lip up | none |
| `export/bookfold_battery_hatch.STL` | 1 | flat plate down, latch up | a little under the front tongues |
| `export/bookfold_fc_shelf.STL` | 1 | flat plate down, standoffs up | none |

**Print the lid, hatch and shelf first.** They are small and quick, and
show whether the 0.3 mm gaps suit your printer before the big parts.

**Spine supports:** the two hinge rods hang 3.5 mm below the underside
of the spine floor, so printed floor down the floor (about 176 x 45 mm)
sits 3.5 mm above the bed with nothing under it. Ask for supports under
the floor (tree or normal, touching the build plate only). The rods
themselves print fine. Printed open side down instead, the floor becomes
a 45 mm wide ceiling, which needs supports too, so floor down is still
the better way.

Settings to tell them:

- PETG, 0.4 mm nozzle, 0.2 mm layers, 3 walls (1.2 mm = the duct and rim
  wall thickness), 15% gyroid infill.
- **Print at 100% scale with no hole/XY compensation.** The holes are
  already drawn oversize for normal PETG shrink (see Print tolerances).
- About 190 g of PETG for the set. Biggest part is a pod, 174 x 103 x
  32 mm, so it fits any normal bed (Prusa, Bambu, Ultimaker).

After printing, turn the 2.5 mm / 7/64 in drill through the pin holes by
hand so the wire turns freely in the pods and is snug in the spine.

## Wiring

![Wiring layout](images/final/bookfold_wiring_layout.png)

- **It folds.** Only the motor wires cross the hinges. The shortest path is
  10 mm open and 17 mm closed, so each crossing gets a 22 mm length between
  the wall port and the pod notch, with a zip tie on each side.
- **It avoids the compass.** Battery, switch and flight controller feed stay
  in the middle and rear; the compass is at the front. No battery wire comes
  within 34 mm of it. The old hinge magnets and steel pins are gone.
- **Flight controller ports:** floor sensor on UART1 (SERIAL1), GPS on UART3
  (SERIAL3), Pi on UART4 (SERIAL4), receiver on UART6 (SERIAL5).

## Checks

`checks/` is the same geometry in Python, built from the exported STLs:

| Script | Job |
|---|---|
| `check.py` | Clashes, fold, stop, weight and balance. Rerun after any CAD change and re-export |
| `render.py` | The README pictures |
| `wiring_layout.py` | The wiring drawing |

## Design review (open items)

Checked on the computer (run `python checks/check.py`): no parts clash
flat or anywhere in the fold, the stop works, weight and balance. SolidWorks
finds zero interference in the open position too.

**Not proven until something is built:**

1. **Thrust.** Bolt one motor and prop in a printed pod to a kitchen scale
   before buying four. Target 280 g or more at full throttle.
2. **Click feel and life.** Print one pod and the spine first. Fold it 100
   times and check the slit arm tips for cracks.
3. **Compass.** The estimate is a few percent of Earth's field from the
   wires. The camera's focus magnets (about 20 mm away) are the unknown.
   Test with ArduPilot's CompassMot before the first position hold.
4. **Power switch.** The switch board carries about 16 A. Hover needs 5 to
   9 A, but full throttle on four motors could ask for far more. Set
   `MOT_BAT_CURR_MAX = 16` in ArduPilot, and feel the board for heat on the
   bench. **It is not an emergency stop**: the radio's kill switch is.
5. **Floor sensor.** Needs light and a floor with some texture.
6. **Heat.** The Pi and flight controller are stacked, with vents above
   and below. Check temperatures after 5 minutes of running the camera.
7. **Prop shaft.** Rotor Village lists the DT76 with a 5 mm hole; other
   shops sell it for 1.5 mm shafts, which matches the motor. Ask first.
8. **Props are open on top.** Fingers can reach in from above. Add a grille
   if other people will handle it.
9. **Flight time** is about 4 to 6 minutes, so land early.

