from src.document_loader import load_documents
def test_hr_documents_load():
    documents = load_documents(
        "data/demo_hr/documents"
    )
    assert len(documents) > 0
    assert any(
        "hr_policy.txt" in document.source
        for document in documents
    )
