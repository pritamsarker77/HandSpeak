# HandSpeak — HCI Design Document

## 1. Design Goals

The following goals were established before writing a single line of code:

| Priority | Goal | Rationale |
|----------|------|-----------|
| 1 | **Learnability** | Users should not need a manual. The gesture guide in the UI must be sufficient. |
| 2 | **Low error rate** | A presentation tool that randomly skips slides is unusable. Debouncing and cooldowns are mandatory. |
| 3 | **Immediate feedback** | Every recognised gesture must produce visible feedback within one frame (≤ 33 ms). |
| 4 **|Minimal physical demand** | Gestures must be comfortable to perform repeatedly for a full presentation. |
| 5 | **Graceful degradation** | Loss of hand tracking or poor lighting must not crash the system. |

---

## 2. Gesture Vocabulary Design

### 2.1 Selection Criteria

Each gesture in HandSpeak was evaluated against:

- **Universality**: Is it performed similarly across cultures and individuals?
- **Distinctiveness**: Can the system reliably distinguish it from the others?
- **Physical comfort**: Can it be performed repeatedly without strain?
- **Learnability**: Does the gesture have an intuitive mapping to its action (metaphorical or conventional)?
- **Stability**: Is the hand shape stable enough to hold for recognition?

### 2.2 Gesture Table

| Gesture | Action | Rationale |
|---------|--------|-----------|
| **Open Palm** (all 5 fingers extended, palm toward camera) | Toggle Start / Pause | The open hand is a universal "stop" / "wait" signal — intuitive for pause. Its inverse (closing the hand) can represent "resuming focus". The same gesture for start and stop reduces the vocabulary size. |
| **Thumbs Up** | Select / Confirm | Cross-culturally understood as approval or "yes". Intuitive mapping to "confirm selection". |
| **Thumbs Down** | Cancel / Back | The conventional opposite of thumbs up. Maps naturally to "no" or "back". |
| **Swipe Right** (move entire hand right) | Next slide | Mirrors the physical swipe gesture in touchscreen interfaces and slide-transition animations. |
| **Swipe Left** (move entire hand left) | Previous slide | Opposite of swipe right. |

### 2.3 Gestures Considered and Rejected

| Rejected Gesture | Reason for rejection |
|------------------|----------------------|
| Peace sign (V shape) | Ambiguous with partial open palm; finger separation hard to detect robustly via webcam |
| Index finger point | Very similar to resting hand position; high accidental activation risk |
| Closed fist | Easily confused with thumbs-up/down transition frames; no intuitive action mapping |
| Wave (oscillating hand) | Requires more complex temporal analysis; harder to distinguish from casual movement |
| Number of fingers | Requires precise finger extension; too similar across variants |

---

## 3. Interaction Design

### 3.1 Activation Model

HandSpeak uses an **explicit start/stop model**:

- By default, gesture recognition is **inactive** (paused).
- The user must perform Open Palm to **activate** gesture control.
- This prevents accidental triggers while the user is adjusting their setup.
- A clear status indicator on the video feed and right panel shows the current mode at all times.

**Design rationale:** Implicit always-on systems cause user frustration when gestures are misinterpreted.
An explicit activation gesture follows the principle of *user control* (Nielsen Heuristic #3).

### 3.2 Cooldown (Debouncing)

After any gesture triggers, the system enters a **1.2-second cooldown** during which no gesture is processed.

**Design rationale:**
- Humans cannot sustain a static posture without slight variation; without debouncing, a single intended
  gesture triggers 5–30 events per second.
- 1.2 seconds is long enough to prevent accidental repeats, but short enough to feel responsive.
- The cooldown is global (not per-gesture) to prevent rapid alternation between gestures during transition movements.

### 3.3 Swipe Detection

Swipes are motion-based, not posture-based:

- The system tracks the **wrist landmark's x-position** over the last 20 frames (≈ 660 ms at 30 fps).
- A swipe is registered when the total displacement exceeds **18% of the frame width**.
- History is cleared after each swipe to prevent double-triggering from a single motion.

**Design rationale:** Requiring a minimum displacement means casual hand movement does not trigger slides.
18% was chosen as a balance between sensitivity (too low = accidental swipes) and effort (too high = fatiguing).

### 3.4 Mirrored Preview

The webcam preview is **horizontally flipped** (selfie mode):

- Users expect to see their hand movement mirrored, as in a physical mirror.
- Swipe directions match user expectation: moving the hand rightward triggers "next", which is the
  same direction as a physical page turn.

---

## 4. Feedback Design

Good feedback is what separates an interface from a black box.

| Feedback layer | What it shows | When |
|----------------|---------------|------|
| **Video overlay badge** | Gesture name in top-left corner | Immediately on detection |
| **Video status bar** | "ACTIVE" (green) / "PAUSED — Show Open Palm" (amber) | Every frame |
| **Hand indicator dot** | Green = hand detected, grey = no hand | Every frame |
| **Right panel — Gesture** | Name of last detected gesture, highlighted | On detection |
| **Right panel — Action** | Description of action taken | On action |
| **Right panel — Status** | Worded active/paused status | Continuously |
| **Slide title + progress** | Updates immediately after swipe | On slide change |

**Principle applied:** Multiple redundant feedback channels reduce errors (the user is never unsure
whether the system saw their gesture).

---

## 5. Error Prevention

| Potential error | Mitigation |
|-----------------|------------|
| Unintentional gesture on startup | Default state is "paused"; requires deliberate Open Palm to activate |
| Gesture triggered while adjusting camera | Cooldown prevents rapid repeats |
| Accidental swipe when moving hand into frame | Minimum frame count (6 frames) prevents snap-swipe trigger |
| Gesture spam from holding pose | Global cooldown; history cleared after trigger |
| System crash when webcam disconnects | Error handling in `_process_frame`; error placeholder displayed |

---

## 6. Accessibility Considerations

HandSpeak is **not universally accessible**. The following limitations are acknowledged:

| Limitation | Affected users | Potential mitigation (future work) |
|------------|----------------|-------------------------------------|
| Requires raised hand at camera height | Users with limited arm/shoulder mobility | Voice commands or head-tracking alternative |
| Requires distinct finger extension | Users with hand conditions (e.g. arthritis, tremor) | Increase tolerance thresholds; alternative gestures |
| Requires adequate lighting | Users in dim environments | Dark-mode camera gain; lighting guidance in onboarding |
| Requires hand to be in camera frame | Users who gesture below desk level | Wider camera angle; adjustable ROI |
| Relies solely on visual feedback | Users with visual impairments | Audio feedback (spoken gesture name) |

The current implementation provides **keyboard-equivalent buttons** (Start/Pause and Reset in the UI)
so users who cannot use gestures can still drive the interface with the mouse.

---

## 7. Interface Layout Decisions

### Why two panels (video + controls)?

A split layout separates *what the system sees* (left) from *what the system knows* (right).
This follows the principle of making system state **visible** (Nielsen Heuristic #1 — Visibility of System Status).

### Why no drop-down menus or complex controls?

The right panel is intentionally minimal. During a presentation, the user's attention is on the
audience, not the interface. Controls must be findable at a glance.

### Why is the gesture guide always visible?

Discoverability (Nielsen Heuristic #6) requires that the user can find gesture definitions without
memorising them. A persistent guide eliminates the need for a separate help page.

---

## 8. Design Principles Referenced

This design draws on the following established HCI frameworks:

- **Nielsen's 10 Usability Heuristics** — especially Visibility (#1), User Control (#3), Error Prevention (#5), Recognition over Recall (#6).
- **Fitts's Law** — control buttons are large enough to be clicked quickly.
- **Feedforward and Feedback** — the gesture guide (feedforward: tells users what to do) paired with real-time badges (feedback: confirms what was detected).
- **Cognitive load** — small gesture vocabulary (5 gestures) deliberately kept under the 7 ± 2 items in working memory.
