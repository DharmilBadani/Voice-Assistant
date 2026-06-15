# ==========================================
# Jarvis Desktop GUI
# ==========================================

import queue
import sys
import threading
import tkinter as tk
import math
import time
from datetime import datetime
from tkinter import messagebox, ttk

from config.settings import ASSISTANT_NAME
from main import process_command
from speech.speech_to_text import listen
from speech.text_to_speech import speak, tts


BG = "#0f1117"
PANEL = "#171a23"
PANEL_2 = "#202432"
TEXT = "#f4f7fb"
MUTED = "#9aa4b2"
ACCENT = "#00d4ff"
ACCENT_2 = "#7c5cff"
SUCCESS = "#3ddc97"
WARNING = "#ffce5c"
ERROR = "#ff5c7a"


class JarvisGUI(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title(f"{ASSISTANT_NAME} Voice Assistant")
        self.geometry("1120x720")
        self.minsize(980, 640)
        self.configure(bg=BG)

        self.output_queue = queue.Queue()
        self.is_busy = False
        self.continuous_listening = False
        
        tts.callback = lambda text: self.output_queue.put(("message", ("Jarvis", text)))

        self.initial_command = None
        if "--initial-command" in sys.argv:
            try:
                idx = sys.argv.index("--initial-command")
                self.initial_command = sys.argv[idx + 1]
            except IndexError:
                pass
        
        self._configure_styles()
        self._build_layout()
        self._log_event("System", f"{ASSISTANT_NAME} interface ready.")
        self._set_status("Ready", SUCCESS)
        self.after(16, self._pulse_orb)
        self.after(100, self._drain_queue)

        if self.initial_command:
            self.after(500, lambda: self.output_queue.put(("voice_command", self.initial_command)))

    def _configure_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(
            "Jarvis.TButton",
            background=PANEL_2,
            foreground=TEXT,
            borderwidth=0,
            focusthickness=0,
            padding=(18, 12),
            font=("Segoe UI", 10, "bold")
        )
        style.map(
            "Jarvis.TButton",
            background=[("active", "#2c3245"), ("disabled", "#1b1f2b")],
            foreground=[("disabled", "#687182")]
        )
        style.configure(
            "Accent.TButton",
            background=ACCENT,
            foreground="#061018",
            borderwidth=0,
            focusthickness=0,
            padding=(18, 12),
            font=("Segoe UI", 10, "bold")
        )
        style.map(
            "Accent.TButton",
            background=[("active", "#52e4ff"), ("disabled", "#1f5360")]
        )

    def _build_layout(self):
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        self.sidebar = tk.Frame(self, bg="#0b0d12", width=280)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        self.main = tk.Frame(self, bg=BG)
        self.main.grid(row=0, column=1, sticky="nsew")
        self.main.columnconfigure(0, weight=1)
        self.main.rowconfigure(1, weight=1)

        self._build_sidebar()
        self._build_header()
        self._build_console()
        self._build_command_bar()

    def _build_sidebar(self):
        brand = tk.Frame(self.sidebar, bg="#0b0d12")
        brand.pack(fill="x", padx=24, pady=(28, 18))

        tk.Label(
            brand,
            text=ASSISTANT_NAME.upper(),
            bg="#0b0d12",
            fg=TEXT,
            font=("Segoe UI", 26, "bold")
        ).pack(anchor="w")

        tk.Label(
            brand,
            text="Desktop Voice Command Center",
            bg="#0b0d12",
            fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(2, 0))

        self.orb_canvas = tk.Canvas(
            self.sidebar,
            width=210,
            height=210,
            bg="#0b0d12",
            highlightthickness=0
        )
        self.orb_canvas.pack(pady=(14, 8))
        self.orb_phase = 0

        self.status_card = tk.Frame(self.sidebar, bg=PANEL, highlightthickness=1, highlightbackground="#2b3040")
        self.status_card.pack(fill="x", padx=24, pady=18)

        tk.Label(
            self.status_card,
            text="STATUS",
            bg=PANEL,
            fg=MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=16, pady=(14, 2))

        self.status_label = tk.Label(
            self.status_card,
            text="Starting",
            bg=PANEL,
            fg=SUCCESS,
            font=("Segoe UI", 17, "bold")
        )
        self.status_label.pack(anchor="w", padx=16, pady=(0, 14))

        facts = [
            ("Input", "Push-to-Talk + Typed"),
            ("Engine", "Local classifier"),
            ("Safety", "Confirm system actions")
        ]

        for label, value in facts:
            row = tk.Frame(self.sidebar, bg="#0b0d12")
            row.pack(fill="x", padx=24, pady=7)
            tk.Label(row, text=label, bg="#0b0d12", fg=MUTED, font=("Segoe UI", 9)).pack(anchor="w")
            tk.Label(row, text=value, bg="#0b0d12", fg=TEXT, font=("Segoe UI", 11, "bold")).pack(anchor="w")

    def _build_header(self):
        header = tk.Frame(self.main, bg=BG)
        header.grid(row=0, column=0, sticky="ew", padx=30, pady=(26, 14))
        header.columnconfigure(0, weight=1)

        tk.Label(
            header,
            text="Command Deck",
            bg=BG,
            fg=TEXT,
            font=("Segoe UI", 28, "bold")
        ).grid(row=0, column=0, sticky="w")

        tk.Label(
            header,
            text="Speak, type, launch apps, search the web, and control Windows with confirmation.",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 11)
        ).grid(row=1, column=0, sticky="w", pady=(4, 0))

        ttk.Button(
            header,
            text="Listen",
            style="Accent.TButton",
            command=self._listen_command
        ).grid(row=0, column=1, rowspan=2, sticky="e", padx=(18, 0))

    def _build_console(self):
        console_wrap = tk.Frame(self.main, bg=PANEL, highlightthickness=1, highlightbackground="#2b3040")
        console_wrap.grid(row=1, column=0, sticky="nsew", padx=30, pady=12)
        console_wrap.rowconfigure(1, weight=1)
        console_wrap.columnconfigure(0, weight=1)

        top = tk.Frame(console_wrap, bg=PANEL)
        top.grid(row=0, column=0, sticky="ew", padx=18, pady=(16, 8))
        top.columnconfigure(0, weight=1)

        tk.Label(
            top,
            text="Activity Timeline",
            bg=PANEL,
            fg=TEXT,
            font=("Segoe UI", 14, "bold")
        ).grid(row=0, column=0, sticky="w")

        ttk.Button(
            top,
            text="Clear",
            style="Jarvis.TButton",
            command=self._clear_history
        ).grid(row=0, column=1, sticky="e")

        self.history = tk.Text(
            console_wrap,
            bg="#11141d",
            fg=TEXT,
            insertbackground=TEXT,
            selectbackground="#33405f",
            relief="flat",
            wrap="word",
            padx=18,
            pady=16,
            font=("Segoe UI", 11),
            state="disabled"
        )
        self.history.grid(row=1, column=0, sticky="nsew", padx=18, pady=(0, 18))
        self.history.tag_configure("System", foreground=ACCENT)
        self.history.tag_configure("User", foreground=SUCCESS)
        self.history.tag_configure("Jarvis", foreground=TEXT)
        self.history.tag_configure("Error", foreground=ERROR)

    def _build_command_bar(self):
        bar = tk.Frame(self.main, bg=BG)
        bar.grid(row=2, column=0, sticky="ew", padx=30, pady=(4, 26))
        bar.columnconfigure(0, weight=1)

        self.command_var = tk.StringVar()
        self.command_entry = tk.Entry(
            bar,
            textvariable=self.command_var,
            bg=PANEL,
            fg=TEXT,
            insertbackground=TEXT,
            relief="flat",
            font=("Segoe UI", 13)
        )
        self.command_entry.grid(row=0, column=0, sticky="ew", ipady=14)
        self.command_entry.bind("<Return>", lambda _event: self._send_typed_command())

        ttk.Button(
            bar,
            text="Send",
            style="Accent.TButton",
            command=self._send_typed_command
        ).grid(row=0, column=1, padx=(12, 0))

        ttk.Button(
            bar,
            text="Examples",
            style="Jarvis.TButton",
            command=self._insert_example
        ).grid(row=0, column=2, padx=(12, 0))

    def _pulse_orb(self):
        self.orb_canvas.delete("all")
        self.orb_phase = (self.orb_phase + 1) % 360
        t = self.orb_phase / 360
        center = 105
        speed = 2.4 if self.is_busy else 1.0
        pulse = math.sin(t * math.tau * speed)
        breathe = 1 + (pulse * 0.035)

        def circle(radius, fill="", outline="", width=1):
            self.orb_canvas.create_oval(
                center - radius,
                center - radius,
                center + radius,
                center + radius,
                fill=fill,
                outline=outline,
                width=width
            )

        circle(94, fill="#0b0d12", outline="")

        glow_colors = [
            ("#112132", 88),
            ("#12304a", 78),
            ("#073a4f", 68)
        ]

        for color, radius in glow_colors:
            circle(radius * breathe, fill=color, outline="")

        circle(62 * breathe, fill="#071d29", outline="#0fd8ff", width=2)

        start_a = (self.orb_phase * 2.0) % 360
        start_b = (360 - self.orb_phase * 1.35) % 360
        start_c = (self.orb_phase * 0.75 + 120) % 360

        self.orb_canvas.create_arc(
            center - 83,
            center - 83,
            center + 83,
            center + 83,
            start=start_a,
            extent=94,
            style="arc",
            outline=ACCENT,
            width=4
        )

        self.orb_canvas.create_arc(
            center - 83,
            center - 83,
            center + 83,
            center + 83,
            start=start_a + 180,
            extent=54,
            style="arc",
            outline="#38f8ff",
            width=2
        )

        self.orb_canvas.create_arc(
            center - 94,
            center - 94,
            center + 94,
            center + 94,
            start=start_b,
            extent=118,
            style="arc",
            outline=ACCENT_2,
            width=3
        )

        self.orb_canvas.create_arc(
            center - 94,
            center - 94,
            center + 94,
            center + 94,
            start=start_c,
            extent=38,
            style="arc",
            outline="#b5a8ff",
            width=2
        )

        for index in range(8):
            angle = (self.orb_phase * 1.8 + index * 45) * math.pi / 180
            orbit = 73 + math.sin(t * math.tau + index) * 3
            dot_size = 2 if index % 2 else 3
            x = center + math.cos(angle) * orbit
            y = center + math.sin(angle) * orbit
            self.orb_canvas.create_oval(
                x - dot_size,
                y - dot_size,
                x + dot_size,
                y + dot_size,
                fill="#bff7ff",
                outline=""
            )

        circle(45 * breathe, fill="#092332", outline="#1be7ff", width=1)

        self.orb_canvas.create_text(
            center,
            center - 1,
            text="J",
            fill=TEXT,
            font=("Segoe UI", 38, "bold")
        )

        delay = 16 if self.is_busy else 24
        self.after(delay, self._pulse_orb)

    def _send_typed_command(self):
        command = self.command_var.get().strip()

        if not command:
            return

        self.command_var.set("")
        self._run_command(command)

    def _listen_command(self):
        if self.continuous_listening:
            return

        self.continuous_listening = True
        self._set_status("Listening", ACCENT)
        self._log_event("System", "Continuous listening started.")

        self._start_listening()

    def _start_listening(self):
        if not self.continuous_listening or self.is_busy:
            return

        self._set_status("Listening", ACCENT)

        def worker():
            command = listen()

            if command == "__NOT_RECOGNIZED__":
                self.output_queue.put(
                    ("message", ("System", "Speech not recognized. Please try again."))
                )
            elif command:
                self.output_queue.put(("voice_command", command))

        self._start_worker(worker)

    def _run_command(self, command):
        if self.is_busy:
            self._log_event("System", "Jarvis is still processing the previous command.")
            return

        self._log_event("User", command)
        self._set_status("Processing", WARNING)

        def worker():
            try:
                should_continue = process_command(
                    command,
                    confirmation_callback=self._request_confirmation
                )
                if should_continue:
                    self.output_queue.put(("status", ("Ready", SUCCESS)))
                else:
                    self.continuous_listening = False
                    self.output_queue.put(("message", ("Jarvis", "Assistant session closed.")))
                    self.output_queue.put(("status", ("Closed", ERROR)))
                    self.output_queue.put(("close", None))
            except Exception as exc:
                self.output_queue.put(("message", ("Error", str(exc))))
                self.output_queue.put(("status", ("Ready", SUCCESS)))

        self._start_worker(worker)

    def _request_confirmation(self, action_name):
        result = {
            "approved": False
        }
        completed = threading.Event()

        self.output_queue.put(
            (
                "confirm",
                (
                    action_name,
                    result,
                    completed
                )
            )
        )

        completed.wait()

        return result["approved"]

    def _start_worker(self, target):
        self.is_busy = True

        def wrapped():
            try:
                target()
            finally:
                self.output_queue.put(("busy", False))

        threading.Thread(target=wrapped, daemon=True).start()

    def _drain_queue(self):
        try:
            while True:
                event, payload = self.output_queue.get_nowait()

                if event == "message":
                    role, message = payload
                    self._log_event(role, message)
                elif event == "status":
                    label, color = payload
                    self._set_status(label, color)
                elif event == "busy":
                    self.is_busy = payload

                if not self.is_busy and self.continuous_listening:
                    self.after(300, self._start_listening)
                elif event == "voice_command":
                    self.is_busy = False
                    self._run_command(payload)
                elif event == "close":
                    self.after(1500, self.destroy)
                elif event == "confirm":
                    action_name, result, completed = payload
                    self._set_status("Confirm", WARNING)
                    self._log_event(
                        "System",
                        f"Confirmation required for {action_name}."
                    )
                    result["approved"] = messagebox.askyesno(
                        "Confirm System Action",
                        (
                            f"Are you sure you want to {action_name}?\n\n"
                            "This action can affect your Windows session."
                        ),
                        parent=self
                    )

                    if result["approved"]:
                        self._log_event(
                            "System",
                            f"Confirmed {action_name}."
                        )
                    else:
                        self._log_event(
                            "System",
                            f"Cancelled {action_name}."
                        )

                    completed.set()
        except queue.Empty:
            pass

        self.after(100, self._drain_queue)

    def _log_event(self, role, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.history.configure(state="normal")
        self.history.insert("end", f"[{timestamp}] {role}: ", role)
        self.history.insert("end", f"{message}\n")
        self.history.see("end")
        self.history.configure(state="disabled")

    def _set_status(self, label, color):
        self.status_label.configure(text=label, fg=color)

    def _clear_history(self):
        self.history.configure(state="normal")
        self.history.delete("1.0", "end")
        self.history.configure(state="disabled")
        self._log_event("System", "Timeline cleared.")

    def _insert_example(self):
        examples = [
            "open chrome",
            "open task manager",
            "open spotify",
            "open settings",
            "what time is it",
            "search youtube for python tutorial",
            "lock my computer"
        ]
        current = self.command_var.get().strip()
        next_index = len(current) % len(examples)
        self.command_var.set(examples[next_index])
        self.command_entry.focus_set()

    def destroy(self):
        super().destroy()


if __name__ == "__main__":
    app = JarvisGUI()
    app.mainloop()
