from pathlib import Path
from src.agent_generator import generate_agent_definition
from src.document_loader import load_documents
from src.eval_generator import generate_evaluation_set
from src.groundability import check_groundability
from src.intake import build_requirements
def test_agent_and_evaluation_generation():
    brief = Path(
        "data/demo_hr/brief.txt"
    ).read_text(
        encoding="utf-8-sig"
    )
    requirements = build_requirements(brief)
    documents = load_documents(
        "data/demo_hr/documents"
    )
    groundability = check_groundability(
        requirements,
        documents
    )
    agent = generate_agent_definition(
        requirements,
        groundability,
        "data/demo_hr/documents"
    )
    evaluations = generate_evaluation_set(
        documents,
        minimum_cases=20
    )
    assert agent.name
    assert len(evaluations) >= 20
