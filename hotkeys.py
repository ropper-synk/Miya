import keyboard
import json
import os
import threading
import app_launcher
import webbrowser

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), 'config.json')
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            return json.load(f)
    return {}

def setup_hotkeys(logger_callback=None):
    config = load_config()
    hotkeys = config.get("hotkeys", {})
    
    def on_excel():
        if logger_callback: logger_callback("Hotkey: Opening Excel")
        app_launcher.launch_app("excel")

    def on_whatsapp():
        if logger_callback: logger_callback("Hotkey: Opening WhatsApp Web")
        webbrowser.open("https://web.whatsapp.com")

    def on_browser():
        if logger_callback: logger_callback("Hotkey: Opening Browser")
        webbrowser.open("https://www.google.com")

    # Mapping keys from config to functions
    if "open_excel" in hotkeys:
        keyboard.add_hotkey(hotkeys["open_excel"], on_excel)
    if "open_whatsapp" in hotkeys:
        keyboard.add_hotkey(hotkeys["open_whatsapp"], on_whatsapp)
    if "open_browser" in hotkeys:
        keyboard.add_hotkey(hotkeys["open_browser"], on_browser)

    # Allow for custom hotkey registration as requested
    # This could be expanded in the future to dynamic hotkeys

def start_hotkey_listener(logger_callback=None):
    hotkey_thread = threading.Thread(target=setup_hotkeys, args=(logger_callback,), daemon=True)
    hotkey_thread.start()

if __name__ == "__main__":
    setup_hotkeys(print)
    print("Hotkeys active. Press Ctrl+Alt+E for Excel. Press Esc to stop.")
    keyboard.wait('esc')
