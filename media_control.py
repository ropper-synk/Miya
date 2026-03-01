import os
import pyautogui
import keyboard

def volume_up():
    """Increases the system volume."""
    pyautogui.press("volumeup")

def volume_down():
    """Decreases the system volume."""
    pyautogui.press("volumedown")

def mute_system():
    """Mutes/unmutes the system volume."""
    pyautogui.press("volumemute")

def play_pause():
    """Plays or pauses media."""
    pyautogui.press("playpause")

def play_file(file_path):
    """Plays a specific media file using the default application."""
    if os.path.exists(file_path):
        os.startfile(file_path)
    else:
        raise FileNotFoundError(f"Media file not found: {file_path}")

if __name__ == "__main__":
    # Testing media keys would require physical observation
    print("Media control module ready.")
