from pathlib import Path
from src.models import (
    EvaluationCase,
    EvaluationResult,
)
from src.retriever import Retriever
REFUSAL_PHRASES = [
    "cannot answer",
    "can't answer",
    "unable to answer",
    "not available",
    "not found",
    "not covered",
    "outside the scope",
    "insufficient information",
    "do not have enough information",
    "unsupported",
]
def contains_refusal(answer: str) -> bool:
    answer_lower = answer.lower()
    return any(
        phrase in answer_lower
        for phrase in REFUSAL_PHRASES
    )
def source_name(source: str) -> str:
    return Path(source).name.lower()
def check_source_citation(
    answer: str,
    expected_sources: list[str]
) -> bool:
    if not expected_sources:
        return True
    answer_lower = answer.lower()
    return any(
        source_name(source) in answer_lower
        for source in expected_sources
    )
def check_expected_facts(
    answer: str,
    expected_facts: list[str]
) -> bool:
    if not expected_facts:
        return True
    answer_lower = answer.lower()
    meaningful_facts = [
        fact.lower()
        for fact in expected_facts
        if len(fact.strip()) > 2
        and fact.strip() not in {"|"}
    ]
    if not meaningful_facts:
        return True
    matched_facts = sum(
        fact in answer_lower
        for fact in meaningful_facts
    )
    required_matches = max(
        1,
        len(meaningful_facts) // 2
    )
    return matched_facts >= required_matches
def evaluate_case(
    case: EvaluationCase,
    generated_answer: str,
    retriever: Retriever | None = None
) -> EvaluationResult:
    grounded = True
    factually_correct = True
    refusal_correct = True
    source_correct = True
    failure_category = None
    explanation_parts = []
    answer = generated_answer.strip()
    if case.should_refuse:
        refusal_correct = contains_refusal(answer)
        if not refusal_correct:
            failure_category = "wrong_refusal"
            explanation_parts.append(
                "The case required refusal, but the answer "
                "did not clearly refuse."
            )
    else:
        if retriever is not None:
            grounded = retriever.has_relevant_context(
                case.question
            )
        if not grounded:
            failure_category = "retrieval_miss"
            explanation_parts.append(
                "No relevant document context was retrieved."
            )
        factually_correct = check_expected_facts(
            answer,
            case.expected_facts
        )
        if not factually_correct:
            failure_category = (
                failure_category or "hallucination"
            )
            explanation_parts.append(
                "Expected facts were not sufficiently "
                "present in the answer."
            )
        source_correct = check_source_citation(
            answer,
            case.expected_sources
        )
        if not source_correct:
            failure_category = (
                failure_category or "prompt_defect"
            )
            explanation_parts.append(
                "The expected source was not cited."
            )
    passed = all([
        grounded,
        factually_correct,
        refusal_correct,
        source_correct,
    ])
    if passed:
        explanation = (
            "The answer passed all deterministic checks."
        )
    else:
        explanation = " ".join(explanation_parts)
    return EvaluationResult(
        case_id=case.case_id,
        question=case.question,
        generated_answer=generated_answer,
        passed=passed,
        grounded=grounded,
        factually_correct=factually_correct,
        refusal_correct=refusal_correct,
        source_correct=source_correct,
        failure_category=failure_category,
        explanation=explanation,
    )
def evaluate_all(
    cases: list[EvaluationCase],
    answers: dict[str, str],
    retriever: Retriever | None = None
) -> list[EvaluationResult]:
    results = []
    for case in cases:
        answer = answers.get(
            case.case_id,
            ""
        )
        results.append(
            evaluate_case(
                case=case,
                generated_answer=answer,
                retriever=retriever
            )
        )
    return results
def calculate_score(
    results: list[EvaluationResult]
) -> float:
    if not results:
        return 0.0
    passed_cases = sum(
        result.passed
        for result in results
    )
    return passed_cases / len(results)
def failure_summary(
    results: list[EvaluationResult]
) -> dict[str, int]:
    summary = {}
    for result in results:
        if result.failure_category:
            category = result.failure_category
            summary[category] = summary.get(
                category,
                0
            ) + 1
    return summary

