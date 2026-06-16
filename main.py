# ==========================================
# AI Voice Assistant - Main Application
# ==========================================

from speech.text_to_speech import speak
from speech.speech_to_text import listen

from config.settings import (
    ASSISTANT_NAME,
    GREETING_MESSAGE,
    GOODBYE_MESSAGE,
    EXIT_COMMANDS
)

from nlp.predict_intent import predict_intent

from actions.datetime_handler import (
    get_time,
    get_date
)

from actions.app_launcher import (
    handle_app_command,
    is_app_launch_command
)

from actions.web_search import (
    handle_web_command
)

from actions.system_control import (
    handle_system_command
)

from actions.system_monitor import (
    get_cpu_usage,
    get_battery_status,
    get_disk_space
)

from utils.logger import (
    log_command
)

# ==========================================
# Configuration
# ==========================================

CONFIDENCE_THRESHOLD = 0.50

DANGEROUS_SYSTEM_INTENTS = [
    "shutdown",
    "restart",
    "lock",
    "sleep",
    "logout"
]

DANGEROUS_SYSTEM_KEYWORDS = {
    "shutdown": [
        "shutdown",
        "shut down",
        "turn off",
        "power off",
        "switch off",
        "power down"
    ],
    "restart": [
        "restart",
        "reboot"
    ],
    "lock": [
        "lock"
    ],
    "sleep": [
        "sleep",
        "sleep mode"
    ],
    "logout": [
        "logout",
        "log out",
        "sign out"
    ]
}

SEARCH_PREFIXES = [
    "search",
    "google",
    "youtube",
    "wikipedia",
    "find",
    "look up"
]

CONFIRMATION_KEYWORDS = [
    "yes",
    "yeah",
    "yep",
    "confirm",
    "sure",
    "do it",
    "proceed"
]

CANCELLATION_KEYWORDS = [
    "no",
    "nope",
    "cancel",
    "stop",
    "don't",
    "do not"
]

GREETING_KEYWORDS = [
    "hello",
    "hi",
    "hey",
    "greetings"
]


# ==========================================
# Confirmation
# ==========================================

def detect_dangerous_system_intent(command):

    if any(
        command.startswith(prefix)
        for prefix in SEARCH_PREFIXES
    ):

        return None

    for intent, keywords in DANGEROUS_SYSTEM_KEYWORDS.items():

        for keyword in keywords:

            if keyword in command:

                return intent

    return None


def confirm_system_action(intent, confirmation_callback=None):

    action_name = intent.replace("_", " ")

    if confirmation_callback:

        if confirmation_callback(action_name):

            return True

        speak(
            "Action cancelled."
        )

        return False

    speak(
        f"Are you sure you want to {action_name}? "
        "Please say yes to confirm or no to cancel."
    )

    confirmation = listen()

    if not confirmation:

        speak(
            "I did not hear a confirmation. "
            "The action has been cancelled."
        )

        return False

    confirmation = confirmation.lower().strip()

    print(
        f"Confirmation : {confirmation}"
    )

    for keyword in CANCELLATION_KEYWORDS:

        if keyword in confirmation:

            speak(
                "Action cancelled."
            )

            return False

    for keyword in CONFIRMATION_KEYWORDS:

        if keyword in confirmation:

            return True

    speak(
        "Confirmation not recognized. "
        "The action has been cancelled."
    )

    return False


# ==========================================
# Process Command
# ==========================================

def process_command(command, confirmation_callback=None):

    if not command:
        return True

    command = command.lower().strip()

    print("\n" + "=" * 50)
    print(f"User Command : {command}")

    log_command(command)

    # ======================================
    # Exit Commands
    # ======================================

    if command in EXIT_COMMANDS:

        speak(GOODBYE_MESSAGE)

        return False

    # ======================================
    # Assistant Name
    # ======================================

    if (
        "your name" in command
        or "who are you" in command
    ):

        speak(
            f"My name is {ASSISTANT_NAME}"
        )

        return True

    # ======================================
    # Greeting Check
    # ======================================

    if any(
        command == greeting or command.startswith(f"{greeting} ")
        for greeting in GREETING_KEYWORDS
    ):

        speak(
            f"Hello, myself {ASSISTANT_NAME} voice assistant. How may I help you today?"
        )

        return True

    # ======================================
    # Deterministic Safety Check
    # ======================================

    system_intent = detect_dangerous_system_intent(
        command
    )

    if system_intent:

        print(
            f"Safety Intent: {system_intent}"
        )

        if not confirm_system_action(
            system_intent,
            confirmation_callback
        ):

            return True

        response = handle_system_command(
            system_intent
        )

        print(f"Response : {response}")

        speak(response)

        return True

    # ======================================
    # Deterministic App Launch Check
    # ======================================

    if is_app_launch_command(command):

        response = handle_app_command(
            command
        )

        print(f"Response : {response}")

        speak(response)

        return True

    # ======================================
    # Predict Intent
    # ======================================

    try:

        result = predict_intent(command)

        intent = result["intent"]

        confidence = result["confidence"]

        print(f"Intent      : {intent}")
        print(f"Confidence  : {confidence}")

    except Exception as e:

        print(f"Prediction Error: {e}")

        speak(
            "Sorry, I encountered an error."
        )

        return True

    # ======================================
    # Confidence Check
    # ======================================

    if confidence < CONFIDENCE_THRESHOLD:

        speak(
            "I am not sure what you mean. "
            "Please try again."
        )

        return True

    # ======================================
    # Intent Routing
    # ======================================

    if intent == "get_time":

        speak(
            get_time()
        )

        return True

    elif intent == "get_date":

        speak(
            get_date()
        )

        return True

    elif intent == "open_app":

        response = handle_app_command(
            command
        )

        print(f"Response : {response}")

        speak(response)

        return True

    elif intent == "search_web":

        response = handle_web_command(
            command
        )

        print(f"Response : {response}")

        speak(response)

        return True

    elif intent == "list_capabilities":

        response = (
            "I can open applications, search the web, tell you the time and date, "
            "and perform system commands like shutdown, restart, and lock."
        )

        print(f"Response : {response}")

        speak(response)

        return True

    elif intent == "get_cpu_usage":

        speak(get_cpu_usage())

        return True

    elif intent == "get_battery_status":

        speak(get_battery_status())

        return True

    elif intent == "get_disk_space":

        speak(get_disk_space())

        return True

    elif intent in DANGEROUS_SYSTEM_INTENTS:

        if not confirm_system_action(
            intent,
            confirmation_callback
        ):

            return True

        response = handle_system_command(
            command
        )

        print(f"Response : {response}")

        speak(response)

        return True

    # ======================================
    # Unknown Intent
    # ======================================

    speak(
        "Sorry, I do not know how to perform that task."
    )

    return True

# ==========================================
# Main Function
# ==========================================

def main():

    print("\n" + "=" * 60)

    print(
        f"{ASSISTANT_NAME} Voice Assistant Started"
    )

    print("=" * 60)

    speak(
        GREETING_MESSAGE
    )

    while True:

        input("\nPress Enter to wake the assistant...")

        print("\nListening for command...")

        command = listen()

        if not command:
            continue

        should_continue = process_command(
            command
        )

        if not should_continue:
            break

    print(
        "\nAssistant Closed."
    )


# ==========================================
# Entry Point
# ==========================================

if __name__ == "__main__":

    main()
