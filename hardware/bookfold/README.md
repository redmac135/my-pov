# Book-fold selfie drone, v1

A quadcopter whose four 76 mm props sit fully inside rounded duct pods.
The two pods hinge off a central spine and fold down like a book. Closed,
the flat outer rims of the pods face out, so it stands on a shelf like a book.

![Open](images/final/bookfold_assembly_isometric.png)
![Half folded](images/final/half_folded/bookfold_assembly_isometric.png)
![Closed](images/final/closed/bookfold_assembly_isometric.png)

More views (top, front, side, bottom, lid off) and the wiring layout are in
`images/final/`.

## Size and weight

| | Open | Closed |
|---|---|---|
| Length (front to back) | 181 mm | 181 mm |
| Width | 236 mm | 59 mm (hinge pins); pod faces are 52 mm apart |
| Height (with battery) | 78 mm | 145 mm |

- Motor layout 86 x 148 mm. 76 mm props in 80 mm bores (2 mm tip gap),
  fully enclosed top to bottom by the 25 mm deep pod.
- Printed plastic 151 cm3, about 192 g in PETG (pods 61 g each).
- All-up weight **about 385-390 g**. Over 250 g: register the drone and fly
  with a Transport Canada Basic certificate.

## Lift and safety factor

| | |
|---|---|
| Thrust, 1404 3800KV on 4S, 3 in prop | about 300 g per motor (T-Hobby test data) |
| Total thrust | about 1200 g (1000 g if the duct props come in 15% low) |
| All-up weight | about 390 g |
| Thrust-to-weight | **2.6 to 3.1** |
| Hover throttle | roughly 35-40% |

2.5 is the usual minimum for a camera quad that has to fight gusts; 3 is
comfortable. If the thrust test on one motor comes in under 250 g, switch
to the T-Motor 1604 3800KV (same mount, sold at Rotor Village).

## Centre of mass

- **Horizontal (what matters most).** The CoM has to sit at the centre of
  the four motors or the drone leans and the FC fights it with uneven
  throttle. With everything as modelled, centring the battery about 5 mm
  forward of the spine centre puts the CoM within 1 mm of the motor
  centre. Mark that spot on the lid and strap the pack there. Check by
  balancing on two fingertips under the hinge pins before the first flight.
- **Vertical.** CoM is about 10 mm above the prop plane (the battery sits on
  top). For a multirotor that is fine: low CoM is not the stability source
  like it is for a car; the FC holds attitude. Very high CoM makes it more
  twitchy in gusts, very low makes it slow to tilt. Within ~20 mm of the
  prop plane is the normal range.

## Parts

| File | Qty | Notes |
|---|---|---|
| `cad/parts/bookfold_spine.SLDPRT` | 1 | Electronics bay 176 x 52 x 30 mm. FC standoffs (25.5 mm), Pi standoffs, camera window, hinge rods with 2.6 mm pin holes, stop-arm slots and swing windows, 4 open-detent magnet pockets, motor-wire ports, LED wire hole |
| `cad/parts/bookfold_duct_half.SLDPRT` | 2 | Same part both sides (second rotated 180 deg). Open frame: solid duct ring round each prop + R20 rounded rim, joined by 2.4 mm struts (no top or bottom skin). 4-spoke motor hubs (9 x 9 M2), hinge knuckles, 2 stop arms 5 mm thick with detent magnet pockets, clasp magnet post |
| `cad/parts/bookfold_lid.SLDPRT` | 1 | Locating lip, strap slots, XT30 and GPS wire holes |
| `cad/parts/bookfold_hinge_pin_2x176.SLDPRT` | 2 | 3/32 in music wire cut to 176 mm |
| `cad/reference/*` | | Bought parts at datasheet size, to check fit |

`export/` has STL for printing and STEP for other CAD tools.

Small parts are all in `BOM.csv`: hinge pins (music wire), 10 magnets (2 clasp, 8 open detent),
M2/M2.5/M3 screws, XT30, strap, capacitor.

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

**Cutting the music wire:** it is spring steel and will chip normal
cutters. Cut it with a rotary-tool cut-off wheel (a university makerspace
has one), or file a notch all the way round and snap it. Wear safety glasses.

## Joints and limits

`cad/bookfold_assembly.SLDASM`: spine fixed; each pod has a concentric
mate on its pin, a distance mate along it, and a Limit Angle mate
(0 to 90 deg), so you can drag the pods through the fold.

No Lock mates. Every part is placed by how it is actually held:

| Part | Mates |
|---|---|
| Hinge pins | concentric in the spine pin hole, centred on the spine (free to spin, like the real wire) |
| Lid | lid flange coincident with the spine rim, centred on both axes (locating lip) |
| Pi Zero 2W | board on the standoff top, concentric with one M2.5 hole, parallel to the spine |
| Flight controller | concentric with one M3 hole, parallel to the spine, 5.6 mm (standoff top) above the spine datum |
| Motors | base on the pod hub, concentric with the shaft hole, parallel to the pod (they fold with it) |
| Battery, GPS | sitting on the lid, centred across it, 20 mm and 60 mm from the middle |
| Status LED | against the rear wall, centred, 10 mm up |
| Camera | three distance mates to the spine (unchanged) |

- **Cannot pass flat.** Two stop arms on each pod reach through slots in
  the spine wall and rest on the spine floor when the pod is flat. Lift
  pushes the arms down onto the floor, so thrust holds it open. Checked in
  the CAD: open = touching, 5 deg past flat = clash.
- **Stays open with no thrust.** Each stop arm has a 1/4 in magnet glued
  in a 4 mm deep pocket on its underside; a second magnet sits in the
  spine floor under it, standing 1.3 mm proud into that pocket (0.1 mm
  gap). Opposite poles facing. Two detents hold about 65 N·mm per pod
  against roughly 30 N·mm of pod weight, so the pods click open and stay
  there at idle and on the ground, and the pin play cannot rattle. A light
  push (under 1 N at the pod tip) folds it.
- **Folds the full 90 deg** with no clashes (checked at 0, 15, 45, 60, 75, 90 deg
  on both sides). The thicker arms swing through windows in the spine walls.
- **Closed.** One 1/4 in magnet in each pod's outer end pulls the two
  pods together (glue them in opposite poles facing).

## Print tolerances (built into the CAD)

The printed parts are modelled at their **print size**: holes are drawn
oversize so they come out right after the usual FDM shrink of holes
(about 0.1-0.2 mm on diameter in PETG). Print at 100% scale, no XY hole
compensation in the slicer.

| Fit | Drawn | Real part | Result |
|---|---|---|---|
| Hinge pin in pod knuckles | 2.8 mm | 3/32 in wire, 2.38 mm | free spin (~0.25 mm after print) |
| Hinge pin in spine rods | 2.6 mm | 2.38 mm | snug; wick CA in at the spine ends to lock the pin |
| Clasp magnet pocket | 6.7 mm x 2.8 deep | 6.35 x 2.54 mm | press/glue fit, sits flush |
| Detent pocket, stop arm | 6.7 mm x 4.0 deep | 6.35 x 2.54 mm | glue to the pocket roof |
| Detent pocket, spine floor | 6.7 mm x 1.2 deep | 6.35 x 2.54 mm | glue in, stands 1.3 mm proud |
| Motor screws | 2.4 mm | M2 | clearance |
| Motor shaft/bearing boss | 6.0 mm | ~5 mm boss | clearance |
| Lid lip in spine bay | 172.2 x 48.2 | bay 172.8 x 48.8 | 0.3 mm per side slip fit |
| Pod knuckle in spine gap | 20 mm wide | 21 mm gap | 0.5 mm per side axial |
| Stop arm in wall slot | 20 mm | 21 mm | 0.5 mm per side |
| Pod knuckle to spine rod | | | 0.5 mm radial |
| FC standoffs | 2.5 mm | M3 | self-tapping |
| Pi standoffs | 2.1 mm | M2.5 | self-tapping |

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
- About 200 g of PETG for the set. Biggest part is a pod, 174 x 103 x
  32 mm, so it fits any normal bed (Prusa, Bambu, Ultimaker).

After printing, turn the 2.5 mm / 7/64 in drill through the pin holes by
hand so the wire turns freely in the pods and is snug in the spine.

## Design review (open items)

1. **Thrust test first.** Bolt one motor + duct prop to a kitchen scale
   before ordering four. Target 280 g+ at full throttle.
2. **Prop shaft.** Rotor Village lists the DT76 with a 5 mm hole; other
   shops sell the DT76MMX3 V2 for 1.5 mm shafts with no adapter rings,
   which matches the Xing2 1404. Ask before ordering.
3. **Lid retention.** The lid lip locates it and the battery strap holds
   it, but the lid does not screw down yet. Add two M2 screws if it
   rattles.
4. **Camera bracket.** The window allows the 20 deg tilt; the tilted
   bracket is not modelled yet.
5. **Stop arms (now 5 mm thick, 13.5 mm long).** All the lift goes into
   the two stop arms per pod. At full thrust (about 300 g per motor) the
   pod pushes about 0.44 N·m about the hinge, so each arm root carries
   about 0.22 N·m. At the old 1.9 mm that is about 18 MPa, under 3x margin
   on printed PETG and not enough for a hard punch-out or a crash. At 5 mm
   it is about 2.6 MPa (over 15x). Longer arms also cut the floor contact
   force and pin load. Layers run along the arm as the pod prints.
6. **Battery and GPS stick up 22 mm** above the spine; closed it still
   shelves like a book, just with a bump on the spine edge.
7. **Flight control.** Non-square motor layout (86 x 148 mm) needs the
   ArduPilot motor matrix set and a PID tune.
8. **Flight controller firmware.** ArduPilot documents the MicoAir743 V1
   AIO and the MicoAir743v2 stack, but has no page for the V2 AIO 35A.
   Ask MicoAir or Rotor Village which ArduPilot target it runs before
   ordering.
