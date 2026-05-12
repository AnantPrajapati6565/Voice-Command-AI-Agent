# core/voice_input.py
import speech_recognition as sr
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import config

class VoiceInput:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold        = 4000
        self.recognizer.dynamic_energy_threshold = True
        print("[VoiceInput] Microphone engine ready.")

    def listen(self, timeout=None, phrase_limit=None):
        timeout      = timeout      or config.LISTEN_TIMEOUT
        phrase_limit = phrase_limit or config.PHRASE_TIME_LIMIT

        with sr.Microphone() as source:
            print("[MIC] Adjusting for noise... please wait")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            print("[MIC] Listening... speak now!")
            try:
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_limit
                )
            except sr.WaitTimeoutError:
                print("[MIC] No speech detected.")
                return None

        return self._transcribe(audio)

    def _transcribe(self, audio):
        try:
            text = self.recognizer.recognize_google(audio)
            print(f"[STT] You said: {text}")
            return text.lower().strip()
        except sr.UnknownValueError:
            print("[STT] Could not understand. Try again.")
            return None
        except sr.RequestError:
            print("[STT] No internet connection!")
            return None