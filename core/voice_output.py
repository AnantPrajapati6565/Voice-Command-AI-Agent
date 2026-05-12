# core/voice_output.py
import pyttsx3
import threading

class VoiceOutput:
    def __init__(self):
        self.engine = pyttsx3.init()
        self._configure()
        print("[VoiceOutput] Speech engine ready.")

    def _configure(self):
        # Set English voice
        voices = self.engine.getProperty('voices')
        for v in voices:
            if 'zira' in v.name.lower() or 'english' in v.name.lower():
                self.engine.setProperty('voice', v.id)
                break

        self.engine.setProperty('rate', 170)     # Speed
        self.engine.setProperty('volume', 0.95)  # Volume

    def speak(self, text):
        print(f"[TTS] Speaking: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def speak_async(self, text):
        """Speak without freezing the program."""
        t = threading.Thread(target=self.speak, args=(text,), daemon=True)
        t.start()