import re
from src.models import Requirements
from src.utils.text_utils import unique_keywords
def detect_audience(brief: str) -> str:
    audience_patterns = {
        "shore staff": "Shore staff",
        "employees": "Employees",
        "staff": "Staff members",
        "procurement staff": "Procurement staff",
        "procurement team": "Procurement team",
        "customers": "Customers",
        "students": "Students",
        "managers": "Managers",
        "admins": "Administrators",
        "administrators": "Administrators",
    }
    brief_lower = brief.lower()
    for phrase, audience in audience_patterns.items():
        if phrase in brief_lower:
            return audience
    return "The audience was not explicitly specified."
def detect_tone(brief: str) -> str:
    brief_lower = brief.lower()
    if "professional" in brief_lower:
        return "Professional"
    if "friendly" in brief_lower:
        return "Friendly"
    if "formal" in brief_lower:
        return "Formal"
    if "simple" in brief_lower or "easy" in brief_lower:
        return "Simple and easy to understand"
    return "Clear, concise, and professional"
def detect_scope(brief: str) -> str:
    sentences = re.split(r"(?<=[.!?])\s+", brief.strip())
    if sentences:
        return sentences[0].strip()
    return brief.strip()
def detect_topics(brief: str) -> list[str]:
    topic_patterns = {
        "leave": "Leave policy",
        "holiday": "Holiday policy",
        "working hours": "Working hours",
        "overtime": "Overtime",
        "salary": "Salary information",
        "benefits": "Employee benefits",
        "spare parts": "Spare parts",
        "parts": "Parts catalogue",
        "price": "Pricing",
        "prices": "Pricing",
        "cost": "Cost calculation",
        "inventory": "Inventory",
        "stock": "Stock availability",
        "delivery": "Delivery information",
        "supplier": "Supplier information",
        "weather": "Weather information",
"calculate": "Calculations",
"password": "Password reset",
"password reset": "Password reset",
"vpn": "VPN access",
"laptop": "Laptop support",
"hardware": "Hardware support",
"helpdesk": "IT helpdesk support",
"support ticket": "Support ticket process",
"service desk": "IT Service Desk",    }
    brief_lower = brief.lower()
    detected_topics = []
    for phrase, topic in topic_patterns.items():
        if phrase in brief_lower and topic not in detected_topics:
            detected_topics.append(topic)
    if not detected_topics:
        detected_topics.append("Topics identified from the provided documents")
    return detected_topics
def detect_capabilities(brief: str) -> list[str]:
    brief_lower = brief.lower()
    capabilities = []
    capability_patterns = {
        "document_question_answering": [
            "answer",
            "questions",
            "explain",
            "assistant",
        ],
        "source_citation": [
            "cite",
            "source",
            "document",
            "grounded",
        ],
        "calculation": [
            "calculate",
            "total",
            "sum",
            "cost",
        ],
        "csv_lookup": [
            "csv",
            "catalogue",
            "catalog",
            "lookup",
            "part",
            "inventory",
        ],
        "weather_lookup": [
            "weather",
            "temperature",
        ],
        "refusal": [
            "refuse",
            "not covered",
            "unsupported",
            "only",
        ],
    }
    for capability, phrases in capability_patterns.items():
        if any(phrase in brief_lower for phrase in phrases):
            capabilities.append(capability)
    if "document_question_answering" not in capabilities:
        capabilities.insert(
            0,
            "document_question_answering"
        )
    return capabilities
def detect_refusal_topics(brief: str) -> list[str]:
    brief_lower = brief.lower()
    refusal_topics = [
        "Questions not supported by the provided documents",
        "Requests for information outside the defined scope",
        "Requests requiring private or unavailable information",
    ]
    if "refuse" in brief_lower:
        refusal_topics.insert(
            0,
            "Topics explicitly marked for refusal by the requester"
        )
    return refusal_topics
def generate_clarification_questions(
    brief: str,
    topics: list[str],
    capabilities: list[str]
) -> list[str]:
    questions = []
    if "The audience was not explicitly specified." in brief:
        questions.append(
            "Who is the primary audience for this assistant?"
        )
    if not topics:
        questions.append(
            "Which topics must the assistant answer?"
        )
    if "source_citation" in capabilities:
        questions.append(
            "Should every answer include a document citation?"
        )
    questions.append(
        "What should the assistant do when the documents do not contain an answer?"
    )
    questions.append(
        "Are there any sensitive or restricted topics the assistant must refuse?"
    )
    return questions[:5]
def build_requirements(brief: str) -> Requirements:
    audience = detect_audience(brief)
    tone = detect_tone(brief)
    scope = detect_scope(brief)
    topics = detect_topics(brief)
    capabilities = detect_capabilities(brief)
    refusal_topics = detect_refusal_topics(brief)
    questions = generate_clarification_questions(
        brief=brief,
        topics=topics,
        capabilities=capabilities
    )
    return Requirements(
        brief=brief,
        scope=scope,
        audience=audience,
        tone=tone,
        must_answer_topics=topics,
        must_refuse_topics=refusal_topics,
        required_capabilities=capabilities,
        clarification_questions=questions,
    )
def interview(
    brief: str,
    interactive: bool = False
) -> Requirements:
    requirements = build_requirements(brief)
    if interactive:
        print("\nForgeAI Intake Interview")
        print("-" * 30)
        for question in requirements.clarification_questions:
            answer = input(f"{question}\n> ").strip()
            if answer:
                requirements.brief += (
                    f"\nRequester clarification: {answer}"
                )
    return requirements
