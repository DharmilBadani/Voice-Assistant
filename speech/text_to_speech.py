# ==========================================
# Text to Speech Module
# ==========================================

import pyttsx3
from config.settings import VOICE_RATE, VOICE_VOLUME, VOICE_ID


class TextToSpeech:
    def __init__(self):
        """
        Initialize the TTS engine and configure voice settings.
        """
        self.engine = None
        self.callback = None

        try:
            self.engine = pyttsx3.init()

            # Set speaking rate
            self.engine.setProperty("rate", VOICE_RATE)

            # Set volume
            self.engine.setProperty("volume", VOICE_VOLUME)

            # Set voice (male/female depending on system availability)
            voices = self.engine.getProperty("voices")

            if len(voices) > VOICE_ID:
                self.engine.setProperty("voice", voices[VOICE_ID].id)

        except Exception as e:
            print(f"Text to Speech unavailable: {e}")

    def speak(self, text):
        """
        Convert text to speech.

        Args:
            text (str): Text to be spoken.
        """
        if not text:
            return

        print(f"{text}")  # Display assistant response in console

        if self.callback:
            self.callback(text)

        if not self.engine:
            return

        self.engine.say(text)
        self.engine.runAndWait()


# Create a reusable instance
tts = TextToSpeech()


def speak(text):
    """
    Global speak function for easy access.

    Example:
        speak("Hello, how are you?")
    """
    tts.speak(text)


# ==========================
# Testing
# ==========================
if __name__ == "__main__":
    speak("Hello, I am Jarvis. Your voice assistant is now working.")
