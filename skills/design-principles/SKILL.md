---
name: design-principles
description: "Elicit, refine, or apply durable project principles when recurring product, engineering, or operating tradeoffs need a consistent decision. Use for /design-principles or to turn past choices into guidance for future ones."
---

# Design Principles

Give the next agent a rule that changes which option it picks. If the user needs a decision now, apply existing rules first. Only build a catalog when asked.

## Find the tradeoff

Read the project's own guidance, relevant decisions and corrections, and the goals affected. Prefer the source that owns the decision. Distinguish explicit commitments from patterns inferred from code or past behavior. A workaround may reflect a constraint that has since disappeared.

Start with a real pending decision if there's little history. Find two plausible choices with a real cost on either side. When an unresolved preference would change the choice, recommend one and ask which cost they would accept. Use the answer to narrow the rule. Skip questions the evidence already settles.

## Give it a name and a boundary

Use pstack's convention of a short, memorable name tied to a specific choice. If an installed `principle-*` skill fits, read the relevant rule before borrowing it. Its presence alone says nothing about project approval.

Write the rule in the project's vocabulary. Include the trigger, preferred choice, cost worth paying, exception, and source. Mark inferences **proposed**. Distinguish a hard constraint from a preference that another goal can outweigh.

> **Keep originals recoverable.** When editing a user's only copy, save a new version even if that costs storage. Replace a generated preview in place when it can be rebuilt from the original.

Try the rule on a known choice and a nearby case where it should yield. If it justifies both sides of the same choice, sharpen or drop it. For conflicting rules, use documented precedence or surface the specific unresolved tradeoff. Keep numerical targets with project goals.

## Use and maintain it

State which choice changed, the rule that decided it, and what would flip the answer. Apply settled rules directly within the task. Keep working on reversible parts when a new exception needs the user's judgment. An accepted preference grants no additional permissions.

For durable edits, update the existing source in place, defaulting to `docs/design-principles.md` when creating one. Preserve scope and the reason for changes. For advice alone, return the proposed wording in chat. Keep project choices out of global skills.

When assessing readiness for autonomy, reserve unseen decisions for a separate check with `$empirical-research` if available. Examples used to write a rule cannot independently validate it.
