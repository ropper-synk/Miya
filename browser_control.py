import webbrowser
import pywhatkit

def open_browser(url="https://www.google.com"):
    """Opens the default browser at the specified URL."""
    webbrowser.open(url)

def google_search(query):
    """Searches Google for the given query."""
    pywhatkit.search(query)

def play_on_youtube(topic):
    """Plays the first relevant video on YouTube for the given topic."""
    pywhatkit.playonyt(topic)

def open_whatsapp():
    """Opens WhatsApp Web."""
    webbrowser.open("https://web.whatsapp.com")

if __name__ == "__main__":
    # Test browser functions
    print("Browser control module ready.")
