import pyttsx3
import speech_recognition as sr
import json
import os

class VoiceEngine:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.config = self._load_config()
        self._setup_voice()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

    def _load_config(self):
        config_path = os.path.join(os.path.dirname(__file__), 'config.json')
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                return json.load(f)
        return {"settings": {"tts_rate": 150, "tts_volume": 1.0}}

    def _setup_voice(self):
        settings = self.config.get("settings", {})
        self.engine.setProperty('rate', settings.get("tts_rate", 150))
        self.engine.setProperty('volume', settings.get("tts_volume", 1.0))
        voices = self.engine.getProperty('voices')
        # Default to the first available voice (usually English)
        if voices:
            self.engine.setProperty('voice', voices[0].id)

    def speak(self, text):
        """Converts text to speech."""
        print(f"Assistant: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self):
        """Listens for voice input and returns it as text."""
        with self.microphone as source:
            print("Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                print("Recognizing...")
                query = self.recognizer.recognize_google(audio, language='en-in')
                print(f"User said: {query}")
                return query.lower()
            except sr.WaitTimeoutError:
                return None
            except sr.UnknownValueError:
                print("Sorry, I didn't catch that.")
                return None
            except sr.RequestError:
                print("Network error. Please check your internet connection.")
                return "error"
            except Exception as e:
                print(f"An error occurred: {e}")
                return None

if __name__ == "__main__":
    # Test voice engine
    ve = VoiceEngine()
    # ve.speak("Hello, how can I help you today?")
    # query = ve.listen()
    # if query:
    #     ve.speak(f"You said: {query}")
