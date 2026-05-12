# commands/app_launcher.py
import subprocess
import os

APP_MAP = {
    # Notepad aliases
    "notepad":          "notepad.exe",
    "note":             "notepad.exe",
    "notes":            "notepad.exe",
    "note pad":         "notepad.exe",

    # Calculator aliases
    "calculator":       "calc.exe",
    "calculate":        "calc.exe",
    "calc":             "calc.exe",

    # Paint aliases
    "paint":            "mspaint.exe",
    "ms paint":         "mspaint.exe",

    # System apps
    "file explorer":    "explorer.exe",
    "explorer":         "explorer.exe",
    "files":            "explorer.exe",
    "task manager":     "taskmgr.exe",
    "tasks":            "taskmgr.exe",
    "cmd":              "cmd.exe",
    "command prompt":   "cmd.exe",
    "powershell":       "powershell.exe",

    # Browsers
    "chrome":           r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "google":           r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "google chrome":    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "firefox":          r"C:\Program Files\Mozilla Firefox\firefox.exe",
    "edge":             "msedge.exe",

    # Office
    "word":             r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "excel":            r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
    "powerpoint":       r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE",

    # VS Code
    "vs code":          os.path.expanduser(r"~\AppData\Local\Programs\Microsoft VS Code\Code.exe"),
    "vscode":           os.path.expanduser(r"~\AppData\Local\Programs\Microsoft VS Code\Code.exe"),
    "code":             os.path.expanduser(r"~\AppData\Local\Programs\Microsoft VS Code\Code.exe"),
}

def launch(app_name: str) -> str:
    if not app_name:
        return "Please say which app to open"

    app_name = app_name.lower().strip()

    # Check our map first
    exe = APP_MAP.get(app_name)
    if exe:
        try:
            subprocess.Popen(exe, shell=True)
            return f"Opening {app_name}"
        except Exception:
            return f"Could not open {app_name}"

    # Try running it directly
    try:
        subprocess.Popen(app_name + ".exe", shell=True)
        return f"Opening {app_name}"
    except Exception:
        return f"App {app_name} not found. You can add it to APP_MAP."