"""Status light: tells people nearby what the drone is about to do.

Each state has a colour and a pattern so it can be read from a distance:

    BOOT        white breathing          Pi is starting
    READY       solid green              safe to hold, waiting for a command
    ARMING      amber fast blink         motors about to spin: hands clear
    FLYING_OUT  blue double pulse        moving away from you
    HOLD        solid blue               holding position, framing the shot
    COUNTDOWN   white blink, speeding up photo in 3..2..1
    CAPTURE     full white flash         photo taken
    RETURNING   cyan slow pulse          coming back to you
    LANDING     amber breathing          descending
    ERROR       red fast blink           mission aborted / pilot take over
    LOW_BATTERY red double blink         land soon

The pattern runs in a background thread so the mission code never waits on it.
"""

import math
import threading
import time
from enum import Enum


class State(Enum):
    OFF = "off"
    BOOT = "boot"
    READY = "ready"
    ARMING = "arming"
    FLYING_OUT = "flying_out"
    HOLD = "hold"
    COUNTDOWN = "countdown"
    CAPTURE = "capture"
    RETURNING = "returning"
    LANDING = "landing"
    ERROR = "error"
    LOW_BATTERY = "low_battery"


WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
AMBER = (255, 120, 0)
BLUE = (0, 60, 255)
CYAN = (0, 200, 200)
RED = (255, 0, 0)
BLACK = (0, 0, 0)


class _ConsolePixels:
    """Stand-in used on a laptop: prints state changes instead of lighting LEDs."""

    def __init__(self, n):
        self.n = n
        self._buf = [BLACK] * n

    def __setitem__(self, i, colour):
        self._buf[i] = colour

    def fill(self, colour):
        self._buf = [colour] * self.n

    def show(self):
        pass


class _RGBWPixels:
    """Wraps an RGBW strip so the rest of the code can use (r, g, b)."""

    def __init__(self, px):
        self._px = px
        self.n = len(px)

    @staticmethod
    def _w(c):
        w = min(c)  # pull the shared white part onto the white die
        return (c[0] - w, c[1] - w, c[2] - w, w)

    def __setitem__(self, i, colour):
        self._px[i] = self._w(colour)

    def fill(self, colour):
        self._px.fill(self._w(colour))

    def show(self):
        self._px.show()


def _open_pixels(count, pin, brightness, rgbw=True):
    try:
        import board  # type: ignore
        import neopixel  # type: ignore

        px = neopixel.NeoPixel(
            getattr(board, f"D{pin}"),
            count,
            brightness=brightness,
            auto_write=False,
            pixel_order=neopixel.GRBW if rgbw else neopixel.GRB,
        )
        return _RGBWPixels(px) if rgbw else px
    except Exception as exc:  # not on a Pi, or no root
        print(f"[led] hardware not available ({exc}); using console output")
        return _ConsolePixels(count)


def _scale(colour, k):
    return tuple(int(c * k) for c in colour)


class StatusLight:
    def __init__(self, count=1, pin=18, brightness=0.6, rgbw=True):
        self.n = count
        self.px = _open_pixels(count, pin, brightness, rgbw)
        self._state = State.OFF
        self._since = time.monotonic()
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    # public -----------------------------------------------------------
    def set(self, state: State):
        with self._lock:
            if state != self._state:
                print(f"[led] {state.value}")
                self._state = state
                self._since = time.monotonic()

    def close(self):
        self._stop.set()
        self._thread.join(timeout=1)
        self.px.fill(BLACK)
        self.px.show()

    # animation loop -----------------------------------------------------
    def _run(self):
        while not self._stop.is_set():
            with self._lock:
                state, t = self._state, time.monotonic() - self._since
            self._draw(state, t)
            self.px.show()
            time.sleep(0.02)  # 50 fps

    def _blink(self, colour, hz, duty=0.5, t=0.0):
        on = (t * hz) % 1.0 < duty
        self.px.fill(colour if on else BLACK)

    def _breathe(self, colour, period, t):
        k = 0.15 + 0.85 * (0.5 - 0.5 * math.cos(2 * math.pi * t / period))
        self.px.fill(_scale(colour, k))

    def _chase(self, colour, hz, t, outward=True):
        if self.n == 1:
            # One LED: outward = quick double pulse, inward = slow pulse.
            if outward:
                ph = t % 1.0
                self.px.fill(colour if ph < 0.12 or 0.25 < ph < 0.37 else _scale(colour, 0.1))
            else:
                self._breathe(colour, 0.8, t)
            return
        pos = int(t * hz * self.n) % self.n
        if not outward:
            pos = self.n - 1 - pos
        self.px.fill(_scale(colour, 0.1))
        self.px[pos] = colour

    def _draw(self, s, t):
        if s == State.OFF:
            self.px.fill(BLACK)
        elif s == State.BOOT:
            self._breathe(WHITE, 2.0, t)
        elif s == State.READY:
            self.px.fill(GREEN)
        elif s == State.ARMING:
            self._blink(AMBER, 5, t=t)
        elif s == State.FLYING_OUT:
            self._chase(BLUE, 1.5, t, outward=True)
        elif s == State.HOLD:
            self.px.fill(BLUE)
        elif s == State.COUNTDOWN:
            hz = 1 + 2 * t  # blinks get faster as the shot gets closer
            self._blink(WHITE, hz, t=t)
        elif s == State.CAPTURE:
            self.px.fill(WHITE)
        elif s == State.RETURNING:
            self._chase(CYAN, 1.5, t, outward=False)
        elif s == State.LANDING:
            self._breathe(AMBER, 1.0, t)
        elif s == State.ERROR:
            self._blink(RED, 6, t=t)
        elif s == State.LOW_BATTERY:
            phase = t % 1.2
            self.px.fill(RED if phase < 0.15 or 0.3 < phase < 0.45 else BLACK)
