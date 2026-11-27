"""
HandSpeak — User Interface
Tkinter window with live webcam preview, landmark overlay, and control panel.
"""

import time
import tkinter as tk
from collections import deque

import cv2
import numpy as np
from PIL import Image, ImageTk

import config as C
from hand_detector import HandDetector
from gesture_recognizer import GestureRecognizer, GESTURE_NAMES
from controller import Controller


class HandSpeakApp:
    """Main application class. Owns the camera, detector, recogniser, and all widgets."""

    # ------------------------------------------------------------------
    # Construction
    # ------------------------------------------------------------------

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("HandSpeak — Gesture Interface")
        self.root.configure(bg=C.BG)
        self.root.resizable(False, False)

        self._init_camera()
        self.detector   = HandDetector(
            C.MAX_HANDS, C.DETECTION_CONFIDENCE, C.TRACKING_CONFIDENCE,
            model_path=C.MODEL_PATH,
        )
        self.recognizer = GestureRecognizer()
        self.controller = Controller(C.SLIDES)

        self._fps_tracker = _FPSTracker()
        self._build_ui()

        # Kick off the update loop
        self.root.after(33, self._update)

    # ------------------------------------------------------------------
    # Camera init
    # ------------------------------------------------------------------

    def _init_camera(self):
        self.cap = cv2.VideoCapture(C.CAMERA_INDEX)
        if self.cap.isOpened():
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH,  C.FRAME_WIDTH)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, C.FRAME_HEIGHT)
        self.camera_ok = self.cap.isOpened()

    # ------------------------------------------------------------------
    # UI construction
    # ------------------------------------------------------------------

    def _build_ui(self):
        # ── Left: webcam preview ─────────────────────────────────────
        left = tk.Frame(self.root, bg=C.BG, bd=0)
        left.pack(side=tk.LEFT)

        self.video_label = tk.Label(left, bg="#000000",
                                    width=C.FRAME_WIDTH, height=C.FRAME_HEIGHT)
        self.video_label.pack()

        # Status bar under webcam
        self.fps_var = tk.StringVar(value="FPS: —")
        tk.Label(left, textvariable=self.fps_var,
                 font=("Consolas", 9), bg=C.BG, fg=C.TEXT_DIM,
                 anchor="e").pack(fill=tk.X, padx=6)

        # ── Right: control panel ─────────────────────────────────────
        right = tk.Frame(self.root, bg=C.BG_PANEL, width=360)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        right.pack_propagate(False)

        pad = dict(padx=18, pady=0)

        # App title
        tk.Label(right, text="HandSpeak", font=("Helvetica", 22, "bold"),
                 bg=C.BG_PANEL, fg=C.TEXT).pack(anchor="w", padx=18, pady=(16, 0))
        tk.Label(right, text="Webcam gesture interface",
                 font=("Helvetica", 10), bg=C.BG_PANEL, fg=C.SUBTEXT).pack(
                     anchor="w", padx=18, pady=(0, 10))

        self._sep(right)

        # ── Slide section ─────────────────────────────────────────────
        self._section_header(right, "CURRENT SLIDE")
        self.slide_title_var = tk.StringVar(value=self.controller.current_slide())
        tk.Label(right, textvariable=self.slide_title_var,
                 font=("Helvetica", 14, "bold"), bg=C.BG_PANEL, fg=C.TEXT,
                 wraplength=320, justify="left").pack(anchor="w", **pad)

        self.slide_progress_var = tk.StringVar(value=self.controller.progress_text())
        tk.Label(right, textvariable=self.slide_progress_var,
                 font=("Helvetica", 10), bg=C.BG_PANEL, fg=C.SUBTEXT).pack(
                     anchor="w", padx=18, pady=(2, 8))

        self._sep(right)

        # ── Gesture section ───────────────────────────────────────────
        self._section_header(right, "DETECTED GESTURE")
        self.gesture_var = tk.StringVar(value="—")
        self.gesture_lbl = tk.Label(right, textvariable=self.gesture_var,
                                    font=("Helvetica", 18, "bold"),
                                    bg=C.BG_PANEL, fg=C.ACCENT)
        self.gesture_lbl.pack(anchor="w", padx=18, pady=(0, 2))

        # ── Action section ────────────────────────────────────────────
        self._section_header(right, "LAST ACTION")
        self.action_var = tk.StringVar(value="—")
        tk.Label(right, textvariable=self.action_var,
                 font=("Helvetica", 11), bg=C.BG_PANEL, fg=C.GREEN,
                 wraplength=320, justify="left").pack(anchor="w", padx=18, pady=(0, 4))

        # ── Status ────────────────────────────────────────────────────
        self._section_header(right, "STATUS")
        self.status_var = tk.StringVar(value="")
        self.status_lbl = tk.Label(right, textvariable=self.status_var,
                                   font=("Helvetica", 10), bg=C.BG_PANEL, fg=C.AMBER,
                                   wraplength=320, justify="left")
        self.status_lbl.pack(anchor="w", padx=18, pady=(0, 8))

        self._sep(right)

        # ── Gesture guide ─────────────────────────────────────────────
        self._section_header(right, "GESTURE GUIDE")
        guide_card = tk.Frame(right, bg=C.BG_CARD, padx=12, pady=10)
        guide_card.pack(fill=tk.X, padx=18, pady=(2, 8))

        guide_rows = [
            ("Open Palm",    "Start / Pause"),
            ("Thumbs Up",    "Select / Confirm"),
            ("Thumbs Down",  "Cancel / Back"),
            ("Swipe Right",  "Next slide"),
            ("Swipe Left",   "Previous slide"),
        ]
        for gesture_name, action_name in guide_rows:
            row = tk.Frame(guide_card, bg=C.BG_CARD)
            row.pack(fill=tk.X, pady=1)
            tk.Label(row, text=gesture_name,
                     font=("Helvetica", 10, "bold"),
                     bg=C.BG_CARD, fg=C.TEXT, width=14, anchor="w").pack(side=tk.LEFT)
            tk.Label(row, text=f"→ {action_name}",
                     font=("Helvetica", 10), bg=C.BG_CARD, fg=C.SUBTEXT,
                     anchor="w").pack(side=tk.LEFT)

        self._sep(right)

        # ── Buttons ───────────────────────────────────────────────────
        btn_row = tk.Frame(right, bg=C.BG_PANEL)
        btn_row.pack(fill=tk.X, padx=18, pady=(8, 4))

        self.toggle_btn = tk.Button(
            btn_row, text="▶  Start",
            command=self._btn_toggle,
            font=("Helvetica", 11, "bold"),
            bg=C.GREEN, fg="#000000",
            activebackground="#2ea043",
            relief="flat", bd=0, padx=14, pady=7, cursor="hand2",
        )
        self.toggle_btn.pack(side=tk.LEFT, padx=(0, 8))

        tk.Button(
            btn_row, text="↺  Reset",
            command=self._btn_reset,
            font=("Helvetica", 11),
            bg=C.BG_CARD, fg=C.TEXT,
            activebackground="#30363d",
            relief="flat", bd=0, padx=14, pady=7, cursor="hand2",
        ).pack(side=tk.LEFT)

        # Keyboard shortcut hint
        tk.Label(right, text="Tip: Show Open Palm to toggle without clicking",
                 font=("Helvetica", 8), bg=C.BG_PANEL, fg=C.TEXT_DIM,
                 wraplength=320).pack(anchor="w", padx=18, pady=(4, 8))

        self._refresh_status_panel()

    def _sep(self, parent):
        tk.Frame(parent, bg=C.BG_CARD, height=1).pack(fill=tk.X, padx=18, pady=5)

    def _section_header(self, parent, text):
        tk.Label(parent, text=text,
                 font=("Helvetica", 8, "bold"),
                 bg=C.BG_PANEL, fg=C.SUBTEXT).pack(anchor="w", padx=18, pady=(6, 2))

    # ------------------------------------------------------------------
    # Main update loop
    # ------------------------------------------------------------------

    def _update(self):
        try:
            self._process_frame()
        except Exception:
            pass  # keep the loop alive on transient errors
        self.root.after(33, self._update)

    def _process_frame(self):
        if not self.camera_ok:
            self._show_camera_error()
            self._refresh_status_panel()
            return

        ret, frame = self.cap.read()
        if not ret:
            self._show_camera_error()
            return

        # Flip horizontally so the preview is a natural "selfie" mirror
        frame = cv2.flip(frame, 1)

        results    = self.detector.detect(frame)
        norm_lm    = self.detector.get_normalized_landmarks(results)
        hand_found = norm_lm is not None

        # Draw MediaPipe skeleton
        self.detector.draw_landmarks(frame, results)

        # Recognise gesture
        gesture_key = self.recognizer.update(norm_lm)

        # Let controller react
        action = self.controller.handle_gesture(gesture_key)

        # Overlay info on the video frame
        self._draw_overlay(frame, gesture_key, hand_found)

        # Push frame to Tkinter label
        self._show_frame(frame)

        # Update right-panel widgets
        self._update_gesture_panel(gesture_key, hand_found)
        if action:
            self.action_var.set(action)
        self.slide_title_var.set(self.controller.current_slide())
        self.slide_progress_var.set(self.controller.progress_text())
        self._refresh_status_panel()

        # FPS
        fps = self._fps_tracker.tick()
        self.fps_var.set(f"FPS: {fps:.0f}")

    # ------------------------------------------------------------------
    # Frame display helpers
    # ------------------------------------------------------------------

    def _show_frame(self, frame_bgr):
        rgb   = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        img   = Image.fromarray(rgb)
        photo = ImageTk.PhotoImage(image=img)
        self.video_label.config(image=photo)
        self.video_label.image = photo  # hold reference — prevents GC

    def _show_camera_error(self):
        canvas = np.zeros((C.FRAME_HEIGHT, C.FRAME_WIDTH, 3), dtype=np.uint8)
        lines = [
            ("Camera not available", (C.FRAME_WIDTH // 2, 210), 0.9, (100, 100, 100)),
            ("Check connection and restart",   (C.FRAME_WIDTH // 2, 255), 0.55, (70, 70, 70)),
            (f"Trying index {C.CAMERA_INDEX}", (C.FRAME_WIDTH // 2, 290), 0.45, (50, 50, 50)),
        ]
        for text, (cx, cy), scale, colour in lines:
            (tw, th), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, scale, 1)
            cv2.putText(canvas, text, (cx - tw // 2, cy),
                        cv2.FONT_HERSHEY_SIMPLEX, scale, colour, 1, cv2.LINE_AA)
        self._show_frame(canvas)

    def _draw_overlay(self, frame, gesture_key, hand_found):
        """Draw gesture name + hand-presence indicator on the video frame."""
        h, w = frame.shape[:2]

        # Hand-presence indicator (top-right dot)
        dot_colour = (63, 185, 80) if hand_found else (100, 100, 100)
        cv2.circle(frame, (w - 18, 18), 7, dot_colour, -1, cv2.LINE_AA)
        status_text = "Hand detected" if hand_found else "No hand"
        cv2.putText(frame, status_text, (w - 150, 22),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.45, dot_colour, 1, cv2.LINE_AA)

        # Gesture badge (top-left)
        if gesture_key != "NONE":
            label = GESTURE_NAMES.get(gesture_key, gesture_key)
            (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.85, 2)
            x1, y1, x2, y2 = 10, 10, tw + 28, th + 28
            # Semi-transparent background
            overlay = frame.copy()
            cv2.rectangle(overlay, (x1, y1), (x2, y2), (13, 17, 23), -1)
            cv2.addWeighted(overlay, 0.75, frame, 0.25, 0, frame)
            cv2.putText(frame, label, (x1 + 8, y2 - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.85, (88, 166, 255), 2, cv2.LINE_AA)

        # Active/paused banner (bottom)
        if self.controller.is_active:
            bar_colour = (13, 100, 30)
            bar_text   = "ACTIVE"
            text_colour = (63, 185, 80)
        else:
            bar_colour = (60, 50, 10)
            bar_text   = "PAUSED  —  Show Open Palm to start"
            text_colour = (200, 160, 50)

        bar_h = 28
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, h - bar_h), (w, h), bar_colour, -1)
        cv2.addWeighted(overlay, 0.65, frame, 0.35, 0, frame)
        cv2.putText(frame, bar_text, (10, h - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, text_colour, 1, cv2.LINE_AA)

    # ------------------------------------------------------------------
    # Right-panel refresh
    # ------------------------------------------------------------------

    def _update_gesture_panel(self, gesture_key, hand_found):
        if gesture_key != "NONE":
            self.gesture_var.set(GESTURE_NAMES.get(gesture_key, "?"))
            self.gesture_lbl.config(fg=C.ACCENT)
        elif not hand_found:
            self.gesture_var.set("No hand")
            self.gesture_lbl.config(fg=C.TEXT_DIM)
        else:
            self.gesture_var.set("—")
            self.gesture_lbl.config(fg=C.SUBTEXT)

    def _refresh_status_panel(self):
        if not self.camera_ok:
            self.status_var.set("Camera unavailable — check connection")
            self.status_lbl.config(fg=C.RED)
            self.toggle_btn.config(state=tk.DISABLED, text="▶  Start", bg=C.BG_CARD)
        elif self.controller.is_active:
            self.status_var.set("Active — gestures enabled")
            self.status_lbl.config(fg=C.GREEN)
            self.toggle_btn.config(state=tk.NORMAL,
                                   text="⏸  Pause", bg=C.AMBER, fg="#000000")
        else:
            self.status_var.set("Paused — show Open Palm to start")
            self.status_lbl.config(fg=C.AMBER)
            self.toggle_btn.config(state=tk.NORMAL,
                                   text="▶  Start", bg=C.GREEN, fg="#000000")

    # ------------------------------------------------------------------
    # Button callbacks
    # ------------------------------------------------------------------

    def _btn_toggle(self):
        action = self.controller.handle_gesture("OPEN_PALM")
        if action:
            self.action_var.set(action)
        self._refresh_status_panel()

    def _btn_reset(self):
        self.controller.reset()
        self.recognizer.reset()
        self.action_var.set("—")
        self.gesture_var.set("—")
        self.gesture_lbl.config(fg=C.SUBTEXT)
        self.slide_title_var.set(self.controller.current_slide())
        self.slide_progress_var.set(self.controller.progress_text())
        self._refresh_status_panel()

    # ------------------------------------------------------------------
    # Cleanup
    # ------------------------------------------------------------------

    def on_close(self):
        """Called when the window close button is pressed."""
        self.cap.release()
        self.detector.release()
        self.root.destroy()


# ------------------------------------------------------------------
# FPS helper
# ------------------------------------------------------------------

class _FPSTracker:
    def __init__(self, window=20):
        self._times = deque(maxlen=window)

    def tick(self) -> float:
        self._times.append(time.monotonic())
        if len(self._times) < 2:
            return 0.0
        span = self._times[-1] - self._times[0]
        return (len(self._times) - 1) / span if span > 0 else 0.0


