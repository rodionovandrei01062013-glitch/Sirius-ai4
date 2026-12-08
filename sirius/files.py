from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = ROOT / "workspace"

def _safe_path(name):
    WORKSPACE.mkdir(exist_ok=True)
    target = (WORKSPACE / name).resolve()
    if target != WORKSPACE.resolve() and WORKSPACE.resolve() not in target.parents:
        raise ValueError("Разрешены только файлы внутри workspace.")
    return target

def read_text(name):
    path = _safe_path(name)
    return path.read_text(encoding="utf-8")

def write_text(name, content):
    path = _safe_path(name)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        backup = path.with_suffix(path.suffix + ".bak")
        backup.write_bytes(path.read_bytes())
    path.write_text(content, encoding="utf-8")
    return f"Сохранено: {path.name}"
