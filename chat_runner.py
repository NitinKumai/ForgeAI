import argparse
import json
from pathlib import Path

from src.core.llm_client import answer_question
from src.document_loader import load_documents
from src.models import (
    AgentDefinition,
    OutputContract,
    RetrievalConfig,
)


def load_agent_definition(path):
    data = json.loads(
        Path(path).read_text(encoding="utf-8")
    )

    retrieval_data = data.get("retrieval", {})
    contract_data = data.get("output_contract", {})

    retrieval = RetrievalConfig(
        chunk_size=retrieval_data.get("chunk_size", 500),
        chunk_overlap=retrieval_data.get("chunk_overlap", 50),
        top_k=retrieval_data.get("top_k", 3),
        similarity_threshold=retrieval_data.get(
            "similarity_threshold",
            0.05
        ),
    )

    output_contract = OutputContract(
        answer_required=contract_data.get(
            "answer_required",
            True
        ),
        citations_required=contract_data.get(
            "citations_required",
            True
        ),
        refusal_reason_required=contract_data.get(
            "refusal_reason_required",
            True
        ),
        response_format=contract_data.get(
            "response_format",
            "professional plain text"
        ),
    )

    return AgentDefinition(
        name=data["name"],
        description=data["description"],
        system_prompt=data["system_prompt"],
        knowledge_base=data["knowledge_base"],
        retrieval=retrieval,
        selected_tools=data.get("selected_tools", []),
        output_contract=output_contract,
        must_answer_topics=data.get(
            "must_answer_topics",
            []
        ),
        must_refuse_topics=data.get(
            "must_refuse_topics",
            []
        ),
        version=data.get("version", "1.0"),
    )


def main():
    parser = argparse.ArgumentParser(
        description="Chat with a generated ForgeAI agent."
    )

    parser.add_argument(
        "--agent",
        required=True,
        help="Path to the generated agent definition."
    )

    args = parser.parse_args()

    agent = load_agent_definition(args.agent)

    documents = load_documents(
        agent.knowledge_base,
        chunk_size=agent.retrieval.chunk_size,
        chunk_overlap=agent.retrieval.chunk_overlap,
    )

    print()
    print("ForgeAI Agent Ready")
    print(f"Agent: {agent.name}")
    print(
        "Tools: "
        + (
            ", ".join(agent.selected_tools)
            if agent.selected_tools
            else "None"
        )
    )
    print("Type 'exit' or 'quit' to stop.")
    print()

    while True:
        try:
            question = input("You: ").strip()
        except KeyboardInterrupt:
            print("\nSession ended.")
            break

        if question.lower() in {"exit", "quit"}:
            print("Session ended.")
            break

        if not question:
            continue

        answer = answer_question(
            question=question,
            agent=agent,
            documents=documents,
        )

        print()
        print(f"Agent: {answer}")
        print()


if __name__ == "__main__":
    main()