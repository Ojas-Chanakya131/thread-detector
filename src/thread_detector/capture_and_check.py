"""Capture a single photo from the Pi camera and check for the thread."""
import time
import cv2
from picamera2 import Picamera2

from thread_detector import config
from thread_detector.detector import detect_thread


def capture_image(resolution=None, settle_time=None):
    """Capture one still frame (RGB) from the Pi camera."""
    resolution = config.CAPTURE_RESOLUTION if resolution is None else resolution
    settle_time = config.CAPTURE_SETTLE_TIME if settle_time is None else settle_time

    picam2 = Picamera2()
    cfg = picam2.create_still_configuration(main={"size": resolution})
    picam2.configure(cfg)
    picam2.start()
    time.sleep(settle_time)  # let auto-exposure settle
    frame = picam2.capture_array()
    picam2.stop()
    return frame


def main():
    frame = capture_image()
    cv2.imwrite("latest_capture.jpg", cv2.cvtColor(frame, cv2.COLOR_RGB2BGR))

    thread_ok, annotated = detect_thread(frame, is_bgr=False)
    cv2.imwrite("latest_result.jpg", annotated)

    status = "THREAD INTACT" if thread_ok else "THREAD BROKEN"
    print(status)
    return thread_ok


if __name__ == "__main__":
    main()