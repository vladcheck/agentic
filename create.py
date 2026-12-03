#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def main() -> None:
    if len(sys.argv) < 2 or not sys.argv[1].strip():
        print("Error: Skill name must be a non-empty, non-whitespace value", file=sys.stderr)
        sys.exit(1)

    name = sys.argv[1]
    skill_dir = Path("skills") / name
    skill_dir.mkdir(parents=True, exist_ok=True)
    skill_file = skill_dir / "SKILL.md"

    if skill_file.exists():
        print(f"File {skill_file} already exists")
        return

    skill_file.write_text(
        f"""---
name: {name}
description: something. Use when something.
license: MIT
user-invocable: true
metadata:
  deprecated: no
---

""",
        encoding="utf-8",
    )

    package_file = skill_dir / "package.json"
    package_file.write_text(
        json.dumps(
            {
                "name": f"@vladcheck/skill-{name}",
                "version": "0.1.0",
                "private": True,
                "description": "something. Use when something.",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"Created new skill: {skill_file}")


if __name__ == "__main__":
    main()
