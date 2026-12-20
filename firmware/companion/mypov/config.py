"""All tunable numbers live here so they are easy to find and change."""

from dataclasses import dataclass


@dataclass
class Config:
    # Link to the flight controller (MicoAir H743 UART <-> Pi GPIO14/15).
    # For the ArduPilot simulator on a laptop use "udp:127.0.0.1:14550".
    mavlink_url: str = "/dev/serial0"
    mavlink_baud: int = 921600

    # Status light: one Adafruit NeoPixel RGBW Mini Button (SK6812) on GPIO18.
    led_count: int = 1
    led_rgbw: bool = True
    led_pin: int = 18
    led_brightness: float = 0.6  # 0..1, bright enough to see in daylight

    # Selfie mission defaults.
    takeoff_alt_m: float = 2.0
    selfie_distance_m: float = 4.0
    selfie_extra_height_m: float = 0.5
    countdown_s: int = 3
    photos_per_shot: int = 3

    # Safety limits. ArduPilot's own failsafes (battery, RC loss, fence)
    # stay on; these are an extra layer on the Pi side.
    max_distance_m: float = 15.0
    max_alt_m: float = 10.0
    min_battery_pct: int = 40
    move_timeout_s: float = 20.0

    photo_dir: str = "/home/pi/photos"
