# ==========================================
# AI Voice Assistant Configuration Settings
# ==========================================

# ------------------------------------------
# Assistant Information
# ------------------------------------------

ASSISTANT_NAME = "Jarvis"

# ------------------------------------------
# Speech Recognition Settings
# ------------------------------------------

LANGUAGE = "en-US"

LISTEN_TIMEOUT = 8

PHRASE_TIME_LIMIT = 15

# ------------------------------------------
# Text To Speech Settings
# ------------------------------------------

VOICE_RATE = 170

VOICE_VOLUME = 1.0

# 0 = First available voice
# 1 = Second available voice
VOICE_ID = 0

# ------------------------------------------
# Application Paths (Windows)
# ------------------------------------------

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

NOTEPAD_PATH = r"C:\Windows\System32\notepad.exe"

CALCULATOR_PATH = r"C:\Windows\System32\calc.exe"

# ------------------------------------------
# Supported Applications
# ------------------------------------------

SUPPORTED_APPS = {
    "chrome": CHROME_PATH,
    "notepad": NOTEPAD_PATH,
    "calculator": CALCULATOR_PATH
}

# ------------------------------------------
# Websites
# ------------------------------------------

GOOGLE_URL = "https://www.google.com"

YOUTUBE_URL = "https://www.youtube.com"

WIKIPEDIA_URL = "https://www.wikipedia.org"

SUPPORTED_WEBSITES = {
    "google": GOOGLE_URL,
    "youtube": YOUTUBE_URL,
    "wikipedia": WIKIPEDIA_URL
}

# ------------------------------------------
# Logging
# ------------------------------------------

LOG_FILE = "assistant.log"

# ------------------------------------------
# Machine Learning
# ------------------------------------------

MODEL_PATH = "nlp/model.pkl"

TRAINING_DATA_PATH = "data/training_data.csv"

# ------------------------------------------
# Database
# ------------------------------------------

DATABASE_NAME = "assistant.db"

# ------------------------------------------
# Wake Word
# ------------------------------------------

WAKE_WORD = "jarvis"

# ------------------------------------------
# Assistant Messages
# ------------------------------------------

GREETING_MESSAGE = (
    f"Hello, I am {ASSISTANT_NAME}. "
    "How can I help you today?"
)

GOODBYE_MESSAGE = (
    "Goodbye. Have a nice day."
)

UNKNOWN_COMMAND_MESSAGE = (
    "Sorry, I did not understand that command."
)

# ------------------------------------------
# Exit Commands
# ------------------------------------------

EXIT_COMMANDS = [
    "exit",
    "quit",
    "bye",
    "goodbye",
    "stop",
    "close jarvis",
    "close"
]

# ------------------------------------------
# Supported Intents
# ------------------------------------------

SUPPORTED_INTENTS = [
    "open_app",
    "get_time",
    "get_date",
    "search_web",
    "shutdown",
    "restart",
    "lock",
    "sleep",
    "logout",
    "list_capabilities",
    "get_cpu_usage",
    "get_battery_status",
    "get_disk_space"
]

# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    print("Settings Loaded Successfully")

    print(f"Assistant Name : {ASSISTANT_NAME}")

    print(f"Voice Rate : {VOICE_RATE}")

    print(f"Voice Volume : {VOICE_VOLUME}")

    print(f"Wake Word : {WAKE_WORD}")