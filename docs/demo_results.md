\# ForgeAI Demonstration Results



ForgeAI was tested on two deliberately different domains:



1\. HR policy assistant

2\. Ship-spares procurement assistant



Both demonstrations completed successfully and generated the complete artifact set.



\---



\## Demonstration 1: HR Policy Assistant



\### Input



The agent brief requested an assistant for shore staff that could answer HR policy questions about:



\- Annual leave

\- Working hours

\- Overtime



\### Knowledge Base



```text

data/demo\_hr/documents/hr\_policy.txt



Generated Agent

shore\_staff\_assistant



Evaluation Results

Metric	Result

Total cases	20

Passed cases	18

Failed cases	2

Final score	90%

Optimization iterations	3

Remaining failure category	Prompt defect

Observed Behavior

The agent successfully:

\- Answered working-hours questions

\- Answered leave-policy questions

\- Cited the HR policy document

\- Refused unsupported private information

\- Avoided attaching unnecessary tools

Remaining Limitations

Two cases remained classified as prompt defects after optimization. These failures are retained in the scorecard and are reported honestly.

Demonstration 2: Ship-Spares Procurement Assistant

Input

The agent brief requested an assistant for procurement staff that could:

\- Find spare parts

\- Compare listed prices

\- Check stock

\- Calculate order totals

\- Cite the catalogue

\- Refuse unavailable items

Knowledge Base

data/demo\_procurement/documents/spares\_catalogue.csv

data/demo\_procurement/documents/supplier\_policy.txt



Generated Agent

staff\_members\_assistant



Selected Tools

The factory selected:

\- Calculator

\- CSV lookup

The weather tool and current-date tool were not attached because the brief did not require them.

Evaluation Results

Metric	Result

Total cases	20

Passed cases	18

Failed cases	2

Final score	90%

Optimization iterations	3

Remaining failure category	Prompt defect

Observed Behavior

The agent successfully:

\- Retrieved hydraulic-filter information

\- Returned prices and stock values

\- Cited the catalogue

\- Used the procurement policy

\- Refused unsupported private information

\- Selected only relevant tools

Remaining Limitations

Two cases remained classified as prompt defects after optimization. These failures are retained in the scorecard and are reported honestly.

Summary

Demonstration	Cases	Passed	Score

HR policy	20	18	90%

Procurement	20	18	90%

The demonstrations show that ForgeAI can:

\- Accept different briefs

\- Inspect different document types

\- Generate different agent definitions

\- Select tools according to the brief

\- Generate evaluations automatically

\- Judge agent responses

\- Run multiple optimization iterations

\- Report remaining failures honestly

