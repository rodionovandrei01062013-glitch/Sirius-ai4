# Sirius — starter project

Sirius is a small Windows desktop assistant starter. It supports a local Ollama endpoint or an OpenAI-compatible cloud endpoint, public GitHub repository search, and safe text-file operations limited to `workspace/`.

## Requirements
- Windows 10/11
- Python 3.10+
- For local AI: install Ollama and download a model separately.
- For cloud AI: use an API endpoint and key that you are authorized to use.

## Setup
1. Install Python and enable **Add Python to PATH**.
2. Run `install.bat`.
3. Copy `config.example.json` to `config.json` and edit the settings.
4. Run `run.bat`.

The app greets you with: `Привет! Я Sirius. Начинаю работу`.

## Build EXE
Run `build_exe.bat` after setup. The executable is placed in `dist/`.

## Safety
Sirius does not run arbitrary shell commands, does not delete files, and does not modify files outside `workspace/`. Confirm any file overwrite. Do not paste API keys into GitHub. `config.json` is ignored by Git.

## Android
`android/` is a minimal Android Studio starter screen, not a finished AI client. Build an APK using Android Studio on a computer with the Android SDK installed.
