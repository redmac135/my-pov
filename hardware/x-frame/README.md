# X-frame (v1 concept)

First-pass folding 5-inch X quad. Kept for reference; the main design is the book-fold (see `hardware/bookfold` on branch `hardware/bookfold-v1`).

![iso](images/xframe_isometric.png)

## Contents
| File | What |
|---|---|
| `cad/xframe_assembly.SLDASM` | Plate + 4 arms + motor/prop envelopes. Each arm has an angle mate (`Angle2/3/5/6`); edit it to fold. |
| `cad/xframe_body_plate.SLDPRT` | 170 x 90 x 4 mm plate: 30.5 mm stack holes, Pi 5 holes (58 x 49), strap slots, lightening cutouts, M3 pivots at (+/-78, +/-38). |
| `cad/xframe_arm.SLDPRT` | 47.5 mm pivot-to-motor arm, 6 mm thick, 16x16 M3 motor pattern. |
| `cad/ref_motor_5in_prop_envelope.SLDPRT` | 2306 motor + 5" prop disk, for clearance checks only. |
| `export/` | STEP and STL of the printable parts. |

## Results
- 240 mm motor diagonal, about 41 mm between prop tips; no interference deployed.
- Folded: motor bells clear (about 61 mm apart), but fixed 5" props overlap. Needs folding props or staggered arm heights.
- About 76 cm3 of plastic (55-65 g in PETG).

## Open issues
Arm lock, landing gear, camera and GPS mounts; a 6 x 10 mm PETG arm is probably too flexible for 5" motors.
