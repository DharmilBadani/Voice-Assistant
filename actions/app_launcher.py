# ==========================================
# Application Launcher Module
# ==========================================

import os
import subprocess
import shutil
from config.settings import SUPPORTED_APPS


def launch_target(display_name, commands):
    """
    Try to launch an app using one or more Windows commands.

    Args:
        display_name (str): Friendly app name
        commands (list): Launch commands to try

    Returns:
        str: Success/Error message
    """

    errors = []

    for command in commands:

        try:
            if isinstance(command, str):

                if os.path.exists(command):
                    subprocess.Popen(command)
                    return f"Opening {display_name}"

                if shutil.which(command):
                    subprocess.Popen(command)
                    return f"Opening {display_name}"

            elif isinstance(command, list):

                executable = command[0]

                if executable == "cmd" or shutil.which(executable):
                    subprocess.Popen(command)
                    return f"Opening {display_name}"

        except Exception as e:
            errors.append(str(e))

    if errors:
        return f"Could not open {display_name}: {errors[-1]}"

    return f"{display_name} is not installed or is not available from the command line."


def open_application(app_name):
    """
    Opens an application based on its name.
    """

    app_name = app_name.lower().strip()

    if app_name in SUPPORTED_APPS:

        app_path = SUPPORTED_APPS[app_name]

        return launch_target(
            app_name,
            [
                app_path,
                app_name
            ]
        )

    app = get_app_match(app_name)

    if app:

        return launch_target(
            app["name"],
            app["commands"]
        )

    return f"I don't know how to open {app_name}."


# ==========================================
# Individual App Functions
# ==========================================

def open_chrome():
    """
    Open Google Chrome
    """
    return open_application("chrome")


def open_notepad():
    """
    Open Notepad
    """
    return open_application("notepad")


def open_calculator():
    """
    Open Calculator
    """
    return open_application("calculator")


def open_file_explorer():
    """
    Open File Explorer
    """

    try:
        subprocess.Popen("explorer")
        return "Opening File Explorer"

    except Exception as e:
        return f"Error opening File Explorer: {str(e)}"


def open_cmd():
    """
    Open Command Prompt
    """

    try:
        subprocess.Popen("cmd")
        return "Opening Command Prompt"

    except Exception as e:
        return f"Error opening Command Prompt: {str(e)}"


def open_vscode():
    """
    Open Visual Studio Code
    """

    try:
        subprocess.Popen("code")
        return "Opening Visual Studio Code"

    except Exception as e:
        return (
            "Visual Studio Code is not installed "
            "or 'code' command is unavailable."
        )


# ==========================================
# Application Command Mapping
# ==========================================

POPULAR_WINDOWS_APPS = [
    {
        "name": "Google Chrome",
        "aliases": ["google chrome", "chrome", "browser", "web browser", "internet browser"],
        "commands": [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            "chrome"
        ]
    },
    {
        "name": "Microsoft Edge",
        "aliases": ["microsoft edge", "edge", "edge browser"],
        "commands": ["msedge"]
    },
    {
        "name": "Firefox",
        "aliases": ["firefox", "mozilla firefox"],
        "commands": ["firefox"]
    },
    {
        "name": "Brave",
        "aliases": ["brave", "brave browser"],
        "commands": ["brave"]
    },
    {
        "name": "Notepad",
        "aliases": ["notepad", "notes", "text editor", "editor", "writing app"],
        "commands": [r"C:\Windows\System32\notepad.exe", "notepad"]
    },
    {
        "name": "Calculator",
        "aliases": ["calculator", "calc"],
        "commands": [r"C:\Windows\System32\calc.exe", "calc"]
    },
    {
        "name": "Paint",
        "aliases": ["paint", "mspaint"],
        "commands": ["mspaint"]
    },
    {
        "name": "Snipping Tool",
        "aliases": ["snipping tool", "snip", "screenshot tool"],
        "commands": ["snippingtool", ["cmd", "/c", "start", "", "ms-screenclip:"]]
    },
    {
        "name": "File Explorer",
        "aliases": ["file explorer", "explorer", "windows explorer", "files"],
        "commands": ["explorer"]
    },
    {
        "name": "Settings",
        "aliases": ["settings", "windows settings"],
        "commands": [["cmd", "/c", "start", "", "ms-settings:"]]
    },
    {
        "name": "Control Panel",
        "aliases": ["control panel"],
        "commands": ["control"]
    },
    {
        "name": "Task Manager",
        "aliases": ["task manager", "taskmgr"],
        "commands": ["taskmgr"]
    },
    {
        "name": "Command Prompt",
        "aliases": ["command prompt", "cmd"],
        "commands": ["cmd"]
    },
    {
        "name": "PowerShell",
        "aliases": ["powershell", "power shell"],
        "commands": ["powershell"]
    },
    {
        "name": "Windows Terminal",
        "aliases": ["windows terminal", "terminal"],
        "commands": ["wt"]
    },
    {
        "name": "Visual Studio Code",
        "aliases": ["visual studio code", "vs code", "vscode", "code editor"],
        "commands": ["code"]
    },
    {
        "name": "Microsoft Word",
        "aliases": ["microsoft word", "word", "ms word"],
        "commands": ["winword"]
    },
    {
        "name": "Microsoft Excel",
        "aliases": ["microsoft excel", "excel", "ms excel"],
        "commands": ["excel"]
    },
    {
        "name": "Microsoft PowerPoint",
        "aliases": ["microsoft powerpoint", "powerpoint", "power point", "ms powerpoint"],
        "commands": ["powerpnt"]
    },
    {
        "name": "Microsoft Outlook",
        "aliases": ["microsoft outlook", "outlook", "mail"],
        "commands": ["outlook"]
    },
    {
        "name": "OneNote",
        "aliases": ["onenote", "one note"],
        "commands": ["onenote"]
    },
    {
        "name": "Microsoft Teams",
        "aliases": ["microsoft teams", "teams"],
        "commands": ["ms-teams", "teams"]
    },
    {
        "name": "WhatsApp",
        "aliases": ["whatsapp", "whats app"],
        "commands": [["cmd", "/c", "start", "", "whatsapp:"], "WhatsApp"]
    },
    {
        "name": "Spotify",
        "aliases": ["spotify", "music"],
        "commands": [["cmd", "/c", "start", "", "spotify:"], "spotify"]
    },
    {
        "name": "Discord",
        "aliases": ["discord"],
        "commands": ["discord"]
    },
    {
        "name": "Slack",
        "aliases": ["slack"],
        "commands": ["slack"]
    },
    {
        "name": "Zoom",
        "aliases": ["zoom", "zoom meetings"],
        "commands": ["zoom"]
    },
    {
        "name": "Camera",
        "aliases": ["camera", "windows camera"],
        "commands": [["cmd", "/c", "start", "", "microsoft.windows.camera:"]]
    },
    {
        "name": "Microsoft Store",
        "aliases": ["microsoft store", "windows store", "store"],
        "commands": [["cmd", "/c", "start", "", "ms-windows-store:"]]
    },
    {
        "name": "YouTube",
        "aliases": ["youtube", "you tube"],
        "commands": [["cmd", "/c", "start", "", "https://www.youtube.com"]]
    },
    {
        "name": "Google",
        "aliases": ["google"],
        "commands": [["cmd", "/c", "start", "", "https://www.google.com"]]
    },
    {
        "name": "Wikipedia",
        "aliases": ["wikipedia"],
        "commands": [["cmd", "/c", "start", "", "https://www.wikipedia.org"]]
    }
]

APP_COMMAND_PREFIXES = [
    "open",
    "launch",
    "start",
    "run",
    "bring up"
]


def get_app_match(command):

    command = command.lower().strip()

    matches = []

    for app in POPULAR_WINDOWS_APPS:

        for alias in app["aliases"]:

            if alias in command:

                matches.append(
                    (
                        len(alias),
                        app
                    )
                )

    if not matches:

        return None

    matches.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return matches[0][1]


def is_app_launch_command(command):

    command = command.lower().strip()

    if not any(
        command.startswith(prefix)
        for prefix in APP_COMMAND_PREFIXES
    ):

        return False

    return get_app_match(command) is not None


def handle_app_command(command):
    """
    Handles application-related commands.

    Example:
        open chrome
        launch notepad
        start calculator
    """

    command = command.lower().strip()

    app = get_app_match(command)

    if app:

        return launch_target(
            app["name"],
            app["commands"]
        )

    return "Application not recognized."


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    print(open_chrome())

    # print(open_notepad())
    # print(open_calculator())
    # print(open_file_explorer())
    # print(open_cmd())
    # print(open_vscode())
