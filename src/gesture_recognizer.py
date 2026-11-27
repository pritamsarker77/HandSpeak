"""
HandSpeak — Gesture Recognizer

Converts MediaPipe normalized landmarks into named gesture events.

Gesture definitions (coordinate system: x right, y down, values 0-1):
  OPEN_PALM    — all four fingers extended upward
  THUMBS_UP    — four fingers curled, thumb tip well above wrist
  THUMBS_DOWN  — four fingers curled, thumb tip well below wrist
  SWIPE_RIGHT  — wrist x increases significantly across recent frames
  SWIPE_LEFT   — wrist x decreases significantly across recent frames
  NONE         — unrecognised or cooldown active
"""

import time
from collections import deque

from config import (
    GESTURE_COOLDOWN,
    SWIPE_HISTORY_LEN,
    SWIPE_THRESHOLD,
    SWIPE_MIN_FRAMES,
    THUMB_UP_MARGIN,
    THUMB_DOWN_MARGIN,
)

# MediaPipe landmark indices
WRIST        = 0
THUMB_CMC, THUMB_MCP, THUMB_IP, THUMB_TIP = 1, 2, 3, 4
INDEX_MCP,  INDEX_PIP,  INDEX_DIP,  INDEX_TIP  = 5,  6,  7,  8
MIDDLE_MCP, MIDDLE_PIP, MIDDLE_DIP, MIDDLE_TIP = 9,  10, 11, 12
RING_MCP,   RING_PIP,   RING_DIP,   RING_TIP   = 13, 14, 15, 16
PINKY_MCP,  PINKY_PIP,  PINKY_DIP,  PINKY_TIP  = 17, 18, 19, 20

FINGER_TIPS = (INDEX_TIP, MIDDLE_TIP, RING_TIP, PINKY_TIP)
FINGER_PIPS = (INDEX_PIP, MIDDLE_PIP, RING_PIP, PINKY_PIP)

# Human-readable names for each gesture key
GESTURE_NAMES = {
    "OPEN_PALM":   "Open Palm",
    "THUMBS_UP":   "Thumbs Up",
    "THUMBS_DOWN": "Thumbs Down",
    "SWIPE_RIGHT": "Swipe Right",
    "SWIPE_LEFT":  "Swipe Left",
    "NONE":        "None",
}


class GestureRecognizer:
    """Stateful gesture recogniser with cooldown and swipe history."""

    def __init__(self):
        self._wrist_history: deque = deque(maxlen=SWIPE_HISTORY_LEN)
        self._last_trigger_time: float = 0.0
        self._last_gesture: str = "NONE"

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def update(self, norm_landmarks) -> str:
        """
        Call once per frame with the current normalised landmarks (or None).
        Returns the triggered gesture key string (e.g. "THUMBS_UP") or "NONE".
        A non-NONE value is only returned once per cooldown window.
        """
        if norm_landmarks is None:
            self._wrist_history.clear()
            return "NONE"

        # Track wrist x for swipe detection
        self._wrist_history.append(norm_landmarks[WRIST][0])

        if self._in_cooldown():
            return "NONE"

        # Motion-based swipe has priority over static postures
        swipe = self._detect_swipe()
        if swipe:
            self._fire(swipe)
            return swipe

        posture = self._classify_posture(norm_landmarks)
        if posture != "NONE":
            self._fire(posture)
            return posture

        return "NONE"

    def reset(self):
        """Clear history and cooldown state."""
        self._wrist_history.clear()
        self._last_trigger_time = 0.0
        self._last_gesture = "NONE"

    @property
    def last_gesture(self) -> str:
        return self._last_gesture

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _in_cooldown(self) -> bool:
        return (time.monotonic() - self._last_trigger_time) < GESTURE_COOLDOWN

    def _fire(self, gesture_key: str):
        self._last_gesture = gesture_key
        self._last_trigger_time = time.monotonic()
        self._wrist_history.clear()  # prevent swipe re-trigger from stale history

    def _detect_swipe(self):
        """Detect a horizontal swipe from wrist-x history."""
        if len(self._wrist_history) < SWIPE_MIN_FRAMES:
            return None
        oldest = self._wrist_history[0]
        newest = self._wrist_history[-1]
        delta = newest - oldest  # positive = moved right in frame coords
        if abs(delta) >= SWIPE_THRESHOLD:
            return "SWIPE_RIGHT" if delta > 0 else "SWIPE_LEFT"
        return None

    def _classify_posture(self, lm) -> str:
        """Classify static hand posture from landmarks."""
        fingers_up = self._fingers_extended(lm)
        thumb_up   = self._thumb_pointing_up(lm)
        thumb_down = self._thumb_pointing_down(lm)

        # Open palm: all 4 fingers extended
        if all(fingers_up):
            return "OPEN_PALM"

        # Thumbs up: thumb up, all 4 fingers curled
        if thumb_up and not any(fingers_up):
            return "THUMBS_UP"

        # Thumbs down: thumb down, all 4 fingers curled
        if thumb_down and not any(fingers_up):
            return "THUMBS_DOWN"

        return "NONE"

    def _fingers_extended(self, lm) -> list:
        """Return True for each of [index, middle, ring, pinky] when extended."""
        return [lm[tip][1] < lm[pip][1] for tip, pip in zip(FINGER_TIPS, FINGER_PIPS)]

    def _thumb_pointing_up(self, lm) -> bool:
        """Thumb tip is significantly above the wrist (y decreases upward)."""
        return lm[THUMB_TIP][1] < lm[WRIST][1] - THUMB_UP_MARGIN

    def _thumb_pointing_down(self, lm) -> bool:
        """Thumb tip is significantly below the wrist."""
        return lm[THUMB_TIP][1] > lm[WRIST][1] + THUMB_DOWN_MARGIN
