# ==========================================
# Web Search Module
# ==========================================

import webbrowser
import urllib.parse

from config.settings import (
    GOOGLE_URL,
    YOUTUBE_URL,
    WIKIPEDIA_URL
)


# ==========================================
# Open Website
# ==========================================

def open_website(url):
    """
    Open a website in the default browser.

    Args:
        url (str): Website URL

    Returns:
        str
    """

    try:
        webbrowser.open(url)
        return f"Opening {url}"

    except Exception as e:
        return f"Error opening website: {str(e)}"


# ==========================================
# Google Search
# ==========================================

def search_google(query):
    """
    Search anything on Google.

    Example:
        search_google("machine learning")
    """

    try:
        encoded_query = urllib.parse.quote(query)

        search_url = (
            f"https://www.google.com/search?q={encoded_query}"
        )

        webbrowser.open(search_url)

        return f"Searching Google for {query}"

    except Exception as e:
        return f"Google search failed: {str(e)}"


# ==========================================
# YouTube Search
# ==========================================

def search_youtube(query):
    """
    Search videos on YouTube.
    """

    try:
        encoded_query = urllib.parse.quote(query)

        search_url = (
            f"https://www.youtube.com/results?search_query={encoded_query}"
        )

        webbrowser.open(search_url)

        return f"Searching YouTube for {query}"

    except Exception as e:
        return f"YouTube search failed: {str(e)}"


# ==========================================
# Wikipedia Search
# ==========================================

def search_wikipedia(query):
    """
    Search Wikipedia.
    """

    try:
        encoded_query = urllib.parse.quote(query)

        search_url = (
            f"https://en.wikipedia.org/wiki/Special:Search?search={encoded_query}"
        )

        webbrowser.open(search_url)

        return f"Searching Wikipedia for {query}"

    except Exception as e:
        return f"Wikipedia search failed: {str(e)}"


# ==========================================
# Open Common Websites
# ==========================================

def open_google():
    return open_website(GOOGLE_URL)


def open_youtube():
    return open_website(YOUTUBE_URL)


def open_wikipedia():
    return open_website(WIKIPEDIA_URL)


# ==========================================
# Extract Search Query
# ==========================================

def extract_search_query(command):
    """
    Extract search terms from a voice command.

    Examples:

    Input:
        search python tutorial

    Output:
        python tutorial
    """

    keywords = [
        "in the web browser",
        "in web browser",
        "on the web browser",
        "on the web",
        "in the web",
        "in browser",
        "on browser",
        "in chrome",
        "on chrome",
        "in web",
        "search",
        "google",
        "youtube",
        "wikipedia",
        "for"
    ]

    query = command.lower()

    for keyword in keywords:
        query = query.replace(keyword, "")

    return query.strip()


# ==========================================
# Command Handler
# ==========================================

def handle_web_command(command):
    """
    Process search commands.
    """

    command = command.lower()

    if "youtube" in command:

        query = extract_search_query(command)

        if query:
            return search_youtube(query)

        return open_youtube()

    elif "wikipedia" in command:

        query = extract_search_query(command)

        if query:
            return search_wikipedia(query)

        return open_wikipedia()

    elif "google" in command or "search" in command:

        query = extract_search_query(command)

        if query:
            return search_google(query)

        return open_google()

    return "Search command not recognized."


# ==========================================
# Testing
# ==========================================

if __name__ == "__main__":

    print(search_google("python programming"))

    # print(search_youtube("machine learning"))
    # print(search_wikipedia("artificial intelligence"))