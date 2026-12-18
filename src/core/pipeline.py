from pathlib import Path
from src.agent_generator import generate_agent_definition
from src.document_loader import load_documents, summarize_documents
from src.eval_generator import (
    generate_evaluation_set,
    summarize_evaluation_set,
)
from src.groundability import check_groundability
from src.intake import build_requirements
from src.models import FactoryRunResult
from src.optimizer import optimize_agent
from src.utils.json_utils import save_json
class ForgeAIPipeline:
    def __init__(
        self,
        brief_path: str | Path,
        documents_path: str | Path,
        output_path: str | Path,
        run_name: str
    ):
        self.brief_path = Path(brief_path)
        self.documents_path = Path(documents_path)
        self.output_path = Path(output_path)
        self.run_name = run_name
        self.run_directory = (
            self.output_path / self.run_name
        )
        self.run_directory.mkdir(
            parents=True,
            exist_ok=True
        )
    def run(self) -> FactoryRunResult:
        brief = self.brief_path.read_text(
            encoding="utf-8-sig"
        )
        documents = load_documents(
            directory=self.documents_path,
            chunk_size=500,
            chunk_overlap=50
        )
        requirements = build_requirements(
            brief=brief
        )
        groundability = check_groundability(
            requirements=requirements,
            documents=documents
        )
        save_json(
            self.run_directory / "requirements.json",
            requirements
        )
        save_json(
            self.run_directory / "groundability.json",
            groundability
        )
        save_json(
            self.run_directory / "document_summary.json",
            summarize_documents(documents)
        )
        if not groundability.is_groundable:
            raise ValueError(
                "The brief is not groundable. "
                "Check groundability.json for details."
            )
        agent = generate_agent_definition(
            requirements=requirements,
            groundability=groundability,
            documents_path=self.documents_path
        )
        save_json(
            self.run_directory / "agent_definition.json",
            agent
        )
        evaluation_cases = generate_evaluation_set(
            documents=documents,
            minimum_cases=20
        )
        save_json(
            self.run_directory / "eval_set.json",
            evaluation_cases
        )
        save_json(
            self.run_directory / "eval_summary.json",
            summarize_evaluation_set(evaluation_cases)
        )
        (
            optimized_agent,
            scorecards,
            iteration_logs
        ) = optimize_agent(
            agent=agent,
            documents=documents,
            evaluation_cases=evaluation_cases,
            max_iterations=3
        )
        save_json(
            self.run_directory / "agent_definition_final.json",
            optimized_agent
        )
        save_json(
            self.run_directory / "scorecard.json",
            scorecards
        )
        save_json(
            self.run_directory / "iteration_log.json",
            iteration_logs
        )
        final_score = (
            scorecards[-1].score
            if scorecards
            else 0.0
        )
        report = self.create_report(
            groundability=groundability,
            evaluation_cases=evaluation_cases,
            scorecards=scorecards,
            iteration_logs=iteration_logs,
            final_score=final_score
        )
        report_path = (
            self.run_directory / "final_report.md"
        )
        report_path.write_text(
            report,
            encoding="utf-8"
        )
        return FactoryRunResult(
            run_name=self.run_name,
            requirements_path=str(
                self.run_directory / "requirements.json"
            ),
            agent_definition_path=str(
                self.run_directory
                / "agent_definition_final.json"
            ),
            eval_set_path=str(
                self.run_directory / "eval_set.json"
            ),
            iteration_log_path=str(
                self.run_directory / "iteration_log.json"
            ),
            scorecard_path=str(
                self.run_directory / "scorecard.json"
            ),
            final_report_path=str(report_path)
        )
    def create_report(
        self,
        groundability,
        evaluation_cases,
        scorecards,
        iteration_logs,
        final_score
    ) -> str:
        final_scorecard = scorecards[-1]
        lines = [
            f"# ForgeAI Run Report: {self.run_name}",
            "",
            "## Groundability",
            "",
            f"- Groundable: `{groundability.is_groundable}`",
            f"- Supported topics: "
            f"{', '.join(groundability.supported_topics)}",
            f"- Unsupported topics: "
            f"{', '.join(groundability.unsupported_topics) or 'None'}",
            "",
            "## Evaluation",
            "",
            f"- Total cases: `{final_scorecard.total_cases}`",
            f"- Passed cases: `{final_scorecard.passed_cases}`",
            f"- Failed cases: `{final_scorecard.failed_cases}`",
            f"- Final score: `{final_score:.1%}`",
            "",
            "## Iterations",
            "",
            f"- Iterations performed: `{len(iteration_logs)}`",
            "",
        ]
        for log in iteration_logs:
            lines.extend([
                f"### Iteration {log.iteration}",
                "",
                f"- Change type: `{log.change_type}`",
                f"- Description: {log.change_description}",
                f"- Reason: {log.reason}",
                f"- Failures addressed: "
                f"{', '.join(log.failures_addressed) or 'None'}",
                f"- Score before: `{log.score_before:.1%}`",
                f"- Score after: `{log.score_after:.1%}`",
                "",
            ])
        lines.extend([
            "## Failure Summary",
            "",
        ])
        if final_scorecard.failure_summary:
            for category, count in (
                final_scorecard.failure_summary.items()
            ):
                lines.append(
                    f"- `{category}`: {count}"
                )
        else:
            lines.append(
                "- No failures were recorded."
            )
        lines.extend([
            "",
            "## Honest Limitations",
            "",
            "This run uses deterministic retrieval and "
            "evaluation checks. The final score should be "
            "interpreted together with the per-case results "
            "and failure summary. A non-perfect score is "
            "reported honestly rather than hidden.",
            "",
        ])
        return "\n".join(lines)
