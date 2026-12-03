#!/usr/bin/env python3
import re
import sys
from pathlib import Path


def extract_frontmatter(text: str) -> str:
    match = re.match(r"^---\s*\n(.*?)\n---\s*$", text, re.DOTALL | re.MULTILINE)
    return match.group(1) if match else ""


def field(fm: str, key: str) -> str:
    match = re.search(rf"^{key}:\s*(.*)$", fm, re.MULTILINE)
    return match.group(1).strip().strip('"') if match else ""


def main() -> None:
    skill_file = Path(sys.argv[1] if len(sys.argv) > 1 else "SKILL.md")
    print("------")
    print(f"Linting: {skill_file}")
    print("------")

    if not skill_file.is_file():
        print(f"✗ {skill_file} is not a file." if skill_file.is_dir()
              else f"✗ {skill_file} does not exist.")
        sys.exit(1)

    fm = extract_frontmatter(skill_file.read_text(encoding="utf-8"))
    failed = False

    if not re.search(r"^name:", fm, re.MULTILINE):
        print("✗ Missing required field: name")
        failed = True
    if not re.search(r"^description:", fm, re.MULTILINE):
        print("✗ Missing required field: description")
        failed = True
    if not failed:
        print("✓ Required fields present")

    name = field(fm, "name")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        print(f"✗ Invalid name format: '{name}'")
        failed = True
    else:
        print(f"✓ Name valid: {name}")

    desc = field(fm, "description")
    length = len(desc)
    if not desc:
        print("✗ Description is empty")
        failed = True
    elif not 1 <= length <= 150:
        print(f"✗ Description length invalid: {length} chars (must be 1-150)")
        failed = True
    else:
        print(f"✓ Description valid: {length} chars")

    if failed:
        print("------")
        print("✗ Required checks failed")
        sys.exit(1)

    # Optional checks
    optional_failed = False
    directory = skill_file.parent.name
    if name != directory:
        print(f"⚠ Warning: skill name '{name}' does not match directory '{directory}'")
        optional_failed = True
    else:
        print("✓ Name matches directory")

    print("------")
    if optional_failed:
        print("⚠ Some optional checks failed")
    else:
        print("✓ All checks passed")


if __name__ == "__main__":
    main()
