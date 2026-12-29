---
name: project-goals
description: "Define, connect, and measure success for a whole project and its subsystems. Use for /project-goals, choosing outcome metrics and guardrails, or checking progress against project targets."
---

# Project Goals

Start with who should see a different outcome and what decision the measure should inform. For a progress check, use the existing definition before proposing changes.

## Trace outcomes through the project

Find the current brief, decision records, design principles and existing measures. Identify the overall outcome and the subsystems that materially affect it. Follow the user's journey or the actual dependency path. A component may contribute by preventing a failure.

For each subsystem in scope, explain how moving its measure should affect the parent outcome. Flag unproven links. Ask how the subsystem could look better while the project gets worse. Use the answer to select a guardrail or replace the measure.

> A faster export queue can discard large jobs. Measure how many requested exports produce a readable file within the promised time, including failed requests in the denominator. Track queue delay to diagnose misses and check completion separately for large jobs.

## Make success checkable

Give each goal a stable name and a reproducible definition. Fit the detail to the decision.

- Specify the population, unit, time window and counting rule, including failures, exclusions and retries where relevant. For qualitative outcomes, define observable pass and fail examples and who judges them.
- Separate the dated baseline from the target, deadline and limits that must hold. Cite their sources. Label proposed thresholds and unknowns. A feature shipped or a test passed only establishes what it directly measures.
- Identify the query, command, sample or observation that another person can repeat. State what to do if the target is met, missed, or met at a guardrail's expense.

Run available checks against the relevant artifact or authorized data. Verify that the measure can distinguish a good outcome from a known failure. Report counts and missing coverage. Follow the agreed rule for missing observations, otherwise mark them unknown. If measurement is blocked, give the smallest way to close the gap.

## Resolve the decision

Show the overall result first, then which subsystems explain it, where evidence is thin and which next change has the strongest support. A local gain alone cannot establish overall success. Keep the original criteria visible when revising a goal.

Use the user's stated priorities. When an unresolved target or tradeoff would change the decision, offer a concrete choice grounded in the baseline. Proceed on settled goals without asking again.

For a durable goal map, maintain the project's existing source or create `docs/project-goals.md` if needed. Keep a one-off assessment in the reply. To check whether the goals guide future choices reliably, try unseen cases where a local improvement competes with the overall outcome.
