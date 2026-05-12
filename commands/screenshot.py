# commands/screenshot.py
import os
import datetime
from PIL import ImageGrab

def take_screenshot(name: str = None) -> str:
    try:
        folder = os.path.join(os.path.expanduser("~/Desktop"),
                              "VoiceOS_Screenshots")
        os.makedirs(folder, exist_ok=True)

        if name and name.strip():
            filename = f"{name.strip().replace(' ', '_')}.png"
        else:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename  = f"screenshot_{timestamp}.png"

        path       = os.path.join(folder, filename)
        screenshot = ImageGrab.grab()
        screenshot.save(path)

        return f"Screenshot saved as {filename} on your Desktop."

    except Exception as e:
        return f"Could not take screenshot. Error: {e}"