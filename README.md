# Elemental Skills

Which decisions can an agent make on your behalf? Start with one choice you keep reviewing. Describe the tradeoff, agree on a measurable outcome, then try the guidance on cases the agent hasn't seen.

**[Recommended playbook](PLAYBOOK.md)** · [Try the offline map example](PLAYBOOK.md#worked-example) · [Evaluate past decisions](skills/empirical-research/references/decision-evals.md)

| Skill | Use it when | What you get |
| --- | --- | --- |
| [design-principles](skills/design-principles/SKILL.md) | Two reasonable options keep competing. | A named rule, the cost you accept, the exception and the decision that established it. |
| [project-goals](skills/project-goals/SKILL.md) | A team can improve a metric while the user's experience gets worse. | A project outcome, subsystem measures, guardrails and a way to check them. |
| [empirical-research](skills/empirical-research/SKILL.md) | You have a proposal or want to know if an agent can apply the rules. | A recommendation backed by observable evidence, with limits and a way to reproduce it. |

Each skill works independently. Keep accepted guidance in the project that owns it. The plugin adds no hooks, background jobs or permissions.

## Install

**Codex** · Add the [Salis Skills marketplace](https://github.com/salismt/skills) once, then install the bundle.

```sh
codex plugin marketplace add salismt/skills
codex plugin add elemental-skills@salismt-skills
```

**Claude Code**

```text
/plugin marketplace add salismt/skills
/plugin install elemental-skills@salismt-skills
```

**Individual skills** · Run the installer and choose the skills you want.

```sh
npx skills add salismt/elemental-skills
```

Use the skill picker in your agent. With individual Codex installs, type `$design-principles`, `$project-goals` or `$empirical-research`. In Claude Code, try `/elemental-skills:design-principles`.

## First request

> Use design-principles and project-goals on the last decision we had to revisit. Show me the tradeoff, the outcome we wanted and a case where the opposite choice would be right. Keep inferred rules and targets as drafts for my review.

The optional [decision scorer](skills/empirical-research/scripts/score_decisions.py) uses Python 3 and the standard library. From a checkout, run `python3 -m unittest discover -s tests` to check the scorer.

Inspired by [pstack](https://github.com/cursor/plugins/tree/main/pstack), especially its use of named principles and direct checks of outcomes. Released under the [MIT license](LICENSE).
