import requests

def search_github(query):
    response = requests.get(
        "https://api.github.com/search/repositories",
        params={"q": query, "per_page": 5, "sort": "stars"},
        headers={"Accept": "application/vnd.github+json"},
        timeout=20
    )
    response.raise_for_status()
    items = response.json().get("items", [])
    if not items:
        return "Ничего не найдено."
    lines = []
    for item in items:
        lines.append(f'{item["full_name"]} — ⭐ {item.get("stargazers_count", 0)}\n{item.get("html_url", "")}\n{item.get("description") or "Без описания"}')
    return "\n\n".join(lines)

def read_github_readme(owner, repo):
    url = f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/README.md"
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return response.text[:12000]
