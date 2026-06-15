# ==========================================
# Speech to Text Module
# ==========================================

import speech_recognition as sr
from config.settings import (
    LANGUAGE,
    LISTEN_TIMEOUT,
    PHRASE_TIME_LIMIT
)


class SpeechToText:
    def __init__(self):
        """
        Initialize speech recognizer.
        """
        self.recognizer = sr.Recognizer()

        # Improve recognition in noisy environments
        self.recognizer.energy_threshold = 150
        self.recognizer.dynamic_energy_threshold = False
        self.recognizer.pause_threshold = 0.8
        
        self.is_calibrated = False

        # List all available microphones to the console for debugging
        print("\n--- Available Microphones ---")
        for index, name in enumerate(sr.Microphone.list_microphone_names()):
            print(f"[{index}] {name}")
        print("-----------------------------\n")

    def listen(self):
        """
        Listen to user's voice and convert it to text.

        Returns:
            str: Recognized text or None
        """

        try:
            with sr.Microphone() as source:

                print("\nListening...")

                # Adjust for ambient noise only once
                # (Commented out to prevent overriding our manual sensitive threshold)
                # if not self.is_calibrated:
                #     self.recognizer.adjust_for_ambient_noise(
                #         source,
                #         duration=2
                #     )
                #     self.is_calibrated = True

                audio = self.recognizer.listen(
                    source,
                    timeout=LISTEN_TIMEOUT,
                    phrase_time_limit=PHRASE_TIME_LIMIT
                )

                print("Recognizing...")

                text = self.recognizer.recognize_google(
                    audio,
                    language=LANGUAGE
                )

                text = text.lower().strip()

                print(f"User: {text}")

                return text

        except sr.WaitTimeoutError:
            print("No speech detected.")
            return None

        except sr.UnknownValueError:
            print("Could not understand audio.")
            return "__NOT_RECOGNIZED__"

        except sr.RequestError as e:
            print(f"Speech Recognition Service Error: {e}")
            return None

        except Exception as e:
            print(f"Error: {e}")
            return None


# Reusable object
stt = SpeechToText()


def listen():
    """
    Global listen function.

    Example:
        command = listen()
    """
    return stt.listen()


# ==========================================
# Testing
# ==========================================
if __name__ == "__main__":

    print("Speech Recognition Test")
    print("Speak something into your microphone...\n")

    command = listen()

    if command:
        print(f"\nRecognized Text: {command}")
    else:
        print("\nNo valid speech detected.")