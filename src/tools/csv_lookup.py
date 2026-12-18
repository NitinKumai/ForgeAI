import csv
from pathlib import Path
def lookup_csv(
    file_path: str,
    search_column: str,
    search_value: str
) -> list[dict]:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )
    matches = []
    with path.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            return []
        for row in reader:
            value = row.get(search_column, "")
            if str(value).lower() == str(search_value).lower():
                matches.append(dict(row))
    return matches
def search_csv(
    file_path: str,
    search_text: str
) -> list[dict]:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )
    matches = []
    search_text = search_text.lower()
    with path.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        reader = csv.DictReader(file)
        for row in reader:
            row_text = " ".join(
                str(value)
                for value in row.values()
            ).lower()
            if search_text in row_text:
                matches.append(dict(row))
    return matches
