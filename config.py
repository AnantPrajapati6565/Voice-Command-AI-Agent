# config.py — Central Configuration for Voice OS
import os

# ── Wake Word ──────────────────────────────────
WAKE_WORD      = "jarvis"

# ── Voice Settings ─────────────────────────────
SPEECH_RATE    = 170       # Words per minute
SPEECH_VOLUME  = 0.95      # 0.0 to 1.0

# ── Microphone Settings ────────────────────────
LISTEN_TIMEOUT    = 10     # Seconds to wait for speech
PHRASE_TIME_LIMIT = 8      # Max seconds per phrase

# ── Common Windows Paths ───────────────────────
DESKTOP   = os.path.expanduser("~/Desktop")
DOWNLOADS = os.path.expanduser("~/Downloads")
DOCUMENTS = os.path.expanduser("~/Documents")

# ── Logging ────────────────────────────────────
LOG_FILE   = "logs/voice_os.log"
LOG_ENABLED = True

# ── App Info ───────────────────────────────────
APP_NAME    = "Voice OS"
APP_VERSION = "1.0.0"
AUTHOR      = "Your Name"