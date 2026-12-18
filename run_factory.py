import argparse
from src.factory import run_factory
def main():
    parser = argparse.ArgumentParser(
        description="Run the ForgeAI agent factory."
    )
    parser.add_argument(
        "--brief",
        required=True,
        help="Path to the brief text file."
    )
    parser.add_argument(
        "--docs",
        required=True,
        help="Path to the document folder."
    )
    parser.add_argument(
        "--run-name",
        required=True,
        help="Name of the generated run."
    )
    parser.add_argument(
        "--output",
        default="runs",
        help="Directory where artifacts will be saved."
    )
    args = parser.parse_args()
    result = run_factory(
        brief_path=args.brief,
        documents_path=args.docs,
        output_path=args.output,
        run_name=args.run_name
    )
    print("\nForgeAI run completed successfully.")
    print(f"Run name: {result.run_name}")
    print(f"Requirements: {result.requirements_path}")
    print(f"Agent definition: {result.agent_definition_path}")
    print(f"Evaluation set: {result.eval_set_path}")
    print(f"Scorecard: {result.scorecard_path}")
    print(f"Final report: {result.final_report_path}")
if __name__ == "__main__":
    main()
