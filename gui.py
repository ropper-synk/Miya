import tkinter as tk
from tkinter import messagebox
import threading
import time
from datetime import datetime
from command_handler import CommandHandler
from voice_engine import VoiceEngine
import hotkeys

# Note: Using standard tkinter for maximum compatibility as per request, 
# but styled to look modern.
class PCControlGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Antigravity PC Control")
        self.root.geometry("800x600")
        self.root.configure(bg="#1e1e1e") # Dark theme

        self.ve = VoiceEngine()
        self.handler = CommandHandler(self.ve)
        
        self.is_listening = False
        self._setup_ui()
        
        # Start hotkeys
        hotkeys.start_hotkey_listener(self.log)
        
        self.log("System initialized and ready.")

    def _setup_ui(self):
        # Header
        self.header = tk.Frame(self.root, bg="#2d2d2d", height=80)
        self.header.pack(fill="x", side="top")
        
        self.title_label = tk.Label(
            self.header, text="PC Automation Control", 
            fg="white", bg="#2d2d2d", font=("Segoe UI", 20, "bold")
        )
        self.title_label.pack(pady=20)

        # Status Indicator
        self.status_frame = tk.Frame(self.root, bg="#1e1e1e")
        self.status_frame.pack(fill="x", pady=10)
        
        self.status_label = tk.Label(
            self.status_frame, text="Status: Idle", 
            fg="#aaaaaa", bg="#1e1e1e", font=("Segoe UI", 12)
        )
        self.status_label.pack()

        # Console Output
        self.console_frame = tk.Frame(self.root, bg="#1e1e1e")
        self.console_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        self.console = tk.Text(
            self.console_frame, bg="#000000", fg="#00ff00", 
            font=("Consolas", 10), state="disabled", insertbackground="white"
        )
        self.console.pack(fill="both", expand=True)

        # Input Area
        self.input_frame = tk.Frame(self.root, bg="#1e1e1e")
        self.input_frame.pack(fill="x", side="bottom", padx=20, pady=20)
        
        self.cmd_input = tk.Entry(
            self.input_frame, bg="#333333", fg="white", 
            insertbackground="white", font=("Segoe UI", 12), borderwidth=0
        )
        self.cmd_input.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 10))
        self.cmd_input.bind("<Return>", lambda e: self.process_text_command())

        self.send_btn = tk.Button(
            self.input_frame, text="Send", command=self.process_text_command,
            bg="#007acc", fg="white", font=("Segoe UI", 10, "bold"), 
            padx=20, borderwidth=0, cursor="hand2"
        )
        self.send_btn.pack(side="left")

        # Voice Buttons
        self.voice_frame = tk.Frame(self.root, bg="#1e1e1e")
        self.voice_frame.pack(fill="x", side="bottom", padx=20)

        self.listen_btn = tk.Button(
            self.voice_frame, text="Start Listening", command=self.start_voice_thread,
            bg="#28a745", fg="white", font=("Segoe UI", 10, "bold"),
            padx=20, pady=10, borderwidth=0, cursor="hand2"
        )
        self.listen_btn.pack(side="left", expand=True, fill="x", padx=(0, 5))

        self.stop_btn = tk.Button(
            self.voice_frame, text="Stop Listening", command=self.stop_listening,
            bg="#dc3545", fg="white", font=("Segoe UI", 10, "bold"),
            padx=20, pady=10, borderwidth=0, cursor="hand2"
        )
        self.stop_btn.pack(side="left", expand=True, fill="x", padx=(5, 0))

    def log(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.console.configure(state="normal")
        self.console.insert("end", f"[{timestamp}] {message}\n")
        self.console.see("end")
        self.console.configure(state="disabled")

    def set_status(self, status, color="#aaaaaa"):
        self.status_label.config(text=f"Status: {status}", fg=color)

    def process_text_command(self):
        command = self.cmd_input.get()
        if not command:
            return
        
        self.log(f"Manual Command: {command}")
        self.cmd_input.delete(0, "end")
        
        response = self.handler.handle(command)
        self.log(f"System: {response}")
        self.ve.speak(response)

        if "shutting down" in response.lower():
            if messagebox.askyesno("Confirm Shutdown", "Are you sure you want to shut down?"):
                import system_control
                system_control.shutdown()

    def start_voice_thread(self):
        if self.is_listening:
            return
        self.is_listening = True
        self.listen_btn.config(state="disabled")
        self.set_status("Listening...", "#28a745")
        
        threading.Thread(target=self.voice_loop, daemon=True).start()

    def voice_loop(self):
        while self.is_listening:
            query = self.ve.listen()
            if query == "error":
                self.log("Voice Recognition Error.")
                break
            if query:
                self.log(f"Voice Command: {query}")
                response = self.handler.handle(query)
                self.log(f"System: {response}")
                self.ve.speak(response)
                
                if "shutting down" in response.lower():
                     self.root.after(0, lambda: self.confirm_shutdown())
            
            # Brief sleep to avoid hammer the CPU if recognition returns instantly
            time.sleep(0.1)

    def confirm_shutdown(self):
        if messagebox.askyesno("Confirm Shutdown", "Are you sure you want to shut down?"):
            import system_control
            system_control.shutdown()

    def stop_listening(self):
        self.is_listening = False
        self.listen_btn.config(state="normal")
        self.set_status("Idle", "#aaaaaa")
        self.log("Stopped listening.")

if __name__ == "__main__":
    root = tk.Tk()
    app = PCControlGUI(root)
    root.mainloop()
