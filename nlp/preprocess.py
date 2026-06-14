# ==========================================
# NLP Preprocessing
# ==========================================

import re

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()

try:
    stop_words = set(
        stopwords.words("english")
    )
except LookupError:
    stop_words = {
        "a",
        "an",
        "and",
        "are",
        "for",
        "in",
        "is",
        "it",
        "of",
        "on",
        "please",
        "the",
        "to",
    }


def lemmatize_word(word):
    try:
        return lemmatizer.lemmatize(word)
    except LookupError:
        return word


def preprocess_text(text):

    text = text.lower()

    text = re.sub(
        r"[^a-zA-Z0-9\s]",
        "",
        text
    )

    words = text.split()

    words = [
        lemmatize_word(word)
        for word in words
        if word not in stop_words
    ]

    return " ".join(words)


if __name__ == "__main__":

    sample = "Please open the Chrome browser"

    print(preprocess_text(sample))
