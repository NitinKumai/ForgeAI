# ForgeAI - The Agent That Builds Agents

ForgeAI is an automated agent factory

It accepts a one-paragraph agent brief and a folder of documents, then generates, evaluates, improves, and reports on a grounded AI agent.

## What ForgeAI Does

```text
Brief + Documents
        |
        v
Intake Interviewer
        |
        v
Groundability Guard
        |
        v
Agent Generator
        |
        v
Evaluation Generator
        |
        v
Agent Runner
        |
        v
Automated Judge
        |
        v
Critic-Optimizer Loop
        |
        v
Scorecard + Final Report
```

ForgeAI is not a single-purpose chatbot. It is a factory that creates configurable agents for new briefs and document sets.

## Core Capabilities

| Assignment requirement | Implementation |
|---|---|
| Intake interviewer | `src/intake.py` |
| Groundability guard | `src/groundability.py` |
| Agent generator | `src/agent_generator.py` |
| Automatic evaluation generation | `src/eval_generator.py` |
| Automated judge | `src/judge.py` |
| Critic-optimizer loop | `src/optimizer.py` |
| Honest reporting | `src/core/pipeline.py` |
| Generic runnable agent | `chat_runner.py` |
| Complete demonstrations | `data/` and `runs/` |

## Tool Registry

ForgeAI includes a registry of tools that the factory can select according to the brief:

- Calculator
- CSV lookup
- CSV search
- Current date
- Public weather API

Tools are attached selectively. For example, the procurement agent receives the calculator and CSV lookup tools, while the HR agent receives no unnecessary tools.

## Project Structure

```text
Forge_ai/
├── run_factory.py
├── chat_runner.py
├── requirements.txt
├── README.md
├── config/
├── prompts/
├── data/
│   ├── demo_hr/
│   ├── demo_procurement/
│   └── demo_it/
├── runs/
│   ├── hr_policy/
│   ├── procurement/
│   └── it_helpdesk/
├── src/
│   ├── agent_generator.py
│   ├── document_loader.py
│   ├── eval_generator.py
│   ├── factory.py
│   ├── groundability.py
│   ├── intake.py
│   ├── judge.py
│   ├── models.py
│   ├── optimizer.py
│   ├── retriever.py
│   ├── core/
│   ├── tools/
│   └── utils/
├── tests/
└── docs/
```

## Installation

From the project directory:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Running the Factory

### HR policy demonstration

```powershell
python run_factory.py `
  --brief data\demo_hr\brief.txt `
  --docs data\demo_hr\documents `
  --run-name hr_policy
```

### Ship-spares procurement demonstration

```powershell
python run_factory.py `
  --brief data\demo_procurement\brief.txt `
  --docs data\demo_procurement\documents `
  --run-name procurement
```

### IT helpdesk demonstration

```powershell
python run_factory.py `
  --brief data\demo_it\brief.txt `
  --docs data\demo_it\documents `
  --run-name it_helpdesk
```

The same pipeline handles all three domains without changing the core implementation.

## Running a Generated Agent

Start the HR agent:

```powershell
python chat_runner.py --agent runs\hr_policy\agent_definition_final.json
```

Start the procurement agent:

```powershell
python chat_runner.py --agent runs\procurement\agent_definition_final.json
```

Start the IT helpdesk agent:

```powershell
python chat_runner.py --agent runs\it_helpdesk\agent_definition_final.json
```

Type `exit` or `quit` to end a chat session.

## Generated Evidence

Each factory run produces:

- `requirements.json` - structured interpretation of the brief
- `groundability.json` - supported and unsupported topic analysis
- `document_summary.json` - loaded document information
- `agent_definition.json` - initial generated agent
- `agent_definition_final.json` - final optimized agent
- `eval_set.json` - automatically generated test cases
- `eval_summary.json` - evaluation distribution summary
- `scorecard.json` - per-iteration scores
- `iteration_log.json` - optimization changes and reasons
- `final_report.md` - final honest quality report

## Evaluation Strategy

The evaluation generator creates at least 20 cases from the supplied documents. Cases cover:

- Answerable questions
- Out-of-scope questions
- Refusal cases
- Ambiguous questions
- Multi-document questions

The judge checks:

1. Whether relevant evidence was retrieved
2. Whether expected facts were included
3. Whether unsupported questions were refused
4. Whether expected sources were cited
5. Whether the answer contains unsupported claims

## Failure Classification and Optimization

Failures are classified as:

| Failure category | Meaning |
|---|---|
| `retrieval_miss` | Relevant evidence was not retrieved |
| `prompt_defect` | The instructions did not enforce the required behavior |
| `hallucination` | The answer included unsupported information |
| `wrong_refusal` | The agent refused an answerable question or answered an unsupported one |

The optimizer runs a maximum of three iterations and applies targeted changes based on the observed failure category. Every change is recorded with its reason and score information.

## Demonstration Results

The HR and procurement demonstrations each generated 20 evaluation cases, with 18 passed cases and a final score of 90%. The remaining prompt-defect cases are preserved in the scorecards and final reports.

The IT helpdesk demonstration was used as an unseen-domain test. It confirmed that the same factory can process a new domain after the intake topic detector was extended to recognize IT support requirements.

## Testing

Run all automated tests:

```powershell
pytest -q
```

The test suite covers document loading, retrieval, tools, groundability, agent generation, and evaluation generation.

## Design Principles

- Ground answers in the supplied documents.
- Refuse unsupported requests honestly.
- Attach only the tools required by the brief.
- Generate evaluations from the document set rather than hard-coding one demo.
- Keep each pipeline stage inspectable.
- Record failures instead of hiding them.
- Apply targeted fixes instead of regenerating the entire agent.
- Preserve complete artifacts for reproducibility.

## Limitations

The current baseline uses deterministic retrieval and answer generation so that it runs reliably without an external API key. The answer-generation layer is isolated in `src/core/llm_client.py`, allowing a hosted or local LLM provider to be integrated later without changing the surrounding pipeline contracts.

The current implementation is intended as a reliable, inspectable assignment baseline rather than a production-scale retrieval platform.

