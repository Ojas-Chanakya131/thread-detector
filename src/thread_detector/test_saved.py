"""Run the detector against pre-saved test images (no camera needed)."""
import sys
import cv2

from thread_detector.detector import detect_thread

# TODO: replace with your own test image path(s)
DEFAULT_TEST_IMAGE = "test_images/sample.jpg"


def check_image(path):
    frame = cv2.imread(path)  # loads as BGR
    if frame is None:
        print(f"ERROR: could not read image at '{path}'")
        return None

    thread_ok, annotated = detect_thread(frame, is_bgr=True)

    out_path = path.rsplit(".", 1)[0] + "_result.jpg"
    cv2.imwrite(out_path, annotated)

    status = "THREAD INTACT" if thread_ok else "THREAD BROKEN"
    print(f"{path}: {status}  (annotated saved to {out_path})")
    return thread_ok


def main():
    # accept image paths as command-line args, else use default
    paths = sys.argv[1:] if len(sys.argv) > 1 else [DEFAULT_TEST_IMAGE]
    for p in paths:
        check_image(p)


if __name__ == "__main__":
    main()