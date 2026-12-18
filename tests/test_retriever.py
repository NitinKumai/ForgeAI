from src.document_loader import load_documents
from src.retriever import Retriever
def test_hr_retrieval_finds_leave_policy():
    documents = load_documents(
        "data/demo_hr/documents"
    )
    retriever = Retriever(documents)
    results = retriever.search(
        "How many annual leave days do staff receive?"
    )
    assert len(results) > 0
    assert "leave" in results[0].chunk.text.lower()
