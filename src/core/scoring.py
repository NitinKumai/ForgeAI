from collections import defaultdict
from src.judge import calculate_score, failure_summary
from src.models import (
    EvaluationResult,
    Scorecard,
)
def calculate_category_scores(
    results: list[EvaluationResult]
) -> dict[str, float]:
    category_results = defaultdict(list)
    for result in results:
        category = getattr(
            result,
            "category",
            "general"
        )
        category_results[category].append(
            result
        )
    category_scores = {}
    for category, category_items in category_results.items():
        passed = sum(
            item.passed
            for item in category_items
        )
        category_scores[category] = round(
            passed / len(category_items),
            3
        )
    return category_scores
def create_scorecard(
    results: list[EvaluationResult],
    iteration: int = 0
) -> Scorecard:
    total_cases = len(results)
    passed_cases = sum(
        result.passed
        for result in results
    )
    failed_cases = total_cases - passed_cases
    score = calculate_score(results)
    return Scorecard(
        iteration=iteration,
        total_cases=total_cases,
        passed_cases=passed_cases,
        failed_cases=failed_cases,
        score=round(score, 3),
        category_scores=calculate_category_scores(
            results
        ),
        failure_summary=failure_summary(
            results
        ),
    )
def compare_scorecards(
    before: Scorecard,
    after: Scorecard
) -> dict:
    return {
        "score_before": before.score,
        "score_after": after.score,
        "improvement": round(
            after.score - before.score,
            3
        ),
        "passed_before": before.passed_cases,
        "passed_after": after.passed_cases,
        "failed_before": before.failed_cases,
        "failed_after": after.failed_cases,
    }
