#!/usr/bin/env python3
"""Validate the Deadline Backplan skill package.

Checks SKILL.md frontmatter, required sections, and that README badges
point at this repository. Exits non-zero on the first problem found.
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
REPO = "mrzaepudin40/agent-skill-deadline-backplan"


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


def main() -> None:
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    if not skill.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
    frontmatter = skill.split("---", 2)[1]
    for field in ("name:", "description:"):
        if field not in frontmatter:
            fail(f"SKILL.md frontmatter is missing {field}")
    if "name: deadline-backplan" not in frontmatter:
        fail("SKILL.md frontmatter name must be deadline-backplan")

    for section in (
        "## 1. Anchor the real deadline",
        "## 2. Work backwards, not forwards",
        "## 3. Put permission and dependency gates first",
        "## 4. Build a scope-cut ladder",
        "## 5. Set checkpoints with kill criteria",
        "## 6. Protect the final verification buffer",
        "## Output format",
        "## Rules",
    ):
        if section not in skill:
            fail(f"SKILL.md is missing section: {section}")

    if "img.shields.io" not in readme:
        fail("README.md has no shields.io badges")
    if REPO not in readme:
        fail(f"README.md badges do not point at {REPO}")
    if "Validator-Passing" not in readme:
        fail("README.md is missing the validator badge")
    if "Daily%20Drop-%23007" not in readme:
        fail("README.md is missing the Daily Drop #007 badge")
    if "```mermaid" not in readme:
        fail("README.md is missing the mermaid workflow diagram")

    for path in ("LICENSE", "examples/example.md"):
        if not (ROOT / path).is_file():
            fail(f"missing required file: {path}")

    if (ROOT / ".github" / "workflows").exists():
        fail(".github/workflows must not be included (gh token scope)")

    print("OK: skill package is valid")


if __name__ == "__main__":
    main()
