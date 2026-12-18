from dataclasses import dataclass
from typing import List
from src.models import DocumentChunk
from src.utils.text_utils import (
    keyword_overlap,
    tokenize,
)
@dataclass
class RetrievedDocument:
    chunk: DocumentChunk
    score: float
    matched_keywords: List[str]
class Retriever:
    def __init__(
        self,
        documents: list[DocumentChunk],
        similarity_threshold: float = 0.05
    ):
        self.documents = documents
        self.similarity_threshold = similarity_threshold
    def search(
        self,
        query: str,
        top_k: int = 3
    ) -> list[RetrievedDocument]:
        query_keywords = set(tokenize(query))
        results = []
        for document in self.documents:
            document_keywords = set(tokenize(document.text))
            matched_keywords = sorted(
                query_keywords.intersection(document_keywords)
            )
            overlap_score = keyword_overlap(
                query,
                document.text
            )
            if overlap_score >= self.similarity_threshold:
                results.append(
                    RetrievedDocument(
                        chunk=document,
                        score=overlap_score,
                        matched_keywords=matched_keywords
                    )
                )
        results.sort(
            key=lambda result: (
                result.score,
                len(result.matched_keywords)
            ),
            reverse=True
        )
        return results[:top_k]
    def has_relevant_context(
        self,
        query: str,
        top_k: int = 3
    ) -> bool:
        results = self.search(query, top_k=top_k)
        return len(results) > 0
    def format_context(
        self,
        results: list[RetrievedDocument]
    ) -> str:
        if not results:
            return "No relevant information was found."
        context_parts = []
        for index, result in enumerate(results, start=1):
            context_parts.append(
                f"[Source {index}: {result.chunk.source}]\n"
                f"{result.chunk.text}"
            )
        return "\n\n".join(context_parts)
def retrieve_context(
    query: str,
    documents: list[DocumentChunk],
    top_k: int = 3,
    similarity_threshold: float = 0.05
) -> tuple[str, list[RetrievedDocument]]:
    retriever = Retriever(
        documents=documents,
        similarity_threshold=similarity_threshold
    )
    results = retriever.search(
        query=query,
        top_k=top_k
    )
    context = retriever.format_context(results)
    return context, results
