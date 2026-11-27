"""
HandSpeak — Hand Detector (MediaPipe 1.x Tasks API)

MediaPipe 1.x removed mp.solutions.hands. This module uses the
Tasks API (HandLandmarker) which requires a .task model file.
The model is downloaded automatically on first run (~25 MB).
"""

import os
import time
import urllib.request

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision as mp_vision

# Hand skeleton connections (MediaPipe topology — 21 landmarks)
_HAND_CONNECTIONS = [
    # Thumb
    (0, 1), (1, 2), (2, 3), (3, 4),
    # Index finger
    (5, 6), (6, 7), (7, 8),
    # Middle finger
    (9, 10), (10, 11), (11, 12),
    # Ring finger
    (13, 14), (14, 15), (15, 16),
    # Pinky
    (17, 18), (18, 19), (19, 20),
    # Palm (knuckle row + wrist)
    (0, 5), (5, 9), (9, 13), (13, 17), (0, 17),
]

MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/"
    "hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
)


def _ensure_model(model_path: str) -> bool:
    """Download the hand landmark model if not already present. Returns True on success."""
    if os.path.exists(model_path):
        return True
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    print(f"First run: downloading hand landmark model (~25 MB) to {model_path} …")
    print("This happens once. Please wait …", flush=True)
    try:
        urllib.request.urlretrieve(MODEL_URL, model_path)
        print("Model downloaded successfully.", flush=True)
        return True
    except Exception as exc:
        print(f"\nERROR: Could not download model: {exc}")
        print("Check your internet connection and try again.")
        return False


class HandDetector:
    """
    Detects one hand per frame using the MediaPipe 1.x HandLandmarker Tasks API.
    Landmarks are returned as (x, y, z) triples normalised to [0, 1].
    """

    def __init__(
        self,
        max_hands: int = 1,
        detection_confidence: float = 0.72,
        tracking_confidence: float = 0.72,
        model_path: str = "",
    ):
        if not _ensure_model(model_path):
            raise RuntimeError(
                "Hand landmark model could not be downloaded. "
                "Check your internet connection."
            )

        options = mp_vision.HandLandmarkerOptions(
            base_options=mp_python.BaseOptions(model_asset_path=model_path),
            running_mode=mp_vision.RunningMode.VIDEO,
            num_hands=max_hands,
            min_hand_detection_confidence=detection_confidence,
            min_hand_presence_confidence=0.5,
            min_tracking_confidence=tracking_confidence,
        )
        self._landmarker = mp_vision.HandLandmarker.create_from_options(options)
        self._start_ms = int(time.monotonic() * 1000)

    # ------------------------------------------------------------------
    # Public API (same interface as the old MediaPipe 0.x wrapper)
    # ------------------------------------------------------------------

    def detect(self, frame_bgr):
        """
        Run detection on a BGR frame.
        Returns a HandLandmarkerResult (or None on error).
        """
        rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        mp_img = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        timestamp_ms = int(time.monotonic() * 1000) - self._start_ms
        return self._landmarker.detect_for_video(mp_img, timestamp_ms)

    def draw_landmarks(self, frame_bgr, results):
        """Draw the hand skeleton on the frame in-place."""
        if not results or not results.hand_landmarks:
            return
        h, w = frame_bgr.shape[:2]
        pts = [
            (int(lm.x * w), int(lm.y * h))
            for lm in results.hand_landmarks[0]
        ]
        # Connections
        for start, end in _HAND_CONNECTIONS:
            cv2.line(frame_bgr, pts[start], pts[end], (50, 200, 255), 2, cv2.LINE_AA)
        # Landmark dots
        for pt in pts:
            cv2.circle(frame_bgr, pt, 5, (0, 255, 180), -1, cv2.LINE_AA)
        # Wrist dot (larger)
        cv2.circle(frame_bgr, pts[0], 7, (0, 220, 255), -1, cv2.LINE_AA)

    def get_normalized_landmarks(self, results):
        """
        Return first hand's landmarks as a list of (x, y, z) in [0, 1].
        y increases downward. Returns None when no hand is detected.
        """
        if not results or not results.hand_landmarks:
            return None
        return [(lm.x, lm.y, lm.z) for lm in results.hand_landmarks[0]]

    def release(self):
        """Free the landmarker resources."""
        self._landmarker.close()
