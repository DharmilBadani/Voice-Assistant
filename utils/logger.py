# ==========================================
# Logger Utility
# ==========================================

import logging
from config.settings import LOG_FILE


logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


def log_command(command, status="SUCCESS"):
    """
    Log user commands.
    """

    logging.info(
        f"COMMAND: {command} | STATUS: {status}"
    )


if __name__ == "__main__":

    log_command("open chrome")
    print("Log written successfully.")