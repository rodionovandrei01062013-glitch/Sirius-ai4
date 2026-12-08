import requests

def ask(prompt, config):
    provider = config.get("provider", "ollama").lower()
    if provider == "cloud":
        headers = {"Content-Type": "application/json"}
        key = config.get("api_key", "")
        if key:
            headers["Authorization"] = f"Bearer {key}"
        payload = {
            "model": config.get("cloud_model", "gpt-4o-mini"),
            "messages": [{"role": "user", "content": prompt}]
        }
        response = requests.post(config["cloud_url"], headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]

    payload = {
        "model": config.get("ollama_model", "llama3.2"),
        "messages": [{"role": "user", "content": prompt}],
        "stream": False
    }
    response = requests.post(config["ollama_url"], json=payload, timeout=120)
    response.raise_for_status()
    return response.json().get("message", {}).get("content", "Модель не вернула ответ.")
