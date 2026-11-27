# HandSpeak — Webcam Gesture Interface

> A human-computer interaction research prototype that lets users control a presentation
> using hand gestures detected by a standard laptop webcam — no special hardware required.

---

## Table of Contents

1. [Overview](#overview)
2. [HCI Motivation](#hci-motivation)
3. [Problem Statement](#problem-statement)
4. [Features](#features)
5. [Gesture Reference](#gesture-reference)
6. [Architecture](#architecture)
7. [Technology Stack](#technology-stack)
8. [Installation](#installation)
9. [How to Run](#how-to-run)
10. [How Gesture Recognition Works](#how-gesture-recognition-works)
11. [HCI Design Decisions](#hci-design-decisions)
12. [Usability Testing Plan](#usability-testing-plan)
13. [Known Limitations](#known-limitations)
14. [Future Improvements](#future-improvements)
15. [Project Structure](#project-structure)
16. [Screenshots](#screenshots)
17. [Credits](#credits)

---

## Overview

HandSpeak is a webcam-based gesture interface built as an HCI portfolio project.
It captures video from a laptop webcam, detects hand landmarks using MediaPipe,
classifies five gesture types in real time, and maps each gesture to a presentation
control action (next slide, previous slide, select, cancel, pause).

The project is designed to demonstrate not just technical implementation but
**the human-centred design thinking** behind building a usable gesture interface.

---

## HCI Motivation

Conventional presentation control tools — remote clickers, keyboards, mice — have several limitations:

- They tether the presenter physically or cognitively to a device.
- Clicking or typing interrupts the natural flow of presenting.
- They create a barrier between speaker and audience.

Gesture-based interaction offers the possibility of a more embodied, natural control mode.
However, the central HCI challenge is not "can the computer detect gestures?" but
**"can people learn, perform, and trust these gestures reliably enough to use them?"**

HandSpeak is built to explore that question through design, implementation, and planned user evaluation.

---

## Problem Statement

> How can a webcam-based gesture interface be designed so that users can understand, learn,
> and perform gestures easily and reliably — without special training or hardware?

For the full analysis, see [`docs/problem-definition.md`](docs/problem-definition.md).

---

## Features

### Implemented

- [x] Live webcam capture and display (selfie-mode mirror)
- [x] Real-time hand landmark detection via MediaPipe (21 keypoints)
- [x] Hand skeleton overlay drawn on video feed
- [x] Five gesture classifiers: Open Palm, Thumbs Up, Thumbs Down, Swipe Right, Swipe Left
- [x] Gesture cooldown / debouncing (1.2 s) to prevent accidental repeats
- [x] Swipe detection via temporal wrist-position tracking (not single-frame)
- [x] Minimum swipe threshold (18% frame width) to filter casual hand movement
- [x] On-frame gesture badge (top-left) with semi-transparent overlay
- [x] On-frame status bar (Active / Paused indicator)
- [x] Hand-detected indicator dot (green / grey)
- [x] Right control panel: current slide, gesture, action, status
- [x] Persistent gesture guide card (feedforward for new users)
- [x] Start / Pause toggle button (keyboard-accessible alternative to gesture)
- [x] Reset button (returns to slide 1, clears state)
- [x] Camera error handling with informative placeholder frame
- [x] FPS counter
- [x] Explicit start/stop interaction model (paused by default)
- [x] Clean modular codebase (5 modules + config + main)
- [x] Unit tests for gesture recogniser
- [x] Manual test checklist
- [x] Full HCI documentation (3 docs + results template)

### Planned / To be evaluated

- [ ] Usability study with 5–8 participants
- [ ] Measurement of task completion rates, error rates, SUS score
- [ ] Keyboard shortcut support (Space = toggle, Arrow keys = slides)
- [ ] Audio feedback option (accessibility)
- [ ] Confidence score visualisation
- [ ] Adjustable cooldown and swipe threshold in-app

---

## Gesture Reference

| Gesture | Description | Action |
|---------|-------------|--------|
| **Open Palm** | All fingers extended, palm facing camera | Start / Pause gesture control |
| **Thumbs Up** | Closed fist, thumb pointing up | Select / Confirm |
| **Thumbs Down** | Closed fist, thumb pointing down | Cancel / Back |
| **Swipe Right** | Move entire hand rightward (from user's perspective) | Next slide |
| **Swipe Left** | Move entire hand leftward | Previous slide |

**Important notes:**
- When the system is **Paused**, only Open Palm is active. All other gestures are ignored.
- After any gesture triggers, there is a **1.2-second cooldown** before the next can fire.
- Swipes require a minimum movement of approximately 18% of the camera frame width.

---

## Architecture

```
src/
├── main.py               Entry point; dependency check; launches Tkinter root
├── config.py             All tunable constants (camera index, thresholds, colours)
├── hand_detector.py      MediaPipe Hands wrapper (detect, draw, extract landmarks)
├── gesture_recognizer.py Stateful gesture classifier (posture + swipe + cooldown)
├── controller.py         Maps gesture keys → actions; manages slide + active state
└── ui.py                 Tkinter window; webcam loop via root.after(); all widgets
```

**Data flow per frame:**

```
OpenCV (capture) → flip (selfie)
      ↓
HandDetector.detect(frame)
      ↓
HandDetector.draw_landmarks(frame)   ← modifies frame for display
      ↓
HandDetector.get_normalized_landmarks()
      ↓
GestureRecognizer.update(landmarks)  ← stateful; returns gesture key
      ↓
Controller.handle_gesture(key)       ← updates slide + active state
      ↓
UI.refresh()                         ← updates all Tkinter widgets
      ↓
Show frame in video label
```

---

## Technology Stack

| Library | Version | Purpose |
|---------|---------|---------|
| Python | ≥ 3.9 | Language |
| OpenCV (`opencv-python`) | ≥ 4.8 | Webcam capture, frame manipulation, overlay drawing |
| MediaPipe | ≥ 0.10 | Hand landmark detection (21 keypoints per hand) |
| Pillow | ≥ 9.0 | Convert OpenCV BGR arrays to Tkinter-compatible PhotoImage |
| Tkinter | stdlib | GUI framework (included with Python) |

No machine-learning training is required. MediaPipe's pre-trained hand detector runs entirely from the installed package.

---

## Installation

### Prerequisites

- Python 3.9 or later ([python.org](https://www.python.org/downloads/))
- A working webcam (built-in or USB)
- Windows 10/11, macOS 12+, or Ubuntu 20.04+ (Linux requires `python3-tk`)

### Step-by-step (Windows)

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/HandSpeak.git
cd HandSpeak

# 2. Create a virtual environment (recommended)
python -m venv .venv
.venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Step-by-step (macOS / Linux)

```bash
git clone https://github.com/YOUR_USERNAME/HandSpeak.git
cd HandSpeak
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Linux only — install Tkinter if missing:
sudo apt-get install python3-tk
```

### Verify installation

```bash
python -c "import cv2, mediapipe, PIL; print('All dependencies OK')"
```

---

## How to Run

```bash
python src/main.py
```

The window opens with the webcam preview on the left and the control panel on the right.

**First use — quick start:**
1. Hold one hand in front of your webcam (30–80 cm away).
2. Watch the green "Hand detected" indicator appear (top-right of video).
3. Show an **Open Palm** to start interaction (you'll see "▶ Interaction resumed").
4. **Swipe right** to advance to the next slide.
5. **Swipe left** to go back.
6. **Thumbs up** to confirm, **thumbs down** to cancel.
7. Show **Open Palm** again to pause gesture control.

---

## How Gesture Recognition Works

### Hand landmark detection

MediaPipe Hands identifies 21 keypoints on the detected hand, numbered 0 (wrist)
through 20 (pinky tip). Each keypoint is returned as a normalised (x, y, z) coordinate
where x and y are fractions of frame width and height respectively, and y increases downward.

### Static posture classification

Finger extension is detected by comparing the y-coordinate of each fingertip to its
proximal interphalangeal (PIP) joint:
- `tip.y < pip.y` → finger extended upward
- `tip.y > pip.y` → finger curled

Thumb orientation is detected by comparing the thumb tip y-coordinate to the wrist:
- `thumb_tip.y < wrist.y - 0.12` → thumb pointing up (Thumbs Up)
- `thumb_tip.y > wrist.y + 0.06` → thumb pointing down (Thumbs Down)

### Swipe detection

The wrist (landmark 0) x-position is tracked across the last 20 frames.
A swipe is registered when `x_newest - x_oldest` exceeds ±0.18 (18% of frame width).
This requires a deliberate horizontal motion rather than a single-frame position check,
preventing accidental triggers from incidental hand movement.

### Cooldown

After any gesture fires, a 1.2-second cooldown suppresses further triggers.
The wrist history is also cleared on trigger to prevent swipe echo.

---

## HCI Design Decisions

### Why five gestures?

Miller's Law suggests human working memory handles 7 ± 2 items. Five gestures fit
comfortably within that limit, reducing cognitive load for new users.

### Why Open Palm for start/stop?

The open hand is a cross-cultural "stop" / "wait" signal. Using the same gesture for
both start and stop reduces the vocabulary size from 6 to 5. The toggle model (one gesture,
two states) is intuitive because pausing and resuming are conceptually opposite.

### Why an explicit activation model?

Keeping gesture control paused by default prevents accidental triggers while the user
is adjusting their setup. This follows Nielsen's principle of User Control and Freedom:
users should be in charge of when the system acts on their input.

### Why is the preview mirrored?

A mirrored (selfie) view means moving your hand right moves the preview hand right —
matching physical and virtual space. Without mirroring, swipe directions become confusing.

### Why landmark-based rather than image-based detection?

Colour/template-based gesture detection is brittle to lighting changes, skin tone, and camera angle.
MediaPipe's skeletal landmarks are invariant to these factors and are more robust across users.

For the full design rationale, see [`docs/hci-design.md`](docs/hci-design.md).

---

## Usability Testing Plan

A formal usability study with 5–8 participants is planned. The study will measure:

- Task completion rate across 5 scenario-based tasks
- Mean time and attempt count per task
- Number of accidental activations per session
- System Usability Scale (SUS) score
- Qualitative feedback via think-aloud and semi-structured interview

**No results are reported here because the study has not been conducted yet.**

The complete protocol is in [`docs/usability-testing.md`](docs/usability-testing.md).
The results template for data collection is in [`docs/results-template.md`](docs/results-template.md).

---

## Known Limitations

| Limitation | Detail |
|------------|--------|
| Lighting dependency | Poor lighting or harsh backlight reduces MediaPipe detection confidence |
| Camera angle | Works best when hand is roughly at chest–shoulder height, 30–80 cm from camera |
| Thumb gesture ambiguity | Thumbs Up / Down rely on wrist-relative y-position; unusual hand tilts may confuse detection |
| One hand only | Only the first detected hand is tracked |
| No physical accessibility fallback | Users with limited hand mobility cannot use the gesture interface (buttons provide partial workaround) |
| FPS on low-end hardware | MediaPipe requires a modern CPU; very old machines may drop below 15 FPS |
| Swipe vs. accidental movement | Very quick intentional repositioning of the hand can register as a swipe |

---

## Future Improvements

- [ ] Keyboard shortcuts (Space, Arrow keys) as full accessibility alternative
- [ ] Audio confirmation feedback (spoken gesture name or beep)
- [ ] Per-gesture confidence display using landmark consistency metrics
- [ ] User-adjustable cooldown and swipe threshold (settings panel)
- [ ] Save and load custom slide content (from text file or JSON)
- [ ] Multi-hand mode (two-hand gestures for zoom, rotate)
- [ ] Dark/light theme toggle
- [ ] Support for more gestures after evaluation shows users want them
- [ ] Packaging as a standalone executable (.exe / .app)

---

## Project Structure

```
HandSpeak/
├── README.md                     This file
├── requirements.txt              Python dependencies
├── .gitignore
│
├── src/
│   ├── main.py                   Entry point
│   ├── config.py                 All constants (camera, thresholds, colours)
│   ├── hand_detector.py          MediaPipe Hands wrapper
│   ├── gesture_recognizer.py     Gesture classification + cooldown + swipe
│   ├── controller.py             Slide state + gesture-to-action mapping
│   └── ui.py                     Tkinter window and update loop
│
├── docs/
│   ├── problem-definition.md     HCI problem, target users, research questions
│   ├── hci-design.md             Design rationale, gesture vocabulary, feedback design
│   ├── usability-testing.md      Study protocol (5–8 participants planned)
│   └── results-template.md       Data collection template (fill after study)
│
├── tests/
│   ├── test_gesture_recognizer.py   Automated unit tests (pytest)
│   └── manual_test_checklist.md     Manual QA checklist
│
└── screenshots/
    └── (add screenshots here after running the app)
```

---

## Screenshots

> Screenshots will be added after capturing the running application.
> To take a screenshot yourself: run `python src/main.py`, then use Windows Snipping Tool
> (Win + Shift + S) or macOS Screenshot (Cmd + Shift + 4).

Suggested screenshots to capture:
1. Main window — no hand detected (paused state)
2. Main window — hand detected, open palm gesture (active state)
3. Close-up of gesture badge overlay on video
4. Right panel showing slide title and action feedback

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Camera not available" on startup | Try changing `CAMERA_INDEX` in `src/config.py` from `0` to `1` or `2` |
| `ModuleNotFoundError: No module named 'cv2'` | Run `pip install -r requirements.txt` in your virtual environment |
| `ModuleNotFoundError: No module named 'tkinter'` | On Linux: `sudo apt-get install python3-tk` |
| MediaPipe protobuf error | Upgrade: `pip install --upgrade mediapipe` |
| Gestures not detected | Ensure your hand is well-lit (face a window); avoid wearing gloves |
| FPS below 10 | Close other applications; reduce `FRAME_WIDTH`/`FRAME_HEIGHT` in `config.py` |
| Thumbs up not registering | Hold thumb pointing more directly upward; avoid tilting the hand sideways |
| Accidental swipes | Increase `SWIPE_THRESHOLD` in `config.py` (try `0.22`) |

---

## Credits

- **Developer:** [Your Name] — CSE student, [University Name]
- **Hand landmark detection:** [MediaPipe Hands](https://mediapipe.readthedocs.io/en/latest/solutions/hands.html) by Google
- **Computer vision:** [OpenCV](https://opencv.org/)
- **HCI framework:** This project applies concepts from Nielsen (1994) usability heuristics,
  Miller (1956) working memory, and Fitts (1954) pointing law.

---

## License

MIT License — see [LICENSE](LICENSE) if added.

---

*This project was built as part of an HCI portfolio. No user research results are claimed
until the usability study described in `docs/usability-testing.md` has been conducted.*
