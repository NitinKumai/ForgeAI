from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
@dataclass
class DocumentChunk:
    source: str
    chunk_id: int
    text: str
    metadata: Dict[str, Any] = field(default_factory=dict)
@dataclass
class Requirements:
    brief: str
    scope: str
    audience: str
    tone: str
    must_answer_topics: List[str]
    must_refuse_topics: List[str]
    required_capabilities: List[str]
    clarification_questions: List[str] = field(default_factory=list)
@dataclass
class GroundabilityResult:
    is_groundable: bool
    supported_topics: List[str]
    unsupported_topics: List[str]
    evidence: Dict[str, List[str]]
    explanation: str
@dataclass
class RetrievalConfig:
    chunk_size: int = 500
    chunk_overlap: int = 50
    top_k: int = 3
    similarity_threshold: float = 0.10
@dataclass
class OutputContract:
    answer_required: bool = True
    citations_required: bool = True
    refusal_reason_required: bool = True
    response_format: str = "professional plain text"
@dataclass
class AgentDefinition:
    name: str
    description: str
    system_prompt: str
    knowledge_base: str
    retrieval: RetrievalConfig
    selected_tools: List[str]
    output_contract: OutputContract
    must_answer_topics: List[str]
    must_refuse_topics: List[str]
    version: str = "1.0"
@dataclass
class EvaluationCase:
    case_id: str
    category: str
    question: str
    expected_answer: Optional[str] = None
    expected_facts: List[str] = field(default_factory=list)
    expected_sources: List[str] = field(default_factory=list)
    should_refuse: bool = False
    difficulty: str = "medium"
@dataclass
class EvaluationResult:
    case_id: str
    question: str
    generated_answer: str
    passed: bool
    grounded: bool
    factually_correct: bool
    refusal_correct: bool
    source_correct: bool
    failure_category: Optional[str] = None
    explanation: str = ""
@dataclass
class IterationRecord:
    iteration: int
    change_type: str
    change_description: str
    reason: str
    failures_addressed: List[str]
    score_before: float
    score_after: float
@dataclass
class Scorecard:
    iteration: int
    total_cases: int
    passed_cases: int
    failed_cases: int
    score: float
    category_scores: Dict[str, float]
    failure_summary: Dict[str, int]
@dataclass
class FactoryRunResult:
    run_name: str
    requirements_path: str
    agent_definition_path: str
    eval_set_path: str
    iteration_log_path: str
    scorecard_path: str
    final_report_path: str
