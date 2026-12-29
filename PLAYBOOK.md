# Recommended playbook

Start with a decision you expect to face again. A good first question is “Should we make the faster version the default?” The answer depends on what users must keep, how you measure improvement and what the evidence actually shows.

Use the first two steps when setting up a project or revisiting a tradeoff. For a new proposal with settled guidance, go straight to [step 3](#3-test-the-proposal). The prompts below work with the skill names in your agent's picker.

## 1. Name the tradeoff

> Use design-principles. Read the relevant decisions and the last correction we made. Draft a rule that would have changed the choice. Show me a case where it should give way. Ask me about the one unresolved tradeoff that matters most.

Review the cost and exception. Mark a rule accepted only when the project owner has agreed to it or an authoritative source already establishes it. Keep the reason and source with the rule. If the project has no existing home for principles, use `docs/design-principles.md`.

## 2. Define success

> Use project-goals. What outcome should users notice? Trace it through the subsystems, measure the baseline if possible and show how one component could look better while the whole project gets worse. Separate approved targets from proposals.

Agree on the population, time window and limits that must hold. Keep the measurement method with the goal in the existing project records or `docs/project-goals.md`. Leave an unknown baseline open until you can measure it.

## 3. Test the proposal

> Use empirical-research. Check this proposal against the accepted rules, goals and relevant project skills. Compare it with today's behavior and the simplest alternative. Say what would change your recommendation, run the smallest useful check and show the evidence. Make a recommendation only.

A useful answer gives the choice, the rule that decided it, the observation, what remains uncertain and how to rerun the check. If a new value judgment would change the answer, review that judgment before treating it as precedent.

## Worked example

The [synthetic replay](examples/offline-packs.csv) contains ten offline map requests under two download strategies. Give the CSV and the following prompt to an agent. You can also run it from a checkout of this repository.

> Use empirical-research on examples/offline-packs.csv. Should we switch from Standard to Quick for all routes, just local routes, or neither? Every pack marked ready must contain the path and safety notes. At least 80% of requests must open complete within 30 seconds. Sum fetch and unpack time across attempts per request. Include timeouts. Report how each option fares and where the time went.

Each row is one attempt. In the final attempt, `1` means the item was present. A retry belongs to the original request. The local-only estimate combines Quick's local rows with Standard's backcountry rows.

| Strategy | Complete within 30 s | Ready but incomplete | Timed out | Median fetch time |
| --- | ---: | ---: | ---: | ---: |
| Standard | 5/10 | 0 | 1 | 26 s |
| Quick | 7/10 | 2 | 0 | 19 s |
| Quick for local routes only | 7/10 | 0 | 1 | 23 s |

**Keep Standard as the default for now.** Quick marks two backcountry packs ready without their safety notes. The local-only estimate avoids those omissions but still misses the 8/10 target. Try it on fresh routes before changing the default. Unpacking took five seconds per request under both strategies, so the observed time gain came from fetching.

This is a walkthrough. The answers are visible, and the sample says nothing about field performance.

## 4. Decide what to delegate

> Use empirical-research to check how reliably the guidance handles this kind of decision. Reserve examples we didn't use to write the rules. Include routine choices, exceptions and cases that need my input. Keep the answer key separate. Report mistakes and unnecessary questions separately.

Agree on unacceptable mistakes and a pass criterion **before** the run. Give a fresh session only the original facts and the guidance under test. Have it recommend actions without executing them. Use the [evaluation guide and optional scorer](skills/empirical-research/references/decision-evals.md) to compare its calls with your decisions.

| What you observe | What to do next |
| --- | --- |
| The agent consistently gets routine cases right and respects exceptions. | Let it handle that class of decisions within the authority already granted. |
| It decides a case that needed your judgment. | Keep that boundary under review. Clarify the exception and try fresh cases. |
| It asks about choices you already settled. | Make the accepted rule or measure easier to find and check. |
| Evidence is missing or the project has changed. | Remeasure or revisit the affected decision before relying on the old result. |

When you correct a decision, update the smallest part that caused the miss. Keep the old case for regression checks. Reserve new cases for the next independent assessment.
