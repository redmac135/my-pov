# Book-fold selfie drone, v1

A quadcopter whose four props sit inside ducts. The two duct halves hinge
off a central spine and fold down like a book. In flight the props push
the halves up against the spine, so lift holds the drone open; magnets
hold it open on the ground.

![Open](images/bookfold_open_isometric.png)
![Folded](images/bookfold_closed_isometric.png)

## Size and weight (from the CAD)

| | Open | Folded |
|---|---|---|
| Length (front to back) | 179 mm | 179 mm |
| Width | 228 mm | 59 mm |
| Height (with battery) | 78 mm | 141 mm |

- Motor layout: 86 x 144 mm rectangle. 76 mm props in 80 mm ducts (2 mm tip gap).
- Printed plastic: 115 cm3, about 146 g in PETG.
- All-up weight estimate: **about 337 g** (see `BOM.csv`). That is over 250 g,
  so the drone must be registered and flown with a Transport Canada Basic
  certificate.

## Parts

| File | Qty | Notes |
|---|---|---|
| `cad/parts/bookfold_spine.SLDPRT` | 1 | Electronics bay, 176 x 52 x 30 mm. FC standoffs (25.5 mm), Pi standoffs (58 x 23), camera window, hinge knuckles, magnet holes, motor-wire ports, LED wire hole |
| `cad/parts/bookfold_duct_half.SLDPRT` | 2 | Same part both sides (second one is rotated 180 degrees). Two ducts, motor hubs (9 x 9 M2), hinge knuckles, stop rail with magnet pockets |
| `cad/parts/bookfold_lid.SLDPRT` | 1 | Locating lip, battery strap slots, XT30 and GPS wire holes |
| `cad/parts/bookfold_hinge_pin_2x176.SLDPRT` | 2 | 2 mm steel rod cut to 176 mm |
| `cad/reference/*` | | Bought parts modelled from datasheet dimensions to check fit |

Print files are in `export/` (STL for printing, STEP for other CAD tools).

## Assembly and joints

`cad/bookfold_assembly.SLDASM` has every bought part placed. The spine is
fixed; each half has a concentric mate on its hinge pin and a distance
mate along the pin, so it can only rotate about the hinge. Drag a half to
fold it. Bought parts are locked to the part they mount on.

Checked with interference detection: **no clashes open, no clashes folded**.

## Layout decisions

- **Battery on the lid**, not under the spine: the folded ducts fill the
  space under the spine.
- **Spine 52 mm wide**: the folded ducts (25 mm deep each) meet in the
  middle with 2 mm to spare.
- **Spine 30 mm tall**: the 24 mm camera board needs to stand up behind the
  front window.
- **Status light** (8 x WS2812 stick) on the rear face, facing the user
  when the drone is out taking the photo.

## Open issues

1. **Weight.** 337 g estimated. Ways down: thinner duct plate (1.2 to
   0.8 mm), lighter lid, LW-PLA ducts, a 3S pack. Under 250 g is unlikely
   with this camera and GPS.
2. **Motors.** Gemfan rates the D76 prop for 1408-1606 motors; the 1404 is
   light but may be weak. Thrust-test before buying four.
3. **Hinge stop.** The stop rail rests on the spine wall when open. No
   mate limits in the model, so the CAD lets it swing past; the real part
   stops on the wall.
4. **Camera tilt.** The window allows the 20 degree tilt but there is no
   tilted bracket yet; lens position on the reference part is approximate.
5. **Dimensions to verify** with parts in hand: camera mounting holes,
   GPS size, prop hub.
6. **Flight control.** Non-square motor layout and ducted props: needs
   tuning and possibly a custom motor matrix in ArduPilot.
