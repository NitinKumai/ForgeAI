from pathlib import Path
from src.models import (
    AgentDefinition,
    GroundabilityResult,
    OutputContract,
    Requirements,
    RetrievalConfig,
)
CAPABILITY_TO_TOOL = {
    "calculation": "calculator",
    "csv_lookup": "csv_lookup",
    "weather_lookup": "public_weather",
}
def select_tools(
    requirements: Requirements
) -> list[str]:
    selected_tools = []
    for capability in requirements.required_capabilities:
        tool_name = CAPABILITY_TO_TOOL.get(capability)
        if tool_name and tool_name not in selected_tools:
            selected_tools.append(tool_name)
    return selected_tools
def build_system_prompt(
    requirements: Requirements,
    groundability: GroundabilityResult
) -> str:
    answer_topics = ", ".join(
        requirements.must_answer_topics
    )
    refusal_topics = "; ".join(
        requirements.must_refuse_topics
    )
    supported_sources = ", ".join(
        sorted({
            source
            for sources in groundability.evidence.values()
            for source in sources
        })
    )
    return f"""
You are a grounded document-based assistant.
Your purpose:
{requirements.scope}
Target audience:
{requirements.audience}
Communication style:
{requirements.tone}
Topics you are allowed to answer:
{answer_topics}
Topics and situations you must refuse:
{refusal_topics}
Rules:
1. Answer only using the retrieved document context.
2. Never invent facts, prices, dates, policies, or availability.
3. If the answer is not supported by the documents, clearly refuse.
4. Cite the source document used for the answer.
5. If multiple documents are needed, cite all relevant sources.
6. Keep answers clear, concise, and professional.
7. Explain when the available evidence is insufficient.
8. Use attached tools only for their stated purpose.
Verified knowledge sources:
{supported_sources}
""".strip()
def generate_agent_definition(
    requirements: Requirements,
    groundability: GroundabilityResult,
    documents_path: str | Path
) -> AgentDefinition:
    if not groundability.is_groundable:
        raise ValueError(
            "Cannot generate an agent because the brief "
            "is not fully groundable."
        )
    selected_tools = select_tools(requirements)
    retrieval_config = RetrievalConfig(
        chunk_size=500,
        chunk_overlap=50,
        top_k=3,
        similarity_threshold=0.05,
    )
    output_contract = OutputContract(
        answer_required=True,
        citations_required=True,
        refusal_reason_required=True,
        response_format="professional plain text",
    )
    agent_name = (
        requirements.audience.lower()
        .replace(" ", "_")
        + "_assistant"
    )
    return AgentDefinition(
        name=agent_name,
        description=requirements.scope,
        system_prompt=build_system_prompt(
            requirements,
            groundability
        ),
        knowledge_base=str(
            Path(documents_path).resolve()
        ),
        retrieval=retrieval_config,
        selected_tools=selected_tools,
        output_contract=output_contract,
        must_answer_topics=requirements.must_answer_topics,
        must_refuse_topics=requirements.must_refuse_topics,
        version="1.0",
    )
