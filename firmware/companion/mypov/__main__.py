"""Command line entry point.

    python -m mypov selfie [--distance 4] [--sim]
    python -m mypov led-test
    python -m mypov photo
    python -m mypov status [--sim]
"""

import argparse
import time

from .camera import Camera
from .config import Config
from .led import State, StatusLight

SIM_URL = "udp:127.0.0.1:14550"


def main():
    ap = argparse.ArgumentParser(prog="mypov")
    ap.add_argument("command", choices=["selfie", "led-test", "photo", "status"])
    ap.add_argument("--distance", type=float, help="metres to fly away from you")
    ap.add_argument("--sim", action="store_true", help=f"connect to ArduPilot SITL at {SIM_URL}")
    args = ap.parse_args()

    cfg = Config()
    if args.distance:
        cfg.selfie_distance_m = args.distance
    if args.sim:
        cfg.mavlink_url = SIM_URL
        cfg.photo_dir = "./photos"

    led = StatusLight(cfg.led_count, cfg.led_pin, cfg.led_brightness, cfg.led_rgbw)
    led.set(State.BOOT)
    try:
        if args.command == "led-test":
            for s in State:
                led.set(s)
                time.sleep(2.5)
            return

        if args.command == "photo":
            cam = Camera(cfg.photo_dir)
            led.set(State.CAPTURE)
            cam.capture("test")
            cam.close()
            return

        from .fc import FlightController  # imported late so led-test works without pymavlink

        fc = FlightController(cfg.mavlink_url, cfg.mavlink_baud)
        if args.command == "status":
            print(f"mode={fc.mode} armed={fc.armed()} gps_ok={fc.gps_ok()} "
                  f"battery={fc.battery_pct()}% pos={fc.position()}")
            return

        led.set(State.READY)
        cam = Camera(cfg.photo_dir)
        from .mission import run_selfie

        try:
            run_selfie(fc, led, cam, cfg)
        finally:
            cam.close()
    finally:
        time.sleep(1)
        led.close()


if __name__ == "__main__":
    main()
