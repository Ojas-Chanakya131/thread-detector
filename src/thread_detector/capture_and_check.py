"""Capture a single photo from a USB camera and check for the thread."""
import time
import cv2

from thread_detector import config
from thread_detector.detector import detect_thread


def capture_image(resolution=None, settle_time=None, camera_index=0):
    """Capture one still frame (BGR) from a USB camera.

    Returns the frame in BGR order (OpenCV's native format), unlike the
    old Pi camera version which returned RGB.
    """
    resolution = config.CAPTURE_RESOLUTION if resolution is None else resolution
    settle_time = config.CAPTURE_SETTLE_TIME if settle_time is None else settle_time

    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        raise RuntimeError(f"Could not open USB camera at index {camera_index}")

    width, height = resolution
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    time.sleep(settle_time)  # let auto-exposure settle

    # Grab and discard a few frames — many USB cams buffer stale frames
    # and/or need a couple frames for exposure to stabilize.
    for _ in range(5):
        cap.read()

    ok, frame = cap.read()
    cap.release()

    if not ok or frame is None:
        raise RuntimeError("Failed to capture frame from USB camera")

    actual_h, actual_w = frame.shape[:2]
    if (actual_w, actual_h) != (width, height):
        print(
            f"Warning: requested {width}x{height} but camera returned "
            f"{actual_w}x{actual_h}. Resizing to match — check aspect ratio "
            f"if thread-detection coordinates depend on exact framing."
        )
        frame = cv2.resize(frame, (width, height), interpolation=cv2.INTER_AREA)

    return frame


def main():
    frame_bgr = capture_image()
    cv2.imwrite("latest_capture.jpg", frame_bgr)

    thread_ok, annotated = detect_thread(frame_bgr, is_bgr=True)
    cv2.imwrite("latest_result.jpg", annotated)

    status = "THREAD INTACT" if thread_ok else "THREAD BROKEN"
    print(status)
    return thread_ok


if __name__ == "__main__":
    main()