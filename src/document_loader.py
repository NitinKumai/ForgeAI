import csv
import json
from pathlib import Path
from src.models import DocumentChunk
SUPPORTED_EXTENSIONS = {
    ".txt",
    ".md",
    ".csv",
    ".json",
    ".pdf",
}
def read_text_document(file_path: Path) -> str:
    return file_path.read_text(
        encoding="utf-8-sig",
        errors="ignore"
    )
def read_csv_document(file_path: Path) -> str:
    rows = []
    with file_path.open(
        "r",
        encoding="utf-8-sig",
        errors="ignore",
        newline=""
    ) as file:
        reader = csv.DictReader(file)
        for row in reader:
            row_text = " | ".join(
                f"{key}: {value}"
                for key, value in row.items()
                if value is not None
            )
            rows.append(row_text)
    return "\n".join(rows)
def read_json_document(file_path: Path) -> str:
    data = json.loads(
        file_path.read_text(
            encoding="utf-8-sig",
            errors="ignore"
        )
    )
    return json.dumps(
        data,
        indent=2,
        ensure_ascii=False
    )
def read_pdf_document(file_path: Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as error:
        raise RuntimeError(
            "PDF support requires pypdf. Run: pip install pypdf"
        ) from error
    reader = PdfReader(str(file_path))
    pages = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        pages.append(page_text)
    return "\n".join(pages)
def read_document(file_path: Path) -> str:
    extension = file_path.suffix.lower()
    if extension in {".txt", ".md"}:
        return read_text_document(file_path)
    if extension == ".csv":
        return read_csv_document(file_path)
    if extension == ".json":
        return read_json_document(file_path)
    if extension == ".pdf":
        return read_pdf_document(file_path)
    raise ValueError(
        f"Unsupported document type: {file_path.suffix}"
    )
def split_text(
    text: str,
    chunk_size: int = 500,
    chunk_overlap: int = 50
) -> list[str]:
    text = text.strip()
    if not text:
        return []
    if chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be smaller than chunk_size"
        )
    chunks = []
    start = 0
    text_length = len(text)
    step = chunk_size - chunk_overlap
    while start < text_length:
        end = min(start + chunk_size, text_length)
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= text_length:
            break
        start += step
    return chunks
def load_documents(
    directory: str | Path,
    chunk_size: int = 500,
    chunk_overlap: int = 50
) -> list[DocumentChunk]:
    directory_path = Path(directory)
    if not directory_path.exists():
        raise FileNotFoundError(
            f"Document directory does not exist: {directory_path}"
        )
    if not directory_path.is_dir():
        raise NotADirectoryError(
            f"Expected a directory: {directory_path}"
        )
    all_chunks = []
    document_files = sorted(
        file_path
        for file_path in directory_path.rglob("*")
        if file_path.is_file()
        and file_path.suffix.lower() in SUPPORTED_EXTENSIONS
    )
    for file_path in document_files:
        try:
            document_text = read_document(file_path)
        except Exception as error:
            print(
                f"Warning: Could not read {file_path.name}: {error}"
            )
            continue
        text_chunks = split_text(
            document_text,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )
        for chunk_id, chunk_text in enumerate(text_chunks):
            all_chunks.append(
                DocumentChunk(
                    source=str(file_path),
                    chunk_id=chunk_id,
                    text=chunk_text,
                    metadata={
                        "file_name": file_path.name,
                        "file_type": file_path.suffix.lower(),
                        "character_count": len(chunk_text),
                    }
                )
            )
    return all_chunks
def summarize_documents(
    chunks: list[DocumentChunk]
) -> dict:
    sources = sorted(
        {chunk.source for chunk in chunks}
    )
    return {
        "total_chunks": len(chunks),
        "total_sources": len(sources),
        "sources": sources,
        "characters": sum(
            len(chunk.text)
            for chunk in chunks
        ),
    }

