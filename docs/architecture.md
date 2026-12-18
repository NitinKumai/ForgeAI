\# ForgeAI Architecture



ForgeAI is organized as a modular pipeline.



\## Pipeline



1\. The intake module converts the brief into structured requirements.

2\. The document loader reads and chunks the knowledge-base files.

3\. The groundability guard checks whether requested topics are supported.

4\. The agent generator creates a declarative agent definition.

5\. The evaluation generator creates test cases from the documents.

6\. The answer engine retrieves relevant evidence and generates responses.

7\. The judge scores each response.

8\. The optimizer applies targeted fixes for observed failures.

9\. The reporting layer saves all evidence artifacts.



\## Main Components



| Component | File | Responsibility |

|---|---|---|

| Intake | `src/intake.py` | Extracts requirements |

| Document loader | `src/document\_loader.py` | Reads and chunks documents |

| Retriever | `src/retriever.py` | Finds relevant evidence |

| Groundability guard | `src/groundability.py` | Detects unsupported topics |

| Agent generator | `src/agent\_generator.py` | Creates agent definitions |

| Evaluation generator | `src/eval\_generator.py` | Creates test cases |

| Judge | `src/judge.py` | Scores generated answers |

| Optimizer | `src/optimizer.py` | Applies targeted improvements |

| Pipeline | `src/core/pipeline.py` | Orchestrates the complete run |



\## Design Choice



The baseline uses deterministic retrieval and evaluation so it can run without an external API key. The LLM integration point is isolated in `src/core/llm\_client.py`.

