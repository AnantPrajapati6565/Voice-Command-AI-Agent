# commands/whatsapp.py
import pywhatkit as kit
import datetime

CONTACTS = {
    "mom":    "+918299820752",
    "mum": "+918299820752",  # added
    "dad":    "+91XXXXXXXXXX",
    "friend": "+91XXXXXXXXXX",
}

def send_message(contact: str, message: str) -> str:
    if not contact:
        return "Please say who to send the message to."
    if not message:
        return "Please say what message to send."

    contact = contact.lower().strip()
    number  = CONTACTS.get(contact)

    if not number or "XXXX" in number:
        return f"Contact {contact} not found. Please add their number in whatsapp.py"

    try:
        now      = datetime.datetime.now()
        send_hr  = now.hour
        send_min = now.minute + 2
        if send_min >= 60:
            send_min -= 60
            send_hr  += 1

        kit.sendwhatmsg(number, message, send_hr, send_min,
                        wait_time=15, tab_close=True)
        return f"WhatsApp message sent to {contact} successfully."

    except Exception as e:
        return f"Could not send message. Make sure WhatsApp Web is open in Chrome."