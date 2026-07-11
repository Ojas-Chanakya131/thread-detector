"""
Central configuration for the thread detector.

All tunable parameters live here so you can adjust detection behaviour
(especially when re-tuning on the Raspberry Pi against real camera
lighting) without editing the detection logic in detector.py.

Tuning notes:
- BLOCK_SIZE : adaptiveThreshold neighbourhood. MUST be an odd integer.
               Larger -> smoother, ignores fine texture. Smaller -> more
               local detail (and more texture noise). Try 25-51.
- C          : constant subtracted from the local mean. Higher -> fewer
               pixels called foreground. Lower -> more. Try 4-15.
- HOUGH_THRESH : Hough accumulator vote threshold. Higher -> only strong,
               well-defined lines survive (fewer false positives).
- MIN_LENGTH : shortest line (pixels) accepted. Set near the expected
               shadow length so short noise streaks are rejected.
- MAX_GAP    : max gap (pixels) bridged within a single line.
- MARGIN_X_PCT / MARGIN_Y_PCT : fraction cropped from each side before
               detection, to exclude frame edges / irrelevant borders.
"""

# --- Adaptive threshold ---
BLOCK_SIZE = 35          # odd integer
C = 8

# --- Region-of-interest crop (fraction removed from each side) ---
MARGIN_X_PCT = 0.25
MARGIN_Y_PCT = 0.10

# --- Hough line detection ---
HOUGH_THRESH = 76
MIN_LENGTH = 150
MAX_GAP = 5

# --- Camera capture (Raspberry Pi) ---
CAPTURE_RESOLUTION = (1280, 960)
CAPTURE_SETTLE_TIME = 1.5   # seconds to let auto-exposure settle


def as_dict():
    """Return all detection parameters as a kwargs dict for detect_thread()."""
    return {
        "block_size": BLOCK_SIZE,
        "c": C,
        "margin_x_pct": MARGIN_X_PCT,
        "margin_y_pct": MARGIN_Y_PCT,
        "min_length": MIN_LENGTH,
        "max_gap": MAX_GAP,
        "hough_thresh": HOUGH_THRESH,
    }