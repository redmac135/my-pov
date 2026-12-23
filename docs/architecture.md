# Architecture

my-pov is a fold-up selfie drone. Two computers share the work: ArduPilot on the flight controller keeps it in the air, and a Raspberry Pi decides what to do. [DESIGN_INTENT.md](DESIGN_INTENT.md) says why it's built this way.

## System

```mermaid
flowchart LR
  rc[Radio<br/>pilot can always take over] --> fc
  subgraph drone[Drone]
    fc[Flight controller<br/>MicoAir743 AIO, ArduPilot]
    esc[4-in-1 ESC] --> motors[4 ducted motors]
    gps[Compass and GPS] --> fc
    flow[Floor sensor<br/>movement + height] --> fc
    fc --> esc
    pi[Raspberry Pi Zero 2 W<br/>mypov companion]
    cam[Camera Module 3 Wide] --> pi
    led[RGBW status light]
    pi -->|GPIO18| led
    pi <-->|MAVLink2 over UART| fc
  end
  battery[4S LiPo] --> sw[Power switch board] --> esc
  sw -->|5 V BEC| pi
```

- **ArduPilot** does all stabilising, position hold (floor sensor indoors, GPS outdoors) and the failsafes (battery, radio loss, geofence). It never depends on the Pi to stay in the air.
- **The Pi** runs the mission in GUIDED mode and drives the status light so people nearby can see what's next. Any mode switch on the radio away from GUIDED stops the mission and hands control to the pilot.

## Companion firmware

`firmware/companion/mypov/` is a small Python package:

| Module        | Job                                                                                    |
| ------------- | -------------------------------------------------------------------------------------- |
| `config.py`   | Every tunable number: distances, altitudes, timeouts, pins                             |
| `fc.py`       | The MAVLink link (pymavlink): modes, arm, takeoff, go-to, position, land               |
| `mission.py`  | The selfie mission and its abort handling                                              |
| `led.py`      | Status light patterns, run on a background thread                                      |
| `camera.py`   | Photos with picamera2                                                                  |
| `__main__.py` | The command line: `selfie`, `led-test`, `photo`, `status` (`--sim` for ArduPilot SITL) |

**The code below is the older GPS selfie mission.** Version 1 in [DESIGN_INTENT.md](DESIGN_INTENT.md) (remote buttons, find the group, indoor hold) is not written yet.

A selfie runs: preflight checks, arm and take off in GUIDED, fly out along the camera's heading, hold, count down, take the photo, fly back to the launch point and land. The light shows each step (the table is in [firmware/companion/README.md](../firmware/companion/README.md)). On an error the light turns red and, unless the pilot has already taken over, the drone lands where it is.

The Pi-only libraries (picamera2 and the NeoPixel driver) are imported only when they're used, so `status` and `selfie` run against the simulator on a laptop with just pymavlink.

## Hardware

`hardware/bookfold/` is the current frame: SolidWorks parts and assembly in `cad/`, STL and STEP exports in `export/`, renders and the wiring layout in `images/final/`, scripts that recheck fit and balance in `checks/`, and `BOM.csv` with every part, price, weight and shop. A central spine holds all the electronics and the battery, and two duct pods hinge off it and fold down like a book. The earlier X-frame lives on the `hardware/x-frame-v1` branch.
