# ==========================================
# Date and Time Handler
# ==========================================

from datetime import datetime


def get_time():
    """
    Returns the current system time.
    """

    current_time = datetime.now().strftime("%I:%M %p")

    return f"The current time is {current_time}"


def get_date():
    """
    Returns the current date.
    """

    current_date = datetime.now().strftime("%d %B %Y")

    return f"Today's date is {current_date}"


def get_day():
    """
    Returns the current day.
    """

    current_day = datetime.now().strftime("%A")

    return f"Today is {current_day}"


def get_datetime():
    """
    Returns full date and time.
    """

    current_datetime = datetime.now().strftime(
        "%A, %d %B %Y, %I:%M %p"
    )

    return f"Current date and time is {current_datetime}"


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    print(get_time())
    print(get_date())
    print(get_day())
    print(get_datetime())