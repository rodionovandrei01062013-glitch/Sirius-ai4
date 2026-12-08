import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "config.json"

DEFAULTS = {
    "provider": "ollama",
    "ollama_url": "http://localhost:11434/api/chat",
    "ollama_model": "llama3.2",
    "cloud_url": "https://api.openai.com/v1/chat/completions",
    "cloud_model": "gpt-4o-mini",
    "api_key": "",
    "language": "ru"
}

def load_config():
    if CONFIG_PATH.exists():
        try:
            data = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            return {**DEFAULTS, **data}
        except (OSError, json.JSONDecodeError):
            pass
    return DEFAULTS.copy()
