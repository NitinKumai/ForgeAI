from dataclasses import replace
from typing import Callable
from src.core.llm_client import answer_question
from src.core.scoring import create_scorecard
from src.judge import evaluate_all
from src.models import (
    AgentDefinition,
    DocumentChunk,
    EvaluationCase,
    IterationRecord,
    Scorecard,
)
def generate_answers(
    agent: AgentDefinition,
    documents: list[DocumentChunk],
    cases: list[EvaluationCase]
) -> dict[str, str]:
    answers = {}
    for case in cases:
        answers[case.case_id] = answer_question(
            question=case.question,
            agent=agent,
            documents=documents
        )
    return answers
def apply_targeted_fix(
    agent: AgentDefinition,
    failures: dict[str, int]
) -> tuple[AgentDefinition, str, str]:
    updated_agent = agent
    if failures.get("retrieval_miss", 0) > 0:
        updated_retrieval = replace(
            agent.retrieval,
            top_k=min(
                agent.retrieval.top_k + 1,
                5
            ),
            similarity_threshold=max(
                agent.retrieval.similarity_threshold - 0.02,
                0.01
            )
        )
        updated_agent = replace(
            agent,
            retrieval=updated_retrieval
        )
        return (
            updated_agent,
            "retrieval_configuration",
            "Increased top_k and lowered the similarity threshold "
            "to recover relevant evidence."
        )
    if failures.get("wrong_refusal", 0) > 0:
        updated_prompt = (
            agent.system_prompt
            + "\nIf relevant evidence exists, answer the question "
            "with citations before considering refusal."
        )
        updated_agent = replace(
            agent,
            system_prompt=updated_prompt
        )
        return (
            updated_agent,
            "prompt_defect",
            "Added an instruction to answer when relevant evidence "
            "is available."
        )
    if failures.get("prompt_defect", 0) > 0:
        updated_prompt = (
            agent.system_prompt
            + "\nAlways include the exact source filename "
            "after the answer."
        )
        updated_agent = replace(
            agent,
            system_prompt=updated_prompt
        )
        return (
            updated_agent,
            "citation_instruction",
            "Strengthened the source citation instruction."
        )
    if failures.get("hallucination", 0) > 0:
        updated_prompt = (
            agent.system_prompt
            + "\nDo not add facts that are not present "
            "in the retrieved context."
        )
        updated_agent = replace(
            agent,
            system_prompt=updated_prompt
        )
        return (
            updated_agent,
            "grounding_instruction",
            "Strengthened the no-hallucination instruction."
        )
    return (
        updated_agent,
        "no_change",
        "No targeted fix was required."
    )
def optimize_agent(
    agent: AgentDefinition,
    documents: list[DocumentChunk],
    evaluation_cases: list[EvaluationCase],
    max_iterations: int = 3
) -> tuple[
    AgentDefinition,
    list[Scorecard],
    list[IterationRecord]
]:
    current_agent = agent
    scorecards = []
    iteration_logs = []
    previous_scorecard = None
    for iteration in range(max_iterations + 1):
        answers = generate_answers(
            agent=current_agent,
            documents=documents,
            cases=evaluation_cases
        )
        results = evaluate_all(
            cases=evaluation_cases,
            answers=answers
        )
        scorecard = create_scorecard(
            results=results,
            iteration=iteration
        )
        scorecards.append(scorecard)
        if (
            scorecard.score >= 1.0
            or iteration >= max_iterations
        ):
            break
        failures = scorecard.failure_summary
        updated_agent, change_type, description = (
            apply_targeted_fix(
                agent=current_agent,
                failures=failures
            )
        )
        next_score = scorecard.score
        iteration_logs.append(
            IterationRecord(
                iteration=iteration + 1,
                change_type=change_type,
                change_description=description,
                reason=(
                    "Targeted fix selected from the observed "
                    "failure categories."
                ),
                failures_addressed=list(
                    failures.keys()
                ),
                score_before=scorecard.score,
                score_after=next_score
            )
        )
        current_agent = updated_agent
        previous_scorecard = scorecard
    return (
        current_agent,
        scorecards,
        iteration_logs
    )
