#!/usr/bin/env python3
import re
import subprocess
import sys
from pathlib import Path

BUMPS = ("patch", "minor", "major")
ENTRY = re.compile(r'^"?(.+?)"?\s*:\s*(.+?)\s*$')
FRONTMATTER = re.compile(r"^---\s*\n(.*?)\n---\s*$", re.DOTALL | re.MULTILINE)
SKILL_PREFIX = "@vladcheck/skill-"


def git_staged(diff_filter: str) -> list[str]:
    try:
        proc = subprocess.run(
            ["git", "diff", "--cached", "--name-only", f"--diff-filter={diff_filter}"],
            capture_output=True, text=True, check=True,
        )
    except subprocess.CalledProcessError as exc:
        print(f"✗ git diff --cached failed: {exc.stderr.strip()}")
        sys.exit(1)
    return [line for line in proc.stdout.splitlines() if line]


def known_skills() -> dict:
    """Map package name -> skill directory name for every directory under skills/."""
    root = Path("skills")
    if not root.is_dir():
        return {}
    return {SKILL_PREFIX + d.name: d.name for d in root.iterdir() if d.is_dir()}


def parse_changeset(path: Path):
    """Return (entries, error); entries maps package -> bump, or None with a message."""
    fm = FRONTMATTER.match(path.read_text(encoding="utf-8"))
    if not fm:
        return None, "no frontmatter block (expected --- delimited)"
    entries = {}
    for raw in fm.group(1).splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        match = ENTRY.fullmatch(line)
        if not match:
            return None, f"unparsable frontmatter line: {line!r}"
        package, bump = match.group(1), match.group(2)
        if bump not in BUMPS:
            return None, f"invalid bump type {bump!r} for {package!r} (expected patch, minor or major)"
        entries[package] = bump
    if not entries:
        return None, "frontmatter has no package entries"
    return entries, ""


def changed_skills(staged: list[str]) -> set:
    """Skill directory names with staged (non-deleted) file changes."""
    skills = set()
    for f in staged:
        parts = Path(f).parts
        if len(parts) > 2 and parts[0] == "skills":
            skills.add(parts[1])
    return skills


def main() -> None:
    print("------")
    print("Checking changesets")
    print("------")

    failed = False
    covered = set()
    known = known_skills()
    changed = git_staged("d")
    deleted = git_staged("D")

    changeset_files = [
        f for f in changed
        if f.startswith(".changeset/") and f.endswith(".md")
        and Path(f) != Path(".changeset/README.md")
    ]
    skill_changes = changed_skills(changed)

    # A commit that deletes changesets is the `changeset version` step consuming
    # them: skip coverage/known-package checks to avoid blocking release commits.
    version_commit = any(f.startswith(".changeset/") for f in deleted)
    if version_commit:
        print("✓ Deleted changesets staged — version commit, coverage checks skipped")

    for f in sorted(changeset_files):
        entries, error = parse_changeset(Path(f))
        if error:
            print(f"✗ {f}: {error}")
            failed = True
            continue
        if len(entries) != 1:
            print(f"✗ {f}: {len(entries)} entries (a changeset must name exactly one skill)")
            failed = True
            continue
        ((package, bump),) = entries.items()
        if not version_commit and package not in known:
            print(f"✗ {f}: unknown package {package!r} (no matching skills/ directory)")
            failed = True
            continue
        print(f"✓ {f}: {package} {bump}")
        if not version_commit:
            covered.add(known[package])

    if not version_commit:
        for skill in sorted(skill_changes - covered):
            print(f"✗ {SKILL_PREFIX + skill}: staged skill changes without a changeset")
            failed = True
    print("------")
    if failed:
        print("✗ Changeset checks failed")
        sys.exit(1)
    print("✓ Changeset checks passed")


if __name__ == "__main__":
    main()
