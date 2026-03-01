# PC Automation Control System

A modular Python-based desktop application for controlling your Windows PC using voice and manual commands.

## Features
- **Application Control**: Open Excel, Word, Notepad, etc.
- **Media Control**: Volume up/down, mute, play/pause.
- **Browser Control**: Search Google, play YouTube, open WhatsApp Web.
- **System Control**: Shutdown, restart, lock, take screenshots.
- **AI-Powered Fallback**: Integrated with local Ollama (`llama3.1`) for intelligent conversation.
- **Hotkeys**: Global shortcuts for common actions.
- **Voice Engine**: Offline TTS and Google-based STT.

## Installation & Running
1. Ensure you have **Python 3.11+** installed.
2. Run `setup.bat` in the project root. This will:
   - Create a virtual environment (`venv`).
   - Install all required libraries from `requirements.txt`.
   - Launch the application.

## Configuration
Edit `config.json` to customize:
- `app_paths`: Paths to your local executables.
- `hotkeys`: Key combinations for shortcuts.
- `settings`: TTS rate and volume.

## Project Structure
- `main.py`: Entry point.
- `gui.py`: User Interface.
- `voice_engine.py`: Speech processing.
- `command_handler.py`: Logic routing.
- `system_control.py`, `media_control.py`, `app_launcher.py`, `browser_control.py`: Specific control functions.
- `hotkeys.py`: Keyboard listener.
