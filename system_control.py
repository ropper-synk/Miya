import os
import subprocess
import platform
import psutil
import pyautogui
from datetime import datetime

def shutdown():
    """Shuts down the PC."""
    if platform.system() == "Windows":
        os.system("shutdown /s /t 1")
    else:
        print("Shutdown is only supported on Windows.")

def restart():
    """Restarts the PC."""
    if platform.system() == "Windows":
        os.system("shutdown /r /t 1")
    else:
        print("Restart is only supported on Windows.")

def lock_pc():
    """Locks the PC screen."""
    if platform.system() == "Windows":
        import ctypes
        ctypes.windll.user32.LockWorkStation()
    else:
        print("Lock is only supported on Windows.")

def sleep_pc():
    """Puts the PC to sleep."""
    if platform.system() == "Windows":
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
    else:
        print("Sleep is only supported on Windows.")

def take_screenshot():
    """Takes a screenshot and saves it to the current directory."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"screenshot_{timestamp}.png"
    screenshot = pyautogui.screenshot()
    screenshot.save(filename)
    return filename

def get_system_info():
    """Returns a string containing CPU and RAM usage."""
    cpu_usage = psutil.cpu_percent(interval=1)
    ram_info = psutil.virtual_memory()
    ram_usage = ram_info.percent
    
    info = (
        f"System Information:\n"
        f"OS: {platform.system()} {platform.release()}\n"
        f"Processor: {platform.processor()}\n"
        f"CPU Usage: {cpu_usage}%\n"
        f"RAM Usage: {ram_usage}% ({ram_info.used // (1024**2)}MB / {ram_info.total // (1024**2)}MB)"
    )
    return info

if __name__ == "__main__":
    # Test system info
    print(get_system_info())
