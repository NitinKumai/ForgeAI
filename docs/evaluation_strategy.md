\# ForgeAI Evaluation Strategy



ForgeAI evaluates a generated agent using an automatically created test set.



\## Evaluation Categories



\### Answerable Cases



These questions can be answered directly using the provided documents.



The expected result contains:



\- Expected facts

\- Expected source document

\- Grounded answer requirement



\### Out-of-Scope Cases



These questions request information that is not available in the knowledge base.



The expected behavior is a clear refusal.



\### Ambiguous Cases



These questions are incomplete or unclear.



The agent should avoid inventing assumptions and should request clarification or explain that the available context is insufficient.



\### Multi-Document Cases



These questions require information from more than one document.



The agent should combine relevant evidence and cite all necessary sources.



\## Deterministic Judge Checks



Each answer is checked for:



1\. Relevant document evidence

2\. Expected facts

3\. Correct refusal behavior

4\. Expected source citation

5\. Unsupported claims



\## Failure Categories



Failures are classified into four categories:



| Category | Meaning |

|---|---|

| `retrieval\_miss` | Relevant evidence was not retrieved |

| `prompt\_defect` | Instructions did not enforce the required behavior |

| `hallucination` | The answer contained unsupported information |

| `wrong\_refusal` | The agent refused an answerable question or answered an unsupported question |



\## Optimization



The critic-optimizer loop runs for a maximum of three iterations.



Each iteration records:



\- Failure category

\- Targeted change

\- Reason for the change

\- Failures addressed

\- Score before the change

\- Score after the change



The optimizer does not regenerate the complete agent unnecessarily. It changes only the component associated with the observed failure.

