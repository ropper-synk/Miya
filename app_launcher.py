import os
import subprocess
import json

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), 'config.json')
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            return json.load(f)
    return {}

def launch_app(app_name):
    """Launches an application by name or common path."""
    config = load_config()
    app_paths = config.get("app_paths", {})
    
    # Check config first
    if app_name.lower() in app_paths:
        path = app_paths[app_name.lower()]
        try:
            os.startfile(path)
            return True
        except Exception as e:
            print(f"Error launching {app_name} from config path: {e}")

    # Common Windows apps if not in config or config launch failed
    common_apps = {
        "excel": "excel",
        "word": "winword",
        "notepad": "notepad",
        "calculator": "calc",
        "cmd": "cmd",
        "browser": "start chrome" # Fallback to start command for default browser
    }
    
    if app_name.lower() in common_apps:
        try:
            subprocess.Popen(common_apps[app_name.lower()], shell=True)
            return True
        except Exception as e:
            print(f"Error launching common app {app_name}: {e}")

    return False

def open_path(path):
    """Opens a specific file or folder by path."""
    if os.path.exists(path):
        os.startfile(path)
        return True
    return False

if __name__ == "__main__":
    # Test loading config and launching notepad
    print(f"Config loaded: {load_config()}")
    # launch_app("notepad")
