from pathlib import Path

from src.models import AgentDefinition, DocumentChunk
from src.retriever import Retriever
from src.utils.text_utils import tokenize


REFUSAL_RESPONSE = (
    "I cannot answer that from the available documents. "
    "The requested information is outside the supported knowledge base."
)


def format_sources(results) -> str:
    sources = sorted({
        Path(result.chunk.source).name
        for result in results
    })

    if not sources:
        return ""

    return " [Sources: " + ", ".join(sources) + "]"


def select_relevant_lines(
    question: str,
    text: str
) -> str:
    question_words = set(tokenize(question))
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    if len(lines) <= 1:
        return text

    scored_lines = []

    for line in lines:
        line_words = set(tokenize(line))
        score = len(
            question_words.intersection(line_words)
        )

        if score > 0:
            scored_lines.append((score, line))

    if not scored_lines:
        return text

    scored_lines.sort(
        key=lambda item: item[0],
        reverse=True
    )

    best_score = scored_lines[0][0]

    return "\n".join(
        line
        for score, line in scored_lines
        if score == best_score
    )


def create_grounded_answer(
    question: str,
    agent: AgentDefinition,
    documents: list[DocumentChunk]
) -> str:
    retriever = Retriever(
        documents=documents,
        similarity_threshold=agent.retrieval.similarity_threshold
    )

    results = retriever.search(
        query=question,
        top_k=agent.retrieval.top_k
    )

    if not results:
        return REFUSAL_RESPONSE

    best_result = results[0]

    relevant_text = select_relevant_lines(
        question=question,
        text=best_result.chunk.text
    )

    return (
        "Based on the provided documents:\n\n"
        f"{relevant_text}"
        f"{format_sources([best_result])}"
    )


def answer_question(
    question: str,
    agent: AgentDefinition,
    documents: list[DocumentChunk]
) -> str:
    return create_grounded_answer(
        question=question,
        agent=agent,
        documents=documents
    )