import json
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any
def to_serializable(data: Any) -> Any:
    if is_dataclass(data):
        return asdict(data)
    if isinstance(data, Path):
        return str(data)
    if isinstance(data, list):
        return [to_serializable(item) for item in data]
    if isinstance(data, dict):
        return {
            key: to_serializable(value)
            for key, value in data.items()
        }
    return data
def save_json(path: str | Path, data: Any) -> None:
    serializable_data = to_serializable(data)
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(
        json.dumps(
            serializable_data,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )
def load_json(path: str | Path) -> Any:
    return json.loads(
        Path(path).read_text(encoding="utf-8")
    )
def pretty_json(data: Any) -> str:
    return json.dumps(
        to_serializable(data),
        indent=2,
        ensure_ascii=False
    )
