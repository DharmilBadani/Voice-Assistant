# ==========================================
# Helper Functions
# ==========================================

import re


def clean_text(text):
    """
    Clean input text.
    """

    text = text.lower()

    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    text = text.strip()

    return text


def contains_word(text, keywords):

    text = text.lower()

    for word in keywords:

        if word.lower() in text:
            return True

    return False


if __name__ == "__main__":

    print(
        clean_text("Hello!!! Open Chrome.")
    )