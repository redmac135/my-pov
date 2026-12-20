"""The selfie mission: fly out, frame, count down, shoot, fly back, land.

Launch the drone with the camera facing you (camera window = front).
It climbs, backs away from you along that line while still facing you,
counts down on the status light, takes photos, returns and lands where
it started.

Any problem, or the pilot switching the radio out of GUIDED mode, stops the
mission: the light goes red and the drone lands (or the pilot flies it).
"""

import math
import time

from .camera import Camera
from .config import Config
from .fc import FlightController, FlightError
from .led import State, StatusLight


def preflight(fc: FlightController, cfg: Config):
    if not fc.gps_ok():
        raise FlightError("no 3D GPS fix")
    pct = fc.battery_pct()
    if 0 <= pct < cfg.min_battery_pct:
        raise FlightError(f"battery {pct}% is below {cfg.min_battery_pct}%")
    if cfg.selfie_distance_m > cfg.max_distance_m:
        raise FlightError("selfie distance is beyond the safety limit")
    if cfg.takeoff_alt_m + cfg.selfie_extra_height_m > cfg.max_alt_m:
        raise FlightError("height is beyond the safety limit")


def run_selfie(fc: FlightController, led: StatusLight, cam: Camera, cfg: Config):
    airborne = False
    try:
        preflight(fc, cfg)
        hx, hy, _ = fc.position()
        heading = fc.yaw()  # camera faces the user at launch

        led.set(State.ARMING)
        time.sleep(2)  # give people time to see the warning
        fc.set_mode("GUIDED")
        fc.arm()
        airborne = True
        fc.takeoff(cfg.takeoff_alt_m)

        # Back away from the user along the launch heading.
        d = cfg.selfie_distance_m
        tx = hx - d * math.cos(heading)
        ty = hy - d * math.sin(heading)
        tz = -(cfg.takeoff_alt_m + cfg.selfie_extra_height_m)
        led.set(State.FLYING_OUT)
        fc.wait_reached(tx, ty, tz, heading, timeout=cfg.move_timeout_s)

        led.set(State.HOLD)
        time.sleep(1.5)  # let it settle so the photo is sharp

        led.set(State.COUNTDOWN)
        time.sleep(cfg.countdown_s)
        for _ in range(cfg.photos_per_shot):
            led.set(State.CAPTURE)
            cam.capture()
            led.set(State.HOLD)
            time.sleep(0.4)

        led.set(State.RETURNING)
        fc.wait_reached(hx, hy, -cfg.takeoff_alt_m, heading, timeout=cfg.move_timeout_s)

        led.set(State.LANDING)
        fc.land()
        while fc.armed():
            time.sleep(0.5)
        airborne = False
        led.set(State.READY)
        print("[mission] done")
    except (FlightError, KeyboardInterrupt) as exc:
        print(f"[mission] ABORT: {exc}")
        led.set(State.ERROR)
        if airborne and fc.mode == "GUIDED":
            # Pilot hasn't taken over: land where we are.
            try:
                fc.land()
            except FlightError:
                pass
        raise
