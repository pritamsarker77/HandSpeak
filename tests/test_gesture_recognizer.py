"""
Unit tests for GestureRecognizer.
Run with:  python -m pytest tests/ -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import time
import pytest
from gesture_recognizer import GestureRecognizer


# ---------------------------------------------------------------------------
# Helpers — synthetic landmark builders
# ---------------------------------------------------------------------------

def _make_lm(wrist_y=0.8, thumb_tip_y=None, fingers_up=True):
    """
    Build a minimal 21-landmark list as (x, y, z) tuples.
    Uses anatomically plausible y positions; x and z are fixed.
    """
    lm = [(0.5, 0.8, 0.0)] * 21  # default: all at wrist level

    # Wrist
    lm[0] = (0.5, wrist_y, 0.0)

    # Thumb (tip = index 4, mcp = index 2)
    if thumb_tip_y is None:
        # Default: thumb slightly above wrist
        thumb_tip_y = wrist_y - 0.05
    lm[4] = (0.5 + 0.1, thumb_tip_y, 0.0)
    lm[2] = (0.5 + 0.08, wrist_y - 0.05, 0.0)  # thumb MCP

    # Fingers: tips at indices 8,12,16,20; PIPs at 6,10,14,18
    finger_tips = [8, 12, 16, 20]
    finger_pips = [6, 10, 14, 18]
    for tip_i, pip_i in zip(finger_tips, finger_pips):
        if fingers_up:
            lm[pip_i] = (0.5, wrist_y - 0.1, 0.0)
            lm[tip_i] = (0.5, wrist_y - 0.2, 0.0)  # tip above pip → extended
        else:
            lm[pip_i] = (0.5, wrist_y - 0.1, 0.0)
            lm[tip_i] = (0.5, wrist_y - 0.05, 0.0)  # tip below pip → curled

    return lm


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

class TestNoneWhenNoHand:
    def test_none_on_empty(self):
        gr = GestureRecognizer()
        assert gr.update(None) == "NONE"


class TestOpenPalm:
    def test_detects_open_palm(self):
        gr = GestureRecognizer()
        lm = _make_lm(wrist_y=0.8, thumb_tip_y=0.68, fingers_up=True)
        # May need a couple of frames before swipe history fills; use a fresh recognizer
        result = gr.update(lm)
        assert result == "OPEN_PALM"

    def test_no_open_palm_when_fingers_curled(self):
        gr = GestureRecognizer()
        lm = _make_lm(wrist_y=0.8, thumb_tip_y=0.68, fingers_up=False)
        result = gr.update(lm)
        assert result != "OPEN_PALM"


class TestThumbsUp:
    def test_detects_thumbs_up(self):
        gr = GestureRecognizer()
        # Fingers curled, thumb well above wrist
        lm = _make_lm(wrist_y=0.8, thumb_tip_y=0.60, fingers_up=False)
        result = gr.update(lm)
        assert result == "THUMBS_UP"

    def test_no_thumbs_up_when_fingers_extended(self):
        gr = GestureRecognizer()
        lm = _make_lm(wrist_y=0.8, thumb_tip_y=0.60, fingers_up=True)
        result = gr.update(lm)
        # Open palm should be detected, not thumbs up
        assert result != "THUMBS_UP"


class TestThumbsDown:
    def test_detects_thumbs_down(self):
        gr = GestureRecognizer()
        # Fingers curled, thumb well below wrist (inverted hand)
        lm = _make_lm(wrist_y=0.3, thumb_tip_y=0.40, fingers_up=False)
        result = gr.update(lm)
        assert result == "THUMBS_DOWN"


class TestCooldown:
    def test_no_double_trigger(self):
        gr = GestureRecognizer()
        lm = _make_lm(wrist_y=0.8, thumb_tip_y=0.60, fingers_up=False)
        first  = gr.update(lm)
        second = gr.update(lm)  # should be suppressed by cooldown
        assert first == "THUMBS_UP"
        assert second == "NONE"


class TestSwipe:
    def _feed_swipe(self, gr, start_x, end_x, frames=20):
        """Feed a linear wrist movement across N frames."""
        step = (end_x - start_x) / (frames - 1)
        results = []
        for i in range(frames):
            x = start_x + step * i
            lm = list(_make_lm(wrist_y=0.8, thumb_tip_y=0.75, fingers_up=False))
            lm[0] = (x, 0.8, 0.0)   # wrist x changes each frame
            results.append(gr.update(lm))
        return results

    def test_swipe_right(self):
        gr = GestureRecognizer()
        results = self._feed_swipe(gr, start_x=0.1, end_x=0.5, frames=20)
        assert "SWIPE_RIGHT" in results

    def test_swipe_left(self):
        gr = GestureRecognizer()
        results = self._feed_swipe(gr, start_x=0.5, end_x=0.1, frames=20)
        assert "SWIPE_LEFT" in results

    def test_no_swipe_on_small_movement(self):
        gr = GestureRecognizer()
        results = self._feed_swipe(gr, start_x=0.3, end_x=0.35, frames=20)
        assert "SWIPE_RIGHT" not in results


class TestReset:
    def test_reset_clears_cooldown(self):
        gr = GestureRecognizer()
        lm = _make_lm(wrist_y=0.8, thumb_tip_y=0.60, fingers_up=False)
        gr.update(lm)      # fires THUMBS_UP, starts cooldown
        gr.reset()         # clears cooldown
        result = gr.update(lm)
        assert result == "THUMBS_UP"
