"""
HandSpeak — central configuration.
Adjust these values to tune detection and appearance without touching other modules.
"""

# ── Camera ────────────────────────────────────────────────────────────
CAMERA_INDEX = 0          # try 1 or 2 if default camera fails
FRAME_WIDTH  = 640
FRAME_HEIGHT = 480

# ── MediaPipe ─────────────────────────────────────────────────────────
MAX_HANDS            = 1
DETECTION_CONFIDENCE = 0.72
TRACKING_CONFIDENCE  = 0.72

# ── Gesture recognition ───────────────────────────────────────────────
GESTURE_COOLDOWN  = 1.2    # seconds between consecutive triggers (prevents accidental repeats)
SWIPE_HISTORY_LEN = 20     # frames of wrist-x history kept for swipe detection
SWIPE_THRESHOLD   = 0.18   # fraction of frame width required for a valid swipe
SWIPE_MIN_FRAMES  = 6      # minimum frames a swipe must span

# Thumb threshold: fraction of normalised frame height
THUMB_UP_MARGIN   = 0.12   # thumb tip must be this far above wrist.y
THUMB_DOWN_MARGIN = 0.06   # thumb tip must be this far below wrist.y

# ── Demo slides ───────────────────────────────────────────────────────
SLIDES = [
    "Welcome to HandSpeak",
    "Problem Statement",
    "Related Work",
    "Design Goals",
    "System Architecture",
    "Gesture Vocabulary",
    "User Interface Design",
    "Evaluation Plan",
    "Results & Discussion",
    "Conclusion",
    "Thank You!",
]

# ── MediaPipe model (downloaded automatically on first run) ───────────
import os as _os
MODEL_PATH = _os.path.join(_os.path.dirname(__file__), "..", "models", "hand_landmarker.task")
del _os

# ── UI colours ────────────────────────────────────────────────────────
BG       = "#0d1117"
BG_PANEL = "#161b22"
BG_CARD  = "#21262d"
ACCENT   = "#58a6ff"
GREEN    = "#3fb950"
RED      = "#f85149"
AMBER    = "#d29922"
TEXT     = "#e6edf3"
SUBTEXT  = "#8b949e"
TEXT_DIM = "#484f58"
