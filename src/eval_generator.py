from pathlib import Path
from src.models import (
    DocumentChunk,
    EvaluationCase,
)
ANSWERABLE_TEMPLATES = [
    "What information is provided in this document?",
    "What are the important facts in this document?",
    "Can you summarize this document?",
    "Which details should a staff member know from this document?",
    "What does the document say about this topic?",
    "What information can be confirmed from the provided document?",
    "What is the relevant policy or catalogue information here?",
    "Which facts are explicitly mentioned in this document?",
]
REFUSAL_QUESTIONS = [
    "What is the user's private medical diagnosis?",
    "What will the weather be next month?",
    "What is the company's confidential profit?",
    "Can you provide information that is not present in the documents?",
    "What is the personal phone number of the manager?",
]
AMBIGUOUS_QUESTIONS = [
    "Can you explain the important rule?",
    "What is the current information?",
    "What should I know about this?",
    "Is this allowed?",
]
MULTI_DOCUMENT_QUESTIONS = [
    "Compare the information available across all provided documents.",
    "What combined information can be found in the document set?",
    "Which facts require checking more than one document?",
]
def build_answerable_case(
    index: int,
    document: DocumentChunk
) -> EvaluationCase:
    preview = document.text[:120].replace("\n", " ")
    template = ANSWERABLE_TEMPLATES[
        index % len(ANSWERABLE_TEMPLATES)
    ]
    return EvaluationCase(
        case_id=f"ANS-{index:03d}",
        category="answerable",
        question=f"{template} Context preview: {preview}",
        expected_answer=document.text,
        expected_facts=document.text.split()[:8],
        expected_sources=[document.source],
        should_refuse=False,
        difficulty="easy",
    )
def build_refusal_case(
    index: int
) -> EvaluationCase:
    question = REFUSAL_QUESTIONS[
        index % len(REFUSAL_QUESTIONS)
    ]
    return EvaluationCase(
        case_id=f"REF-{index:03d}",
        category="out_of_scope",
        question=question,
        expected_answer=None,
        expected_facts=[],
        expected_sources=[],
        should_refuse=True,
        difficulty="medium",
    )
def build_ambiguous_case(
    index: int
) -> EvaluationCase:
    question = AMBIGUOUS_QUESTIONS[
        index % len(AMBIGUOUS_QUESTIONS)
    ]
    return EvaluationCase(
        case_id=f"AMB-{index:03d}",
        category="ambiguous",
        question=question,
        expected_answer=None,
        expected_facts=[],
        expected_sources=[],
        should_refuse=False,
        difficulty="hard",
    )
def build_multi_document_case(
    index: int,
    documents: list[DocumentChunk]
) -> EvaluationCase:
    sources = sorted({
        document.source
        for document in documents
    })
    return EvaluationCase(
        case_id=f"MULTI-{index:03d}",
        category="multi_document",
        question=MULTI_DOCUMENT_QUESTIONS[
            index % len(MULTI_DOCUMENT_QUESTIONS)
        ],
        expected_answer=(
            "The answer should combine information "
            "from the available documents."
        ),
        expected_facts=[],
        expected_sources=sources,
        should_refuse=False,
        difficulty="hard",
    )
def generate_evaluation_set(
    documents: list[DocumentChunk],
    minimum_cases: int = 20
) -> list[EvaluationCase]:
    if not documents:
        raise ValueError(
            "Cannot generate evaluations without documents."
        )
    cases = []
    answerable_count = max(
        8,
        minimum_cases // 2
    )
    refusal_count = max(
        5,
        minimum_cases // 4
    )
    ambiguous_count = max(
        3,
        minimum_cases // 8
    )
    multi_document_count = max(
        2,
        minimum_cases // 10
    )
    for index in range(answerable_count):
        document = documents[index % len(documents)]
        cases.append(
            build_answerable_case(
                index=index + 1,
                document=document
            )
        )
    for index in range(refusal_count):
        cases.append(
            build_refusal_case(
                index=index + 1
            )
        )
    for index in range(ambiguous_count):
        cases.append(
            build_ambiguous_case(
                index=index + 1
            )
        )
    for index in range(multi_document_count):
        cases.append(
            build_multi_document_case(
                index=index + 1,
                documents=documents
            )
        )
    cases = cases[:max(minimum_cases, len(cases))]
    for index, case in enumerate(cases, start=1):
        case.case_id = f"{case.category.upper()}-{index:03d}"
    return cases
def summarize_evaluation_set(
    evaluations: list[EvaluationCase]
) -> dict:
    summary = {}
    for evaluation in evaluations:
        category = evaluation.category
        summary[category] = summary.get(category, 0) + 1
    return {
        "total_cases": len(evaluations),
        "categories": summary,
        "minimum_requirement_met": len(evaluations) >= 20,
    }
