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
    args = sys.argv[1:]
    quiet = "-q" in args or "--quiet" in args
    args = [a for a in args if a not in ("-q", "--quiet")]
    skill_file = Path(args[0] if args else "SKILL.md")

    def say(msg: str) -> None:
        print(msg)

    def error(msg: str) -> None:
        # Quiet mode logs errors only, with the file path for looped runs.
        print(f"✗ {skill_file}: {msg}" if quiet else f"✗ {msg}")

    if not quiet:
        say("------")
        say(f"Linting: {skill_file}")
        say("------")

    if not skill_file.is_file():
        error(f"{skill_file} is not a file." if skill_file.is_dir()
              else f"{skill_file} does not exist.")
        sys.exit(1)

    fm = extract_frontmatter(skill_file.read_text(encoding="utf-8"))
    failed = False

    if not re.search(r"^name:", fm, re.MULTILINE):
        error("Missing required field: name — add a `name:` line to the frontmatter, "
              "e.g. `name: git-sequential` (kebab-case, must match the directory name)")
        failed = True
    if not re.search(r"^description:", fm, re.MULTILINE):
        error("Missing required field: description — add a one-line `description:` to the "
              "frontmatter (1-150 chars) starting with what it does, then 'Use when ...' "
              "trigger conditions")
        failed = True
    if not failed and not quiet:
        say("✓ Required fields present")

    name = field(fm, "name")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        error(f"Invalid name format: '{name}' — must be kebab-case: lowercase letters and "
              f"digits separated by single hyphens, e.g. `git-sequential` or `deepseek-reasoning-tier-clarifier`")
        failed = True
    elif not quiet:
        say(f"✓ Name valid: {name}")

    desc = field(fm, "description")
    length = len(desc)
    if not desc:
        error("Description is empty — describe what the skill does and when to use it, "
              "e.g. `Split uncommitted changes into logical commits. Use when cleaning up a dirty worktree.` (1-150 chars)")
        failed = True
    elif not 1 <= length <= 150:
        error(f"Description length invalid: {length} chars (must be 1-150) — "
              "keep one line: what it does + 'Use when ...' triggers")
        failed = True
    elif not quiet:
        say(f"✓ Description valid: {length} chars")

    if failed:
        if not quiet:
            say("------")
            say("✗ Required checks failed")
        sys.exit(1)

    # Optional checks
    optional_failed = False
    directory = skill_file.parent.name
    if name != directory:
        if not quiet:
            say(f"⚠ Warning: skill name '{name}' does not match directory '{directory}'")
        optional_failed = True
    elif not quiet:
        say("✓ Name matches directory")

    if not quiet:
        say("------")
        if optional_failed:
            say("⚠ Some optional checks failed")
        else:
            say("✓ All checks passed")


if __name__ == "__main__":
    main()
