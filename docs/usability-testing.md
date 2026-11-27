# HandSpeak — Usability Testing Plan

> **Status:** This is a *planned* evaluation protocol. No participant testing has been conducted yet.
> Results must be recorded in `results-template.md` after the study is run.

---

## 1. Study Objectives

This study will answer the research questions defined in `problem-definition.md`:

1. Can users learn all five gestures in ≤ 5 minutes using only the in-app guide?
2. Which gestures cause the most errors or confusion?
3. What is the rate of accidental gesture activation?
4. Is the gesture vocabulary considered comfortable to perform?
5. What is the overall perceived usability (SUS score)?

---

## 2. Participant Criteria

| Criterion | Requirement |
|-----------|-------------|
| Number of participants | 5–8 (sufficient for identifying major usability issues; Nielsen 1994) |
| Age range | 18–40 (university student population) |
| Prior gesture-interface experience | None required; note prior experience if any |
| Technical literacy | Basic computer use |
| Physical ability | Able to hold hand raised at chest–shoulder height |
| Camera / laptop | Standard integrated webcam + Windows 10/11 or macOS |
| Vision | Normal or corrected-to-normal vision |

**Exclusion criteria:** Users who have participated in developing HandSpeak should not participate as evaluators.

---

## 3. Apparatus

- Laptop with integrated webcam (note model and resolution)
- HandSpeak installed and tested (all gestures working before each session)
- Screen recording software (optional — with participant consent)
- Notepad / observation sheet (see `results-template.md`)
- Timer (stopwatch or phone)
- SUS questionnaire (printed or digital — template in `results-template.md`)

**Room setup:**
- Indoor room, ambient lighting (no harsh backlight behind participant)
- Participant seated facing the camera at approximately 50–70 cm distance
- Facilitator seated beside (not behind) the participant

---

## 4. Session Structure

**Total time per participant: approximately 30–40 minutes**

| Phase | Duration | Description |
|-------|----------|-------------|
| Welcome + consent | 5 min | Explain purpose, get consent, note demographics |
| Orientation | 3 min | Show participant the UI; do NOT teach gestures — point to the gesture guide in the app |
| Free exploration | 5 min | Participant explores without tasks; observer notes discoveries |
| Structured tasks | 10–15 min | 5 defined tasks (see Section 5) |
| Retrospective interview | 5–10 min | Semi-structured questions |
| SUS questionnaire | 3–5 min | Participant completes the 10-item SUS |

---

## 5. Task Scenarios

The following tasks are presented verbally, one at a time. The participant is not shown the solution.
The facilitator reads each task aloud and starts the timer.

**Task 1 — Start Interaction**
> "The system is currently paused. Use a hand gesture to start the interaction."
- Success: participant performs Open Palm; system enters Active state.
- Notes: Was it found in the guide? How many attempts? Time?

**Task 2 — Advance Slide**
> "Move to the next slide using a hand gesture."
- Success: participant performs Swipe Right; slide advances.
- Notes: Did they confuse direction? How natural was the movement?

**Task 3 — Go Back**
> "Return to the previous slide."
- Success: participant performs Swipe Left.
- Notes: Did they hesitate? Confusion with right vs. left?

**Task 4 — Select / Confirm**
> "Confirm your current selection using a gesture."
- Success: participant performs Thumbs Up; "Selected" action is shown.
- Notes: Comfort? Time to hold thumb correctly?

**Task 5 — Cancel / Back**
> "Cancel the current action using a gesture."
- Success: participant performs Thumbs Down; "Cancelled" action is shown.
- Notes: Did they find it intuitive? Difficulty inverting hand?

**Task 6 — Pause Interaction (bonus)**
> "Now pause the gesture control using a gesture."
- Success: participant repeats Open Palm; system enters Paused state.

---

## 6. Metrics to Collect

### 6.1 Quantitative Metrics (per task, per participant)

| Metric | How to measure |
|--------|----------------|
| Task completion | Yes / No / Partial |
| Completion time (seconds) | Stopwatch from task read to successful action |
| Number of gesture attempts | Count of wrong or failed gesture attempts before success |
| Accidental activations | Count of gestures triggering an unintended action |
| Recognition errors | Count of correct gesture pose that system failed to detect |

### 6.2 Qualitative Metrics

| Metric | How to collect |
|--------|----------------|
| Think-aloud observations | Note what participant says during task |
| Confusion moments | Note where participant paused, looked away, or looked puzzled |
| Verbalised problems | Participant's own description of difficulties |
| Positive reactions | Note expressions of surprise, delight, or ease |

### 6.3 Post-Task Questionnaire (SUS)

Administer the standard 10-item System Usability Scale after all tasks.
Score 0–100; above 68 = above average; above 80 = excellent.

**SUS items (Brooke 1996):**
1. I think I would like to use this system frequently.
2. I found the system unnecessarily complex.
3. I thought the system was easy to use.
4. I think I would need the support of a technical person to use this system.
5. I found the various functions in this system were well integrated.
6. I thought there was too much inconsistency in this system.
7. I would imagine that most people would learn to use this system very quickly.
8. I found the system very cumbersome to use.
9. I felt very confident using the system.
10. I needed to learn a lot of things before I could get going with this system.

---

## 7. Semi-Structured Interview Questions

After tasks are complete, ask the following questions. Take notes verbatim where possible.

1. Which gesture was easiest to perform? Why?
2. Which gesture was most difficult or confusing?
3. Were there moments when you performed a gesture but the system did not respond? Describe.
4. Were there moments when the system triggered something you didn't intend?
5. Did the visual feedback on screen (the badges, the status bar) help you understand what was happening?
6. How long do you think it would take to feel confident using this for a real presentation?
7. What would you change about the gesture design?
8. Would you use this in an actual presentation? Why or why not?

---

## 8. Ethical Considerations

- All participation is voluntary. Participants may stop at any time.
- No personal data is stored from the webcam; only observations are recorded.
- Screen recordings (if used) are stored securely and deleted after analysis.
- Participants are informed of the student-project nature of the study.
- If submitting to a university ethics board, obtain approval before running sessions.

---

## 9. Data Analysis Plan

After collecting data from all participants:

1. **Task completion rate**: Percentage of participants who successfully completed each task.
2. **Mean + SD of completion times**: Compare across tasks to identify slow tasks.
3. **Error analysis**: Tally confusion types (wrong gesture, gesture not detected, accidental trigger).
4. **SUS scoring**: Calculate individual and mean SUS scores using the standard formula.
5. **Thematic analysis of qualitative data**: Group observations into themes (learnability, comfort, feedback, mapping).
6. **Findings and recommendations**: Write a summary identifying top 3 usability problems and proposed fixes.

---

## 10. Limitations of This Study

- Small sample (n ≤ 8) limits statistical generalisation.
- Lab setting differs from real presentation environment (no audience, no stage).
- Participant population (university students) may not represent older or less tech-savvy users.
- Lighting and camera conditions vary across participants' hardware.
- The facilitator's presence may cause social-desirability bias (participants may underreport frustration).
