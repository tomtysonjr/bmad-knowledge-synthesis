#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6.0.2,<7"]
# ///
"""Save an explicitly approved recovery synopsis from JSON on standard input."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True

import frontmatter  # noqa: E402

TEXT_FIELDS = ("agent", "workflow", "skill", "trigger_type", "error_summary", "diagnosis")
LIST_FIELDS = ("preconditions", "deterministic_instructions", "verification_checks")


def validate(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    for key in TEXT_FIELDS:
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"{key} must be a nonempty string")
    for key in LIST_FIELDS:
        items = data.get(key)
        if (
            not isinstance(items, list)
            or not items
            or any(not isinstance(item, str) or not item.strip() for item in items)
        ):
            raise ValueError(f"{key} must be a nonempty array of nonempty strings")
    count = data.get("discarded_steps_count")
    if "discarded_steps_count" not in data or (
        count is not None and (not isinstance(count, int) or isinstance(count, bool) or count < 0)
    ):
        raise ValueError("discarded_steps_count must be a nonnegative integer or null")
    if not isinstance(data.get("reusable"), bool):
        raise ValueError("reusable must be a boolean")
    return data


def save(data: dict[str, Any], directory: Path) -> Path:
    now = datetime.now(UTC)
    slug = re.sub(r"[^a-z0-9]+", "-", f"{data['workflow']}-{data['trigger_type']}".lower()).strip("-")[:48]
    stem = f"{now.date().isoformat()}-{slug or 'knowledge-synthesis'}"
    fields = {
        "id": stem,
        "trigger_type": data["trigger_type"],
        "agent": data["agent"],
        "workflow": data["workflow"],
        "skill": data["skill"],
        "status": "active",
        "reusable": data["reusable"],
        "synthesized": True,
        "discarded_steps_count": data["discarded_steps_count"],
        "timestamp": now.isoformat(),
    }
    body = (
        f"\n# {data['workflow']} - {data['trigger_type']}\n\n"
        "## Context\n"
        f"- **Agent:** {data['agent']}\n"
        f"- **Workflow:** {data['workflow']}\n"
        f"- **Skill:** {data['skill']}\n"
        f"- **Diagnosis:** {data['diagnosis']}\n\n"
        f"## Error Summary\n{data['error_summary']}\n\n"
        "## Preconditions\n"
        + "".join(f"- {item}\n" for item in data["preconditions"])
        + "\n## Deterministic Instructions\n"
        + "".join(f"{i}. {item}\n" for i, item in enumerate(data["deterministic_instructions"], 1))
        + "\n## Verification Checks\n"
        + "".join(f"- [ ] {item}\n" for item in data["verification_checks"])
    )
    directory.mkdir(parents=True, exist_ok=True)
    index = 1
    while True:
        entry_id = stem if index == 1 else f"{stem}-{index}"
        path = directory / f"{entry_id}.md"
        fields["id"] = entry_id
        try:
            with path.open("x", encoding="utf-8") as handle:
                handle.write(frontmatter.dump(fields) + body)
            return path
        except FileExistsError:
            index += 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    writer = sub.add_parser("save", help="save a synopsis after the developer approves it")
    writer.add_argument("--guidance-dir", required=True, type=Path)
    writer.add_argument("--confirmed", required=True, action="store_true", help="the developer approved the synopsis")
    args = parser.parse_args(argv)
    try:
        data = validate(json.load(sys.stdin))
        path = save(data, args.guidance_dir)
    except (ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps({"path": str(path)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
