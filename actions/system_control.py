# ==========================================
# System Control Module
# ==========================================

import os
import ctypes
import subprocess


# ==========================================
# Shutdown System
# ==========================================

def shutdown_pc():
    """
    Shutdown the computer after 10 seconds.
    """

    try:
        os.system("shutdown /s /t 10")
        return "Shutting down the computer in 10 seconds."

    except Exception as e:
        return f"Error during shutdown: {str(e)}"


# ==========================================
# Restart System
# ==========================================

def restart_pc():
    """
    Restart the computer after 10 seconds.
    """

    try:
        os.system("shutdown /r /t 10")
        return "Restarting the computer in 10 seconds."

    except Exception as e:
        return f"Error during restart: {str(e)}"


# ==========================================
# Cancel Shutdown/Restart
# ==========================================

def cancel_shutdown():
    """
    Cancel scheduled shutdown or restart.
    """

    try:
        os.system("shutdown /a")
        return "Shutdown or restart has been cancelled."

    except Exception as e:
        return f"Error cancelling shutdown: {str(e)}"


# ==========================================
# Lock Computer
# ==========================================

def lock_pc():
    """
    Lock Windows session.
    """

    try:
        ctypes.windll.user32.LockWorkStation()
        return "Locking the computer."

    except Exception as e:
        return f"Error locking computer: {str(e)}"


# ==========================================
# Logout User
# ==========================================

def logout_pc():
    """
    Logout current user.
    """

    try:
        os.system("shutdown /l")
        return "Logging out."

    except Exception as e:
        return f"Error logging out: {str(e)}"


# ==========================================
# Sleep Computer
# ==========================================

def sleep_pc():
    """
    Put computer to sleep.
    """

    try:
        subprocess.run(
            [
                "rundll32.exe",
                "powrprof.dll,SetSuspendState",
                "0,1,0"
            ]
        )

        return "Putting computer to sleep."

    except Exception as e:
        return f"Error putting computer to sleep: {str(e)}"


# ==========================================
# Command Handler
# ==========================================

def handle_system_command(command):

    command = command.lower()

    if (
        "cancel shutdown" in command
        or "cancel restart" in command
    ):

        return cancel_shutdown()

    elif (
        "shutdown" in command
        or "shut down" in command
        or "turn off" in command
        or "power off" in command
        or "switch off" in command
        or "power down" in command
    ):

        return shutdown_pc()

    elif (
        "restart" in command
        or "reboot" in command
    ):

        return restart_pc()

    elif "lock" in command:
        return lock_pc()

    elif (
        "logout" in command
        or "log out" in command
        or "sign out" in command
    ):

        return logout_pc()

    elif "sleep" in command:
        return sleep_pc()

    return "System command not recognized."


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    print("System Control Test")

    # Uncomment one at a time

    # print(shutdown_pc())
    # print(restart_pc())
    # print(cancel_shutdown())
    # print(lock_pc())
    # print(logout_pc())
    # print(sleep_pc())

    print("Testing completed.")
