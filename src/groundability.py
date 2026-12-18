from collections import defaultdict
from src.models import (
    DocumentChunk,
    GroundabilityResult,
    Requirements,
)
from src.utils.text_utils import tokenize
TOPIC_ALIASES = {
    "spare parts": {
        "spare",
        "spares",
        "part",
        "parts",
    },
    "parts catalogue": {
        "part",
        "parts",
        "catalogue",
        "catalog",
        "inventory",
    },
    "pricing": {
        "price",
        "pricing",
        "unit",
        "cost",
        "currency",
    },
    "calculations": {
        "calculate",
        "calculation",
        "calculations",
        "total",
        "sum",
        "quantity",
        "unit",
    },
    "cost calculation": {
        "calculate",
        "calculation",
        "calculations",
        "total",
        "cost",
        "price",
    },
    "leave policy": {
        "leave",
        "annual",
        "holiday",
        "days",
    },
    "working hours": {
        "working",
        "hours",
        "standard",
        "monday",
        "friday",
    },
    "overtime": {
        "overtime",
        "record",
        "manager",
    },
}
def topic_keywords(topic: str) -> set[str]:
    normalized_topic = topic.lower().strip()
    if normalized_topic in TOPIC_ALIASES:
        return TOPIC_ALIASES[normalized_topic]
    return set(tokenize(topic))
def check_groundability(
    requirements: Requirements,
    documents: list[DocumentChunk],
    minimum_matches: int = 1
) -> GroundabilityResult:
    if not documents:
        return GroundabilityResult(
            is_groundable=False,
            supported_topics=[],
            unsupported_topics=requirements.must_answer_topics,
            evidence={},
            explanation=(
                "No documents were found. The requested agent "
                "cannot be grounded."
            ),
        )
    supported_topics = []
    unsupported_topics = []
    evidence = defaultdict(list)
    for topic in requirements.must_answer_topics:
        required_keywords = topic_keywords(topic)
        topic_supported = False
        for document in documents:
            document_words = set(
                tokenize(document.text)
            )
            matched_keywords = required_keywords.intersection(
                document_words
            )
            if len(matched_keywords) >= minimum_matches:
                topic_supported = True
                evidence[topic].append(
                    document.source
                )
        if topic_supported:
            supported_topics.append(topic)
        else:
            unsupported_topics.append(topic)
    evidence = {
        topic: sorted(set(sources))
        for topic, sources in evidence.items()
    }
    is_groundable = len(unsupported_topics) == 0
    if is_groundable:
        explanation = (
            "All requested topics have supporting evidence "
            "in the provided documents."
        )
    else:
        explanation = (
            "Some requested topics do not have sufficient "
            "supporting evidence in the provided documents."
        )
    return GroundabilityResult(
        is_groundable=is_groundable,
        supported_topics=supported_topics,
        unsupported_topics=unsupported_topics,
        evidence=evidence,
        explanation=explanation,
    )
def find_unsupported_requests(
    requirements: Requirements,
    documents: list[DocumentChunk]
) -> list[str]:
    result = check_groundability(
        requirements=requirements,
        documents=documents
    )
    return result.unsupported_topics
