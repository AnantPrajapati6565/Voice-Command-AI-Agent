# kernel.py
import logging
import os
import config
import database.db as db

from core.voice_input   import VoiceInput
from core.voice_output  import VoiceOutput
from core.intent_parser import parse_intent
# from commands           import file_ops, app_launcher, system_info, process_mgr

from commands import file_ops, app_launcher, system_info, process_mgr
from commands import screenshot, reminder, whatsapp

os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename=config.LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

class VoiceKernel:
    def __init__(self):
        self.vin       = VoiceInput()
        self.vout      = VoiceOutput()
        self.running   = True
        self.cmd_count = 0
        self.gui       = None
        logging.info("Voice OS kernel initialized")
        db.start_session()

    def dispatch(self, intent: dict) -> str:
        name     = intent['groups'][0] if intent['groups'] else ""
        int_name = intent['intent']

        if int_name == "launch_app":
            return app_launcher.launch(name)
        elif int_name == "open_file":
            return file_ops.open_item(name)
        elif int_name == "list_files":
            files = file_ops.list_files(name)
            if files:
                return f"Found {len(files)} items. First ones: {', '.join(files[:4])}"
            return "Folder is empty or not found"
        elif int_name == "create_file":
            return file_ops.create_file(name)
        elif int_name == "delete_file":
            return file_ops.delete_item(name)
        elif int_name == "system_cpu":
            return system_info.get("cpu")
        elif int_name == "system_ram":
            return system_info.get("ram")
        elif int_name == "system_disk":
            return system_info.get("disk")
        elif int_name == "system_battery":
            return system_info.get("battery")
        elif int_name == "system_time":
            return system_info.get("time")
        elif int_name == "system_date":
            return system_info.get("date")
        elif int_name == "kill_process":
            return process_mgr.kill(name)
        elif int_name == "hello":
            return f"Hello! I am {config.APP_NAME} version {config.APP_VERSION}. How can I help?"
        elif int_name == "shutdown":
            self.running = False
            return "Shutting down Voice OS. Goodbye!"
        elif int_name == "screenshot":
            return screenshot.take_screenshot(name)

        elif int_name == "reminder":
            full_text = intent['groups'][0] if intent['groups'] else ""
            return reminder.set_reminder(full_text, self.vout.speak)

        elif int_name == "whatsapp":
            groups  = intent['groups']
            contact = groups[0] if groups and len(groups) > 0 else ""
            message = groups[1] if groups and len(groups) > 1 else ""
            return whatsapp.send_message(contact, message)

        else:
            return "Sorry, I did not understand that. Please try again."

    def run(self, gui=None):
        self.gui = gui
        self.vout.speak(f"{config.APP_NAME} started. Say {config.WAKE_WORD} followed by your command.")
        logging.info("Voice OS started")

        print("\n" + "="*50)
        print(f"  {config.APP_NAME} v{config.APP_VERSION}")
        print(f"  Wake word: {config.WAKE_WORD.upper()}")
        print(f"  Say: {config.WAKE_WORD} shutdown  to exit")
        print("="*50 + "\n")

        while self.running:
            if self.gui:
                self.gui.update("ready")

            print(f"[WAITING] Listening for '{config.WAKE_WORD}'...")
            text = self.vin.listen()

            if not text:
                continue

            if config.WAKE_WORD not in text.lower():
                print(f"[SKIP] No wake word. Heard: '{text}'")
                continue

            command = text.lower().replace(config.WAKE_WORD, "").strip()

            if not command:
                self.vout.speak("Yes? How can I help?")
                continue

            if self.gui:
                self.gui.update("processing", command=command)

            print(f"[COMMAND]  '{command}'")
            intent   = parse_intent(command)
            response = self.dispatch(intent)
            self.cmd_count += 1

            db.save_command(
                command  = command,
                intent   = intent['intent'],
                response = response,
                success  = intent['intent'] != "unknown"
            )

            logging.info(f"Command: '{command}' | Intent: {intent['intent']} | Response: {response}")
            print(f"[INTENT]   {intent['intent']}")
            print(f"[RESPONSE] {response}")
            print("-" * 40)

            if self.gui:
                self.gui.update("speaking", command=command,
                                response=response, count=self.cmd_count)

            self.vout.speak(response)

        db.end_session()
        logging.info("Voice OS stopped")
        self.vout.speak("Shutting down. Goodbye!")
        print("\nVoice OS stopped.")










        # Jarvis open notepad
# Jarvis cpu usage
# Jarvis what time is it
# Jarvis shutdown


# Jarvis take a screenshot                                 Screenshot saved on Desktop
# Jarvis remind me in 1 minute to drink water                  Alarm fires after 1 minute
# Jarvis send message to mom saying hello                      Opens WhatsApp Web