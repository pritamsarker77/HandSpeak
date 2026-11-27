"""
HandSpeak — Controller
Maps recognised gesture keys to interface actions and maintains application state.
"""

from config import SLIDES


class Controller:
    """
    Manages slide state and translates gesture events into human-readable actions.

    State:
        is_active      — whether gesture control is currently enabled
        current_index  — index into the SLIDES list
        last_action    — description of the most recent triggered action
    """

    def __init__(self, slides=None):
        self.slides = slides if slides is not None else SLIDES
        self.current_index = 0
        self.is_active = False
        self.last_action = "—"

    # ------------------------------------------------------------------
    # Gesture → action mapping
    # ------------------------------------------------------------------

    def handle_gesture(self, gesture_key: str):
        """
        Process a gesture key and update state accordingly.
        Returns a human-readable action description, or None if nothing changed.
        """
        if gesture_key == "NONE":
            return None

        # Open palm always toggles active/paused, even when paused
        if gesture_key == "OPEN_PALM":
            return self._toggle_active()

        # All other gestures are ignored while paused
        if not self.is_active:
            return None

        if gesture_key == "SWIPE_RIGHT":
            return self._next_slide()
        if gesture_key == "SWIPE_LEFT":
            return self._prev_slide()
        if gesture_key == "THUMBS_UP":
            return self._select()
        if gesture_key == "THUMBS_DOWN":
            return self._cancel()

        return None

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def _toggle_active(self) -> str:
        self.is_active = not self.is_active
        action = "▶ Interaction resumed" if self.is_active else "⏸ Interaction paused"
        self.last_action = action
        return action

    def _next_slide(self) -> str:
        if self.current_index < len(self.slides) - 1:
            self.current_index += 1
            action = f"→ Slide {self.current_index + 1}: {self.current_slide()}"
        else:
            action = "→ Already at last slide"
        self.last_action = action
        return action

    def _prev_slide(self) -> str:
        if self.current_index > 0:
            self.current_index -= 1
            action = f"← Slide {self.current_index + 1}: {self.current_slide()}"
        else:
            action = "← Already at first slide"
        self.last_action = action
        return action

    def _select(self) -> str:
        action = f"✓ Selected: {self.current_slide()}"
        self.last_action = action
        return action

    def _cancel(self) -> str:
        action = "✗ Cancelled"
        self.last_action = action
        return action

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def current_slide(self) -> str:
        return self.slides[self.current_index]

    def progress_text(self) -> str:
        return f"Slide {self.current_index + 1} of {len(self.slides)}"

    def reset(self):
        self.current_index = 0
        self.is_active = False
        self.last_action = "—"
