# HandSpeak — Manual Test Checklist

Complete this checklist before each demo or submission. Tick each item as PASS / FAIL / NOTES.

---

## 1. Setup & Startup

| # | Test | Result | Notes |
|---|------|--------|-------|
| 1.1 | `pip install -r requirements.txt` completes without errors | | |
| 1.2 | `python src/main.py` launches without errors | | |
| 1.3 | Tkinter window appears with correct layout | | |
| 1.4 | Webcam preview shows live video | | |
| 1.5 | App title "HandSpeak" is visible in right panel | | |

---

## 2. Webcam & Camera Error Handling

| # | Test | Result | Notes |
|---|------|--------|-------|
| 2.1 | App launches correctly when webcam is connected | | |
| 2.2 | App shows "Camera not available" placeholder when webcam is absent | | |
| 2.3 | App does not crash when webcam is unplugged mid-session | | |
| 2.4 | FPS counter updates in real time | | |

---

## 3. Hand Detection

| # | Test | Result | Notes |
|---|------|--------|-------|
| 3.1 | "Hand detected" indicator appears when hand is in frame | | |
| 3.2 | "No hand" indicator appears when hand leaves frame | | |
| 3.3 | MediaPipe skeleton (dots + lines) overlaid on hand | | |
| 3.4 | Skeleton tracks hand movement smoothly | | |
| 3.5 | Detection works in normal indoor lighting | | |
| 3.6 | Detection degrades gracefully in poor lighting (no crash) | | |
| 3.7 | Detection works at ~40–80 cm from camera | | |

---

## 4. Gesture Recognition — Static Gestures

| # | Gesture | Expected result | Result | Notes |
|---|---------|-----------------|--------|-------|
| 4.1 | Open Palm (all fingers extended) | "Open Palm" badge on video + panel | | |
| 4.2 | Thumbs Up (fist, thumb pointing up) | "Thumbs Up" badge + panel | | |
| 4.3 | Thumbs Down (fist, thumb pointing down) | "Thumbs Down" badge + panel | | |
| 4.4 | Closed fist (no gesture) | No gesture triggered | | |
| 4.5 | Pointing finger (not a defined gesture) | No gesture triggered | | |

---

## 5. Gesture Recognition — Swipe Gestures

| # | Test | Expected result | Result | Notes |
|---|------|-----------------|--------|-------|
| 5.1 | Slow rightward sweep (< 15 cm in view) | No swipe triggered | | |
| 5.2 | Deliberate rightward sweep (≥ 18% frame width) | "Swipe Right" detected | | |
| 5.3 | Deliberate leftward sweep | "Swipe Left" detected | | |
| 5.4 | Fast swipe completes in one motion | Detected on the same pass | | |

---

## 6. Cooldown / Debouncing

| # | Test | Expected result | Result | Notes |
|---|------|-----------------|--------|-------|
| 6.1 | Hold thumbs-up for 3 seconds | Triggered once, not repeatedly | | |
| 6.2 | Quickly repeat same gesture within 1 second | Second trigger suppressed | | |
| 6.3 | Gesture triggers again after cooldown period (≈1.2s) | Second trigger allowed | | |

---

## 7. Interface Actions

| # | Gesture action | Expected UI change | Result | Notes |
|---|----------------|--------------------|--------|-------|
| 7.1 | Open Palm (while paused) | Interaction starts, status = "Active" | | |
| 7.2 | Open Palm (while active) | Interaction pauses, status = "Paused" | | |
| 7.3 | Swipe Right (active) | Slide title + progress advance by one | | |
| 7.4 | Swipe Right at last slide | "Already at last slide" action shown | | |
| 7.5 | Swipe Left (active) | Slide title + progress go back by one | | |
| 7.6 | Swipe Left at first slide | "Already at first slide" action shown | | |
| 7.7 | Thumbs Up (active) | "Selected" action shown | | |
| 7.8 | Thumbs Down (active) | "Cancelled" action shown | | |
| 7.9 | Any gesture (while paused, except Open Palm) | No action | | |

---

## 8. UI Controls

| # | Test | Expected result | Result | Notes |
|---|------|-----------------|--------|-------|
| 8.1 | Click "Start" button | Interaction becomes active, button changes to "Pause" | | |
| 8.2 | Click "Pause" button | Interaction pauses, button reverts to "Start" | | |
| 8.3 | Click "Reset" | Slide returns to 1, status resets to Paused | | |
| 8.4 | Close window | App exits cleanly (no hanging processes) | | |

---

## 9. Edge Cases

| # | Test | Expected result | Result | Notes |
|---|------|-----------------|--------|-------|
| 9.1 | Two hands in frame | Only one hand tracked (no crash) | | |
| 9.2 | Hand moves out of frame and back | Detection resumes normally | | |
| 9.3 | Very bright backlight / harsh lighting | App continues (may reduce accuracy) | | |
| 9.4 | Dark room | App continues, accuracy may drop | | |

---

## 10. Performance

| # | Test | Expected result | Result | Notes |
|---|------|-----------------|--------|-------|
| 10.1 | FPS on target machine (without other load) | ≥ 15 FPS on a mid-range laptop | | |
| 10.2 | UI remains responsive during gesture | No noticeable lag on button clicks | | |
| 10.3 | 10-minute continuous run | No memory leak / crash | | |

---

**Tester:**  
**Date:**  
**Machine / OS:**  
**Python version:**  
**Camera model:**  
