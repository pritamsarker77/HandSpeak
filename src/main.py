"""
HandSpeak — Entry point.

Run from the project root:
    python src/main.py
"""

import sys
import os

# Allow sibling modules (config, hand_detector, etc.) to be imported
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Check dependencies before importing anything else so the error is readable
_REQUIRED = {
    "cv2":       "opencv-python",
    "mediapipe": "mediapipe",
    "PIL":       "Pillow",
}
_missing = []
for _mod, _pkg in _REQUIRED.items():
    try:
        __import__(_mod)
    except ImportError:
        _missing.append(_pkg)

if _missing:
    print("=" * 60)
    print("Missing dependencies. Install them with:")
    print()
    print(f"    pip install {' '.join(_missing)}")
    print()
    print("Or install everything at once:")
    print()
    print("    pip install -r requirements.txt")
    print("=" * 60)
    sys.exit(1)

import tkinter as tk
from ui import HandSpeakApp


def main():
    root = tk.Tk()
    app = HandSpeakApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    try:
        root.mainloop()
    except KeyboardInterrupt:
        app.on_close()


if __name__ == "__main__":
    main()
