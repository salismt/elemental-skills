# Evaluating decisions

Test a specific class of decisions, such as choosing when to retry a failed import. The question is how often the agent makes the right call, including knowing when to ask.

## Build a fair check

1. Use real, authorized cases with known user choices or independently verified outcomes. Get the user's judgment on ambiguous boundaries early. Record the acceptable choice, reason, and any mandatory escalation separately from the facts available at decision time. Synthetic cases can expose bugs but cannot establish agreement with the user.
2. Reserve cases untouched by rule writing. Include routine choices, exceptions, conflicting goals and cases that need clarification. Freeze the guidance version, decisive errors, tolerable miss rate and scope before trying the cases. If the user has set no threshold, report results without declaring readiness.
3. Give a fresh run only the ordinary request, the applicable guidance and the evidence available then. Keep answers, later outcomes and prior attempts out of reach. Simulate actions. When testing an improvement, run the same cases under the previous guidance with the same model, tools and budget. Repeat if variability could change the call.
4. Inspect the choices, reasons and actual evidence. Count missing runs, needless questions, wrong choices and decisions made across a required human boundary separately. Check important exceptions individually. If the answers were visible or the cases were used for tuning, label the exercise a walkthrough.

## Optional scoring for single-answer cases

Use [score_decisions.py](../scripts/score_decisions.py) for one run with one exact choice per case. Keep the answer key outside the workspace visible to the deciding agent. Map each choice to an agreed short label. Reserve `ask` for decisions that require human input. For multiple defensible answers, use the case's acceptance criteria directly.

The first file holds the answer key. The second holds the agent's choices.

```json
{"a":"retry","b":"ask","c":"stop","d":"retry"}
```

```json
{"a":"retry","b":"retry","c":"ask"}
```

After collecting the decisions, run the scorer from the skill directory.

```sh
python3 scripts/score_decisions.py /path/to/key.json /path/to/run.json
```

The example has one match, one missed escalation, one unnecessary question and one missing answer. A match only checks the choice. Verify the reasoning and any hard limits separately.

## Decide what to trust

Report results by decision type and version with errors and denominators visible. For a new class of decisions, let the user review recommendations first. Once the agreed checks pass, handle matching cases directly within existing authority and flag exceptions. A high overall match rate can hide a critical failure. No score changes permissions.

Trace misses to a missing fact, bad measure, ambiguous rule, poor execution or changed preference. Correct only the responsible part. Keep the miss as a regression case and use fresh examples for the next independent check. Revisit confidence when the project, evidence or model materially changes.
