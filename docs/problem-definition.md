# HandSpeak — Problem Definition

## 1. Background and Motivation

Conventional presentation control relies on physical peripherals: a clicker, a keyboard, or a touchpad.
These tools tether the presenter to a specific location, require them to look away from the audience to operate,
and create a barrier between the speaker and the room.

Gesture-based interaction — where the user's body movements become commands — has long been proposed
as a more natural alternative. Advances in real-time computer vision (MediaPipe, OpenCV) now make
webcam-based gesture control feasible on consumer hardware without specialist sensors.

However, **making gesture interaction usable is not primarily a technical problem; it is a human-centred design problem**.
A gesture system that is accurate but whose gestures are hard to learn, physically uncomfortable, or prone
to accidental activation will be rejected by users regardless of its technical quality.

---

## 2. Problem Statement

> **How can a webcam-based gesture interface be designed so that users can learn, perform, and
> reliably use a small set of hand gestures to control a presentation without special training or hardware?**

This project — HandSpeak — is an attempt to explore that question through design, implementation,
and planned user evaluation.

---

## 3. Scope

HandSpeak is not intended to replace a fully engineered product. It is a research prototype
designed to:

- Demonstrate a viable gesture vocabulary for presentation control.
- Provide a testbed for evaluating learnability, discoverability, and error rate.
- Surface the HCI challenges that arise when moving from "it works technically" to "users can use it".

---

## 4. Target Users (Assumed — to be validated)

| Attribute | Assumption |
|-----------|------------|
| Population | University students and educators who present slides |
| Technical skill | Comfortable with computers; no prior gesture-interface experience assumed |
| Physical ability | Can hold one hand raised at chest–shoulder height for short intervals |
| Environment | Indoor room with standard ambient lighting; laptop with integrated webcam |
| Motivation | Curious about hands-free control; willing to spend ~5 minutes learning |

> **Note:** These are design assumptions, not validated research findings. User research is planned
> (see `usability-testing.md`) to validate or revise them.

---

## 5. Research Questions

The following questions will guide the evaluation phase:

1. **Learnability**: Can a new user understand and correctly perform all five gestures within
   five minutes using only the in-app gesture guide?

2. **Error rate**: Which gestures are most likely to be confused with one another or with
   unintentional hand positions?

3. **Accidental activation**: How often does the system trigger a gesture when the user
   did not intend one?

4. **Fatigue and comfort**: Does holding the hand at camera height for a typical presentation
   session (10–20 minutes) feel physically comfortable?

5. **Feedback adequacy**: Does the visual feedback (badge, panel, status bar) help users
   understand what the system recognised and why?

6. **Overall preference**: Would users choose this interface over a physical clicker, given the choice?

---

## 6. Existing Solutions and Limitations

| Approach | Limitation |
|----------|------------|
| Physical clicker / keyboard | Requires the presenter to hold a device; restricts movement |
| Touch-sensitive podium | Fixed to one location |
| Commercial depth-sensor gloves / Leap Motion | Expensive, requires specialist hardware |
| Prior webcam gesture systems (academic) | Often require training data collection or ML models not usable off-the-shelf |
| Voice control | Microphone required; inadvertent speech can trigger commands |

HandSpeak targets the gap: **hardware-free gesture control using only the webcam already present on a laptop**.

---

## 7. Success Criteria (To be measured)

| Criterion | Target | Status |
|-----------|--------|--------|
| Task completion rate (5 defined tasks) | ≥ 80 % of participants, ≥ 4 of 5 tasks | To be measured |
| Mean time to learn all gestures | ≤ 5 minutes | To be measured |
| Accidental activation rate per minute | ≤ 2 unintended triggers / minute | To be measured |
| System Usability Scale (SUS) score | ≥ 68 (above-average) | To be measured |
| User willingness to use again | ≥ 60 % yes | To be measured |
