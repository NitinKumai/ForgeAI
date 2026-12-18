from pathlib import Path
from src.core.pipeline import ForgeAIPipeline
from src.models import FactoryRunResult
def run_factory(
    brief_path: str | Path,
    documents_path: str | Path,
    output_path: str | Path = "runs",
    run_name: str = "default_run"
) -> FactoryRunResult:
    pipeline = ForgeAIPipeline(
        brief_path=brief_path,
        documents_path=documents_path,
        output_path=output_path,
        run_name=run_name
    )
    return pipeline.run()
