import json
from pathlib import Path
from typing import Any
def ensure_directory(path: str | Path) -> Path:
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory
def read_text_file(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8")
def write_text_file(path: str | Path, content: str) -> None:
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content, encoding="utf-8")
def list_files(directory: str | Path, extensions: tuple[str, ...] | None = None) -> list[Path]:
    directory_path = Path(directory)
    files = [file for file in directory_path.rglob("*") if file.is_file()]
    if extensions is None:
        return sorted(files)
    normalized_extensions = {
        extension.lower() if extension.startswith(".") else f".{extension.lower()}"
        for extension in extensions
    }
    return sorted(
        file for file in files
        if file.suffix.lower() in normalized_extensions
    )
def save_json(path: str | Path, data: Any) -> None:
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )
def load_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))
