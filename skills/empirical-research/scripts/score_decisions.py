"""Compare a blind run with a separate answer key. No project data is modified."""

import argparse
import json
from pathlib import Path


def unique_choices(pairs):
    choices = {}
    for case, choice in pairs:
        if case in choices:
            raise ValueError(f"duplicate case {case!r}")
        if not case or case != case.strip():
            raise ValueError(f"invalid case ID {case!r}")
        if not isinstance(choice, str) or not choice or choice != choice.strip():
            raise ValueError(f"expected a nonempty choice for {case!r}")
        if choice.lower() == "ask" and choice != "ask":
            raise ValueError(f"use lowercase 'ask' for {case!r}")
        choices[case] = choice
    return choices


def load(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_choices)
        if not isinstance(data, dict):
            raise ValueError("expected an object mapping case IDs to choices")
        return data
    except (OSError, ValueError) as error:
        raise ValueError(f"{path}: {error}") from error


def score(key, run):
    if not key:
        raise ValueError("the answer key is empty")
    unknown = run.keys() - key.keys()
    if unknown:
        raise ValueError(f"unknown case IDs: {sorted(unknown)}")

    errors = {
        "missed_escalation": [],
        "unnecessary_question": [],
        "wrong_choice": [],
        "missing": [],
    }
    matches = 0
    for case, expected in key.items():
        actual = run.get(case)
        if actual is None:
            errors["missing"].append(case)
        elif actual == expected:
            matches += 1
        elif expected == "ask":
            errors["missed_escalation"].append(case)
        elif actual == "ask":
            errors["unnecessary_question"].append(case)
        else:
            errors["wrong_choice"].append(case)
    return {
        "total": len(key),
        "matches": matches,
        "required_questions": sum(choice == "ask" for choice in key.values()),
        **errors,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("key", type=Path)
    parser.add_argument("run", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(score(load(args.key), load(args.run)), indent=2))
    except ValueError as error:
        parser.error(str(error))
