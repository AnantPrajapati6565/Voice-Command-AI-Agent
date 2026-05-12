# commands/reminder.py
import threading
import time
import re

_reminders = []

def _reminder_thread(message: str, seconds: int, speak_fn):
    time.sleep(seconds)
    speak_fn(f"Reminder! {message}")
    print(f"[REMINDER] Fired: {message}")

# def set_reminder(text: str, speak_fn) -> str:
#     if not text:
#         return "Please say what to remind you about."

#     text    = text.lower().strip()
#     seconds = 0

#     min_match = re.search(r'(\d+)\s*minute', text)
#     hr_match  = re.search(r'(\d+)\s*hour',   text)
#     sec_match = re.search(r'(\d+)\s*second',  text)

#     if min_match:
#         seconds += int(min_match.group(1)) * 60
#     if hr_match:
#         seconds += int(hr_match.group(1)) * 3600
#     if sec_match:
#         seconds += int(sec_match.group(1))

#     if seconds == 0:
#         return "Please say how long. Example — remind me in 5 minutes to drink water."

#     message = text
#     for pattern in [r'to (.+)$', r'about (.+)$', r'for (.+)$']:
#         match = re.search(pattern, text)
#         if match:
#             message = match.group(1)
#             break

#     t = threading.Thread(
#         target=_reminder_thread,
#         args=(message, seconds, speak_fn),
#         daemon=True
#     )
#     t.start()
#     _reminders.append({"message": message, "seconds": seconds})

#     if seconds >= 3600:
#         time_str = f"{seconds // 3600} hour"
#     elif seconds >= 60:
#         time_str = f"{seconds // 60} minute"
#     else:
#         time_str = f"{seconds} second"

#     return f"Reminder set! I will remind you to {message} in {time_str}."



  

def set_reminder(text: str, speak_fn) -> str:
    if not text:
        return "Please say what to remind you about."

    text    = text.lower().strip()
    seconds = 0

    min_match = re.search(r'(\d+)\s*(?:minute|min|m)', text)
    hr_match  = re.search(r'(\d+)\s*(?:hour|hr|h)',    text)
    sec_match = re.search(r'(\d+)\s*(?:second|sec|s)', text)

    if min_match:
        seconds += int(min_match.group(1)) * 60
    if hr_match:
        seconds += int(hr_match.group(1)) * 3600
    if sec_match:
        seconds += int(sec_match.group(1))

    if seconds == 0:
        return "Please say how long. Example — Jarvis alarm 5 min drink water."

    message = text
    for pattern in [r'to (.+)$', r'about (.+)$', r'for (.+)$',
                    r'(?:minute|min|m|hour|hr|second|sec)\s+(.+)$']:
        match = re.search(pattern, text)
        if match:
            message = match.group(1)
            break

    t = threading.Thread(
        target=_reminder_thread,
        args=(message, seconds, speak_fn),
        daemon=True
    )
    t.start()

    if seconds >= 3600:
        time_str = f"{seconds // 3600} hour"
    elif seconds >= 60:
        time_str = f"{seconds // 60} minute"
    else:
        time_str = f"{seconds} second"

    return f"Reminder set for {time_str}. I will remind you to {message}."






    # Jarvis alarm 1 min drink water
    # Jarvis message mom hello