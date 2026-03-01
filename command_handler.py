import system_control
import media_control
import app_launcher
import browser_control
import os
from ai_engine import AIEngine

class CommandHandler:
    def __init__(self, voice_engine=None):
        self.ve = voice_engine
        self.ai = AIEngine()

    def handle(self, command):
        import re
        command = command.lower().strip()
        
        if not command:
            return "Empty command."

        # 1. URL/Website detection (Highest Priority)
        # Matches patterns like example.com, ycis.ac.in, www.google.com
        url_pattern = r'([a-zA-Z0-9-]+\.[a-zA-Z0-9.-]{2,})'
        matches = re.findall(url_pattern, command)
        if matches:
            # Filter out common false positives or system files
            filtered_matches = [m for m in matches if m not in ["system.info", "app.log", "config.json"]]
            if filtered_matches:
                url = filtered_matches[0]
                full_url = url if url.startswith("http") else "https://" + url
                browser_control.open_browser(full_url)
                return f"Opening website: {url}"

        # 2. Drive / Path detection (New)
        # Matches patterns like C: or F: drive
        drive_pattern = r'([a-zA-Z]:)'
        drive_match = re.search(drive_pattern, command)
        if drive_match:
            drive_path = drive_match.group(1).upper() + "\\"
            if app_launcher.open_path(drive_path):
                return f"Opening drive: {drive_path}"

        # 3. System Control
        if any(k in command for k in ["shutdown", "shut down"]):
            return "Shutting down system."
        if "restart" in command:
            return "Restarting system."
        if "lock" in command:
            system_control.lock_pc()
            return "Locking PC."
        if "screenshot" in command:
            file = system_control.take_screenshot()
            return f"Screenshot taken and saved as {file}."
        if any(k in command for k in ["system info", "cpu usage", "ram usage", "status"]):
            return system_control.get_system_info()

        # 4. YouTube & WhatsApp
        if any(k in command for k in ["youtube", "yotuube", "utube"]):
            topic = ""
            if "play" in command: topic = command.split("play")[-1].strip()
            elif "search" in command: topic = command.split("search")[-1].strip()
            elif "open" in command: topic = command.split("open")[-1].replace("youtube", "").replace("yotuube", "").strip()
            
            if topic:
                browser_control.play_on_youtube(topic)
                return f"Playing {topic} on YouTube."
            browser_control.open_browser("https://www.youtube.com")
            return "Opening YouTube."

        if "whatsapp" in command:
            browser_control.open_whatsapp()
            return "Opening WhatsApp Web."

        # 5. Search Engines
        if "google" in command or "search" in command:
            query = ""
            if "google" in command: query = command.split("google")[-1].strip()
            elif "search" in command: query = command.split("search")[-1].strip()
            
            if query:
                browser_control.google_search(query)
                return f"Searching Google for: {query}"
            browser_control.open_browser()
            return "Opening Google."

        # 6. Application Control
        launch_keys = ["open", "launch", "run", "start"]
        if any(k in command for k in launch_keys):
            # Target apps with typo tolerance
            if any(k in command for k in ["excel", "excl", "excll"]):
                if app_launcher.launch_app("excel"): return "Opening Microsoft Excel."
            elif any(k in command for k in ["word", "winword", "ms word"]):
                if app_launcher.launch_app("word"): return "Opening Microsoft Word."
            elif any(k in command for k in ["notepad", "noetpad", "notpad"]):
                app_launcher.launch_app("notepad"); return "Opening Notepad."
            elif any(k in command for k in ["calculator", "calc", "calculater"]):
                app_launcher.launch_app("calculator"); return "Opening Calculator."
            elif any(k in command for k in ["cmd", "command prompt", "terminal", "powershell"]):
                app_launcher.launch_app("cmd"); return "Opening Command Prompt."
            elif any(k in command for k in ["chrome", "browser", "google chrome", "edge"]):
                browser_control.open_browser(); return "Opening web browser."
            elif "folder" in command:
                folder_name = command.split("folder")[-1].strip()
                path = os.path.expanduser(f"~/{folder_name.capitalize()}")
                if app_launcher.open_path(path): return f"Opening folder: {folder_name}"
            elif ":" in command: # Fallback for drive/path if not caught by drive_pattern
                 # Handled by drive_pattern now, but good to have fallback
                 pass

        # 7. Media Control
        if "volume up" in command:
            media_control.volume_up(); return "Increasing volume."
        if "volume down" in command:
            media_control.volume_down(); return "Decreasing volume."
        if "mute" in command:
            media_control.mute_system(); return "Toggling mute."
        if any(k in command for k in ["pause", "resume", "stop music"]):
            media_control.play_pause(); return "Toggling play/pause."
        if "play" in command and len(command.split()) > 1:
            topic = command.replace("play", "").strip()
            browser_control.play_on_youtube(topic)
            return f"Playing {topic} on YouTube."

        # Final Fallback: Send to AI Engine
        return self.ai.chat(command)

if __name__ == "__main__":
    handler = CommandHandler()
    print(handler.handle("open notepad"))
    print(handler.handle("system info"))
