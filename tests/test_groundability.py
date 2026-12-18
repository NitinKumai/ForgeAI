from pathlib import Path
from src.document_loader import load_documents
from src.groundability import check_groundability
from src.intake import build_requirements
def test_procurement_brief_is_groundable():
    brief = Path(
        "data/demo_procurement/brief.txt"
    ).read_text(
        encoding="utf-8-sig"
    )
    requirements = build_requirements(brief)
    documents = load_documents(
        "data/demo_procurement/documents"
    )
    result = check_groundability(
        requirements,
        documents
    )
    assert result.is_groundable is True
    assert len(result.unsupported_topics) == 0
