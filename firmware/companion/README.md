# Companion firmware (Raspberry Pi Zero 2 W)

ArduPilot on the flight controller keeps the drone in the air. This Python
package runs on the Pi and decides what to do: fly out, take the photo,
come back. It also drives the status light so people nearby can see what
the drone is about to do.

Status: written and syntax-checked, **not flight tested**. Run it in the
ArduPilot simulator first.

## What's here

| File | Job |
|---|---|
| `mypov/config.py` | Every tunable number (distances, limits, pins) |
| `mypov/fc.py` | MAVLink link to ArduPilot: modes, arm, takeoff, go-to, land |
| `mypov/led.py` | Status light patterns (table at the top of the file) |
| `mypov/camera.py` | Photos with the Camera Module 3 Wide |
| `mypov/mission.py` | The selfie mission and its abort handling |
| `mypov/__main__.py` | Command line: `selfie`, `led-test`, `photo`, `status` |

## Status light

| Light | Meaning |
|---|---|
| Solid green | Ready |
| Amber fast blink | About to arm: hands clear |
| Blue chase | Flying away from you |
| White blink, speeding up | Photo countdown |
| White flash | Photo taken |
| Cyan chase | Coming back |
| Amber breathing | Landing |
| Red fast blink | Aborted, landing or pilot has control |
| Red double blink | Low battery |

## Wiring

- FC UART (any free one, e.g. UART2) TX/RX to Pi GPIO15/GPIO14, plus GND.
  Set that port to `SERIALx_PROTOCOL = 2` (MAVLink2), `SERIALx_BAUD = 921`.
- NeoPixel RGBW Mini Button (single LED) DIN to Pi GPIO18, 5 V and GND from the 5 V BEC.
- Camera ribbon to the Pi's camera connector (22-pin Zero cable).

## Try it in the simulator (laptop)

```bash
# ArduPilot SITL: https://ardupilot.org/dev/docs/sitl-setting-up-sitl-on-linux.html
sim_vehicle.py -v ArduCopter --console --map     # outputs MAVLink on udp:127.0.0.1:14550
pip install pymavlink
python -m mypov status --sim
python -m mypov selfie --sim --distance 4
```

## On the Pi

```bash
sudo raspi-config   # Interface: enable serial port (no login shell) and camera
sudo apt install -y python3-picamera2 python3-pip
sudo pip install --break-system-packages -r requirements.txt
sudo python3 -m mypov led-test      # root is needed for the LEDs
sudo python3 -m mypov selfie
```

## ArduPilot setup notes

- Frame: start with `FRAME_CLASS = 1` (Quad), `FRAME_TYPE = 1` (X). The motor
  layout is a 86 x 144 mm rectangle, not a square, so roll and pitch tune
  differently; a custom matrix (`FRAME_CLASS = 15`, Lua) is the next step
  if the X mixer struggles.
- Ducted props give weak yaw authority. Expect to raise yaw gains.
- Keep ArduPilot's own failsafes on: battery, RC loss, and a geofence
  (`FENCE_ENABLE = 1`, `FENCE_RADIUS = 20`, `FENCE_ALT_MAX = 15`).
- Any mode switch on the radio away from GUIDED stops the mission
  immediately and gives control back to the pilot.

## Next steps

1. Fly it manually (Stabilize, AltHold, Loiter) and tune.
2. Run `selfie` in SITL, then outdoors with the pilot ready on the switch.
3. Add person tracking on the Pi camera, then gestures.
