# ==========================================
# System Monitoring & Diagnostics Module
# ==========================================

import psutil
import shutil


def get_cpu_usage():
    """
    Retrieve the current CPU usage percentage.
    Note: interval=1 blocks for 1 second to get an accurate reading.
    """
    try:
        usage = psutil.cpu_percent(interval=1)
        return f"The current CPU usage is at {usage} percent."
    except Exception as e:
        return f"Error retrieving CPU usage: {str(e)}"


def get_battery_status():
    """
    Retrieve the current battery percentage and plug status.
    """
    try:
        if not hasattr(psutil, "sensors_battery"):
            return "Battery monitoring is not supported on this system."
            
        battery = psutil.sensors_battery()
        if battery is None:
            return "I couldn't detect a battery. You might be running on a desktop."
            
        percent = int(battery.percent)
        plugged = "plugged in" if battery.power_plugged else "not plugged in"
        return f"Your battery is at {percent} percent and is currently {plugged}."
    except Exception as e:
        return f"Error retrieving battery status: {str(e)}"


def get_disk_space():
    """
    Retrieve the free space available on the main drive.
    """
    try:
        total, used, free = shutil.disk_usage("/")
        free_gb = free // (2**30)  # Convert bytes to gigabytes
        return f"You have {free_gb} gigabytes of free disk space on your main drive."
    except Exception as e:
        return f"Error retrieving disk space: {str(e)}"