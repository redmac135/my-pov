"""Thin wrapper around pymavlink for talking to ArduPilot (ArduCopter).

Only uses standard MAVLink messages, so it works the same with the real
MicoAir H743 and with ArduPilot's SITL simulator on a laptop.
"""

import math
import time

from pymavlink import mavutil

# Position + yaw only (ignore velocity, acceleration and yaw rate).
_POS_YAW_MASK = 0b0000_1001_1111_1000


class FlightError(RuntimeError):
    """Raised when something means the mission must stop."""


class FlightController:
    def __init__(self, url, baud=921600):
        print(f"[fc] connecting to {url}")
        self.m = mavutil.mavlink_connection(url, baud=baud, source_system=245)
        self.m.wait_heartbeat(timeout=30)
        print(f"[fc] heartbeat from system {self.m.target_system}")
        self._boot = time.monotonic()
        for msg_id, hz in (
            (mavutil.mavlink.MAVLINK_MSG_ID_LOCAL_POSITION_NED, 10),
            (mavutil.mavlink.MAVLINK_MSG_ID_ATTITUDE, 10),
            (mavutil.mavlink.MAVLINK_MSG_ID_SYS_STATUS, 2),
            (mavutil.mavlink.MAVLINK_MSG_ID_GPS_RAW_INT, 2),
        ):
            self._set_rate(msg_id, hz)

    # --- low level ---------------------------------------------------------
    def _set_rate(self, msg_id, hz):
        self.m.mav.command_long_send(
            self.m.target_system, self.m.target_component,
            mavutil.mavlink.MAV_CMD_SET_MESSAGE_INTERVAL, 0,
            msg_id, int(1e6 / hz), 0, 0, 0, 0, 0,
        )

    def _latest(self, name, timeout=2.0):
        msg = self.m.recv_match(type=name, blocking=True, timeout=timeout)
        if msg is None:
            raise FlightError(f"no {name} from flight controller")
        return msg

    def _ms(self):
        return int((time.monotonic() - self._boot) * 1000)

    # --- state -------------------------------------------------------------
    @property
    def mode(self):
        # pymavlink updates flightmode from every heartbeat it reads, so just
        # drain what is waiting instead of blocking for the next one.
        self.m.recv_match(type="HEARTBEAT", blocking=False)
        return self.m.flightmode

    def armed(self):
        self.m.recv_match(type="HEARTBEAT", blocking=True, timeout=1)
        return self.m.motors_armed()

    def battery_pct(self):
        return self._latest("SYS_STATUS").battery_remaining  # -1 if unknown

    def gps_ok(self):
        return self._latest("GPS_RAW_INT").fix_type >= 3

    def position(self):
        """Local NED position in metres relative to the EKF origin."""
        p = self._latest("LOCAL_POSITION_NED")
        return p.x, p.y, p.z

    def yaw(self):
        return self._latest("ATTITUDE").yaw  # radians

    # --- commands ----------------------------------------------------------
    def set_mode(self, name, timeout=5):
        mapping = self.m.mode_mapping()
        if name not in mapping:
            raise FlightError(f"unknown mode {name}")
        self.m.set_mode(mapping[name])
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if self.mode == name:
                print(f"[fc] mode {name}")
                return
        raise FlightError(f"mode change to {name} refused")

    def arm(self, timeout=10):
        self.m.arducopter_arm()
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if self.armed():
                print("[fc] armed")
                return
        raise FlightError("arming refused (check pre-arm messages in Mission Planner)")

    def takeoff(self, alt_m, timeout=20):
        self.m.mav.command_long_send(
            self.m.target_system, self.m.target_component,
            mavutil.mavlink.MAV_CMD_NAV_TAKEOFF, 0, 0, 0, 0, 0, 0, 0, alt_m,
        )
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if self.mode != "GUIDED":
                raise FlightError("pilot took over during takeoff")
            if -self.position()[2] >= alt_m * 0.9:
                print(f"[fc] at {alt_m:.1f} m")
                return
        raise FlightError("takeoff timed out")

    def goto_local(self, x, y, z, yaw):
        """Fly to an absolute local NED point while pointing at yaw (rad)."""
        self.m.mav.set_position_target_local_ned_send(
            self._ms(), self.m.target_system, self.m.target_component,
            mavutil.mavlink.MAV_FRAME_LOCAL_NED, _POS_YAW_MASK,
            x, y, z, 0, 0, 0, 0, 0, 0, yaw, 0,
        )

    def wait_reached(self, x, y, z, yaw, tol_m=0.4, timeout=20):
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if self.mode != "GUIDED":
                raise FlightError("pilot took over")
            self.goto_local(x, y, z, yaw)  # resend: ArduPilot drops stale targets
            px, py, pz = self.position()
            if math.dist((px, py, pz), (x, y, z)) < tol_m:
                return
            time.sleep(0.2)
        raise FlightError("did not reach target in time")

    def land(self):
        self.set_mode("LAND")
