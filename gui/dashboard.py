# gui/dashboard.py
import tkinter as tk
from tkinter import scrolledtext
import threading
import psutil
import datetime

class Dashboard:
    def __init__(self, kernel=None):
        self.kernel = kernel
        self.root   = tk.Tk()
        self.root.title("Voice OS — Dashboard")
        self.root.geometry("700x550")
        self.root.configure(bg="#0f1117")
        self.root.resizable(False, False)
        self._build()

    def _build(self):

        # ── Title bar ──────────────────────────────
        title = tk.Label(
            self.root, text="  VOICE OS",
            bg="#1a1d27", fg="#6b8fff",
            font=("Consolas", 16, "bold"),
            anchor="w", pady=10, padx=10
        )
        title.pack(fill=tk.X)

        # ── Status bar ─────────────────────────────
        self.status_frame = tk.Frame(self.root, bg="#1a1d27", pady=6)
        self.status_frame.pack(fill=tk.X, padx=10, pady=(8,0))

        self.status_dot = tk.Label(
            self.status_frame, text="●",
            bg="#1a1d27", fg="#4edd8a",
            font=("Consolas", 14)
        )
        self.status_dot.pack(side=tk.LEFT, padx=(8,4))

        self.status_label = tk.Label(
            self.status_frame,
            text="Listening for wake word 'Jarvis'...",
            bg="#1a1d27", fg="#c2c5d3",
            font=("Consolas", 11)
        )
        self.status_label.pack(side=tk.LEFT)

        self.status_badge = tk.Label(
            self.status_frame, text=" Ready ",
            bg="#1a3a2a", fg="#4edd8a",
            font=("Consolas", 10)
        )
        self.status_badge.pack(side=tk.RIGHT, padx=8)

        # ── Last command box ───────────────────────
        cmd_frame = tk.Frame(self.root, bg="#1a1d27", pady=8)
        cmd_frame.pack(fill=tk.X, padx=10, pady=(8,0))

        tk.Label(
            cmd_frame, text="LAST COMMAND",
            bg="#1a1d27", fg="#4a4d5a",
            font=("Consolas", 9)
        ).pack(anchor="w", padx=10)

        self.cmd_label = tk.Label(
            cmd_frame, text="— waiting for command —",
            bg="#1a1d27", fg="#6b8fff",
            font=("Consolas", 12), anchor="w", pady=4
        )
        self.cmd_label.pack(fill=tk.X, padx=10)

        self.resp_label = tk.Label(
            cmd_frame, text="Say 'Jarvis' to begin",
            bg="#1a1d27", fg="#4edd8a",
            font=("Consolas", 11), anchor="w", pady=2
        )
        self.resp_label.pack(fill=tk.X, padx=10)

        # ── Stats row ──────────────────────────────
        stats_frame = tk.Frame(self.root, bg="#0f1117")
        stats_frame.pack(fill=tk.X, padx=10, pady=8)

        self.cpu_label  = self._stat_card(stats_frame, "CPU",     "—",  "#6b8fff")
        self.ram_label  = self._stat_card(stats_frame, "RAM",     "—",  "#4edd8a")
        self.bat_label  = self._stat_card(stats_frame, "BATTERY", "—",  "#f4a535")
        self.cmd_count  = self._stat_card(stats_frame, "COMMANDS","0",  "#a78bfa")

        # ── Log area ───────────────────────────────
        tk.Label(
            self.root, text="COMMAND LOG",
            bg="#0f1117", fg="#4a4d5a",
            font=("Consolas", 9)
        ).pack(anchor="w", padx=18)

        self.log = scrolledtext.ScrolledText(
            self.root,
            bg="#0b0d12", fg="#7a7d8a",
            font=("Consolas", 10),
            height=12,
            insertbackground="white",
            bd=0, relief=tk.FLAT,
            padx=8, pady=8
        )
        self.log.pack(fill=tk.BOTH, expand=True, padx=10, pady=(2,8))

        # ── Text input at bottom ───────────────────
        input_frame = tk.Frame(self.root, bg="#1a1d27", pady=6)
        input_frame.pack(fill=tk.X, padx=10, pady=(0,8))

        tk.Label(
            input_frame, text="Type command:",
            bg="#1a1d27", fg="#4a4d5a",
            font=("Consolas", 10)
        ).pack(side=tk.LEFT, padx=8)

        self.text_input = tk.Entry(
            input_frame,
            bg="#2a2d3a", fg="#d4d4d4",
            font=("Consolas", 11),
            insertbackground="white",
            bd=0, relief=tk.FLAT
        )
        self.text_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=4)
        self.text_input.bind("<Return>", self._on_text_command)

        tk.Button(
            input_frame, text="Send",
            bg="#1a2040", fg="#6b8fff",
            font=("Consolas", 10),
            relief=tk.FLAT, bd=0,
            padx=10,
            command=lambda: self._on_text_command(None)
        ).pack(side=tk.RIGHT, padx=8)

        # ── Initial log messages ───────────────────
        self.add_log("BOOT",  "#4edd8a", "Voice OS initialized")
        self.add_log("STT",   "#6b8fff", "Google Speech engine loaded")
        self.add_log("TTS",   "#4edd8a", "pyttsx3 voice engine ready")
        self.add_log("WAKE",  "#f4a535", "Listening for wake word: Jarvis")

        # ── Start stats update loop ────────────────
        self._update_stats()

    def _stat_card(self, parent, label, value, color):
        frame = tk.Frame(parent, bg="#1a1d27", padx=12, pady=8)
        frame.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=4)

        tk.Label(
            frame, text=label,
            bg="#1a1d27", fg="#4a4d5a",
            font=("Consolas", 9)
        ).pack()

        val_label = tk.Label(
            frame, text=value,
            bg="#1a1d27", fg=color,
            font=("Consolas", 14, "bold")
        )
        val_label.pack()
        return val_label

    def _update_stats(self):
        """Update CPU, RAM, Battery every 3 seconds."""
        try:
            cpu = psutil.cpu_percent(interval=None)
            ram = psutil.virtual_memory().percent
            bat = psutil.sensors_battery()

            self.cpu_label.config(text=f"{cpu}%")
            self.ram_label.config(text=f"{ram}%")
            if bat:
                self.bat_label.config(text=f"{round(bat.percent)}%")
            else:
                self.bat_label.config(text="N/A")
        except:
            pass

        self.root.after(3000, self._update_stats)

    def add_log(self, tag, color, message):
        """Add a line to the log."""
        now = datetime.datetime.now().strftime("%H:%M:%S")
        self.log.insert(tk.END, f"[{now}] ", "time")
        self.log.insert(tk.END, f"[{tag}] ", tag)
        self.log.insert(tk.END, f"{message}\n")
        self.log.tag_config("time",  foreground="#3a3d4a")
        self.log.tag_config(tag,     foreground=color)
        self.log.see(tk.END)

    def update(self, status, command="", response="", count=0):
        """Called from kernel to update UI."""
        colors = {
            "listening":  ("#6b8fff", "#1a2040", "Listening..."),
            "processing": ("#f4a535", "#2a2010", "Processing..."),
            "speaking":   ("#a78bfa", "#1e1a30", "Speaking..."),
            "ready":      ("#4edd8a", "#1a3a2a", "Ready"),
        }
        color, bg, label = colors.get(status, ("#4edd8a", "#1a3a2a", "Ready"))

        self.status_dot.config(fg=color)
        self.status_badge.config(fg=color, bg=bg, text=f" {label} ")

        if status == "listening":
            self.status_label.config(text="Listening... speak now!")
        elif status == "processing":
            self.status_label.config(text=f"Processing: '{command}'")
        elif status == "speaking":
            self.status_label.config(text=f"Speaking response...")
            self.cmd_label.config(text=f"You said: {command}")
            self.resp_label.config(text=f"Response: {response}")
            self.cmd_count.config(text=str(count))
            self.add_log("CMD", "#6b8fff", command)
            self.add_log("RSP", "#4edd8a", response)
        else:
            self.status_label.config(text="Listening for wake word 'Jarvis'...")

    def _on_text_command(self, event):
        """Handle typed commands."""
        text = self.text_input.get().strip()
        if not text:
            return
        self.text_input.delete(0, tk.END)
        self.add_log("TYPE", "#f4a535", f"Typed: {text}")
        if self.kernel:
            from core.intent_parser import parse_intent
            intent   = parse_intent(text.lower().replace("jarvis", "").strip())
            response = self.kernel.dispatch(intent)
            self.update("speaking", command=text, response=response,
                        count=self.kernel.cmd_count)

    def run(self):
        self.root.mainloop()