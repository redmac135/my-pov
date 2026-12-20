"""Photo capture with the Camera Module 3 Wide (Picamera2)."""

import os
import time


class Camera:
    def __init__(self, photo_dir):
        self.photo_dir = photo_dir
        os.makedirs(photo_dir, exist_ok=True)
        try:
            from picamera2 import Picamera2  # type: ignore

            self.cam = Picamera2()
            self.cam.configure(self.cam.create_still_configuration())
            self.cam.start()
            # Continuous autofocus so the subject 3-5 m away stays sharp.
            try:
                from libcamera import controls  # type: ignore

                self.cam.set_controls({"AfMode": controls.AfModeEnum.Continuous})
            except Exception:
                pass
        except Exception as exc:
            print(f"[camera] not available ({exc}); photos will be simulated")
            self.cam = None

    def capture(self, tag="selfie"):
        name = time.strftime(f"{tag}_%Y%m%d_%H%M%S") + f"_{int(time.time()*1000)%1000:03d}.jpg"
        path = os.path.join(self.photo_dir, name)
        if self.cam is None:
            print(f"[camera] (simulated) {path}")
            return path
        self.cam.capture_file(path)
        print(f"[camera] saved {path}")
        return path

    def close(self):
        if self.cam is not None:
            self.cam.stop()
