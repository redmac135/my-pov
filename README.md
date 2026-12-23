# my-pov

An open-source, fold-up selfie drone: fully ducted props, a book-fold
frame, ArduPilot for flying and a Raspberry Pi for the smart parts.
Put it on the floor, press a button, and it flies up, finds the group and
takes the photo. No phone app.

![Book-fold drone, open](hardware/bookfold/images/final/bookfold_assembly_isometric.png)

Status: frame designed and checked on the computer, parts not yet bought,
nothing built or flown yet. The version 1 firmware is not written yet.

| Folder | What's in it |
|---|---|
| `hardware/bookfold/` | Current design: SolidWorks parts and assembly, STL/STEP exports, images, `BOM.csv` |
| `firmware/companion/` | Python code for the Raspberry Pi: selfie mission, status light, camera |
| `docs/` | Architecture, design intent and the Thompson Innovation Fund application |

An earlier X-frame concept is kept on the `hardware/x-frame-v1` branch.

## Try the firmware in the simulator

```bash
cd firmware/companion
pip install pymavlink
sim_vehicle.py -v ArduCopter --console --map     # ArduPilot SITL, on udp:127.0.0.1:14550
python -m mypov status --sim
python -m mypov selfie --sim --distance 4
```

Setting up the Pi, wiring and ArduPilot parameters are in
[firmware/companion/README.md](firmware/companion/README.md).

## Docs

- [Architecture](docs/architecture.md): flight controller, Pi, firmware modules, hardware
- [Design intent](docs/DESIGN_INTENT.md): goals, roadmap, rules
- [Book-fold frame](hardware/bookfold/README.md): size, weight, lift and the parts list

License: MIT (see `LICENSE`).
