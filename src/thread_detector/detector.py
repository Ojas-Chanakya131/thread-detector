"""Core thread-detection pipeline (shared by live capture and test scripts)."""
import cv2
import numpy as np

from thread_detector import config


def detect_thread(frame,
                  block_size=None,
                  c=None,
                  margin_x_pct=None,
                  margin_y_pct=None,
                  min_length=None,
                  max_gap=None,
                  hough_thresh=None,
                  is_bgr=False):
    """
    Detect the thread's shadow line in an image.

    Any parameter left as None falls back to the value in config.py.
    Pass a value explicitly to override the config for a single call
    (useful for quick tuning experiments).

    Args:
        frame: input image as a numpy array (grayscale, RGB, or BGR).
        block_size: adaptiveThreshold neighborhood size (odd int).
        c: adaptiveThreshold constant subtracted from mean.
        margin_x_pct / margin_y_pct: fraction cropped from each side.
        min_length: minimum line length for HoughLinesP.
        max_gap: max gap between line segments to bridge.
        hough_thresh: Hough accumulator threshold.
        is_bgr: set True if frame came from cv2.imread (BGR order).

    Returns:
        (thread_present: bool, annotated: np.ndarray)
    """
    # Fall back to config defaults for any unset parameter.
    block_size = config.BLOCK_SIZE if block_size is None else block_size
    c = config.C if c is None else c
    margin_x_pct = config.MARGIN_X_PCT if margin_x_pct is None else margin_x_pct
    margin_y_pct = config.MARGIN_Y_PCT if margin_y_pct is None else margin_y_pct
    min_length = config.MIN_LENGTH if min_length is None else min_length
    max_gap = config.MAX_GAP if max_gap is None else max_gap
    hough_thresh = config.HOUGH_THRESH if hough_thresh is None else hough_thresh

    if frame.ndim == 3:
        code = cv2.COLOR_BGR2GRAY if is_bgr else cv2.COLOR_RGB2GRAY
        gray = cv2.cvtColor(frame, code)
    else:
        gray = frame

    mono = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, blockSize=block_size, C=c
    )

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    cleaned = cv2.morphologyEx(mono, cv2.MORPH_OPEN, kernel)

    rows, cols = cleaned.shape
    mx = int(cols * margin_x_pct)
    my = int(rows * margin_y_pct)
    center = cleaned[my:rows - my, mx:cols - mx]

    inv = cv2.bitwise_not(center)  # thread shadow is black -> invert for Hough
    lines = cv2.HoughLinesP(
        inv, 1, np.pi / 180,
        threshold=hough_thresh,
        minLineLength=min_length,
        maxLineGap=max_gap
    )

    annotated = cv2.cvtColor(center, cv2.COLOR_GRAY2BGR)
    thread_present = lines is not None

    if thread_present:
        for line in lines:
            # Flatten to 4 values so this works whether OpenCV returns
            # shape (N, 1, 4) or (N, 4).
            x1, y1, x2, y2 = line.reshape(-1)[:4]
            cv2.line(annotated, (int(x1), int(y1)), (int(x2), int(y2)),
                     (0, 0, 255), 2)

    return thread_present, annotated    