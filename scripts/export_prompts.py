#!/usr/bin/env python3
"""Generate and guard the eight standalone prompt files in ``prompts/``.

The eight ``skills/*/SKILL.md`` files are the single source of truth. Their bodies
already match the build spec's Role/Context/Task/Quality structure, but they carry
plugin-only coupling (YAML frontmatter, a "see the six-pager-expert skill"
blockquote, and the expert skill's reference/companion sections) that breaks the
spec's self-containment requirement. This tool strips that coupling, writes plain
self-contained Markdown to ``prompts/``, and validates the result.

Usage:
    python scripts/export_prompts.py            # regenerate prompts/ and validate
    python scripts/export_prompts.py --check    # validate + verify prompts/ matches
                                                # a fresh regeneration (drift gate),
                                                # without writing. Used by CI.

Exits non-zero if any generated prompt fails validation, or (in --check mode) if the
committed prompts/ has drifted from the skill sources.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
PROMPTS_DIR = REPO_ROOT / "prompts"

# source skill name -> (output filename, optional H1 override)
MAPPING: list[tuple[str, str, str | None]] = [
    ("six-pager-expert", "six-pager-system-instruction.md", "# Six-Pager System Instruction"),
    ("six-pager-kickoff", "prompt-1-kickoff-framing.md", None),
    ("six-pager-goals", "prompt-2-goals-refinement.md", None),
    ("six-pager-tenets", "prompt-3-tenets-development.md", None),
    ("six-pager-drafter", "prompt-4-section-drafter.md", None),
    ("six-pager-self-review", "prompt-5-self-review.md", None),
    ("six-pager-premortem", "prompt-6-premortem.md", None),
    ("six-pager-reviewer-coaching", "prompt-7-reviewer-coaching.md", None),
]

SYSTEM_INSTRUCTION = "six-pager-system-instruction.md"
REQUIRED_SECTIONS = ("## Role", "## Context", "## Task", "## Quality criteria")
# Tokens that betray coupling to the plugin (i.e. not self-contained).
FORBIDDEN_TOKENS = ("six-pager-expert", "Companion workflow", "references/", "SKILL.md")

# Blockquote line coupling a workflow skill back to the expert skill. The source
# wraps the skill name in backticks ("`six-pager-expert` skill"), so match the
# name anywhere on the blockquote line rather than a fixed phrase.
_COUPLING_BLOCKQUOTE = re.compile(r"^>\s*.*six-pager-expert.*$", re.IGNORECASE)
# Trailing sections that only make sense inside the plugin.
_COUPLING_SECTIONS = ("## Deeper reference", "## Companion workflow skills")
_BULLET = re.compile(r"^\s*([-*+]\s+|\d+[.)]\s+)")
_WORD = re.compile(r"\S+")


# --- transform ----------------------------------------------------------------

def _strip_frontmatter(text: str) -> str:
    """Drop a leading ``---`` ... ``---`` YAML block, if present."""
    if not text.startswith("---"):
        return text
    lines = text.splitlines()
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[i + 1 :])
    return text  # unterminated frontmatter: leave as-is


def _drop_coupling_sections(lines: list[str]) -> list[str]:
    """Truncate at the first reference/companion section heading."""
    for i, line in enumerate(lines):
        if line.strip() in _COUPLING_SECTIONS:
            return lines[:i]
    return lines


def transform(source_text: str, h1_override: str | None) -> str:
    body = _strip_frontmatter(source_text)
    lines = [ln for ln in body.splitlines() if not _COUPLING_BLOCKQUOTE.match(ln)]
    lines = _drop_coupling_sections(lines)

    if h1_override is not None:
        for i, line in enumerate(lines):
            if line.startswith("# "):
                lines[i] = h1_override
                break

    text = re.sub(r"\n{3,}", "\n\n", "\n".join(lines))
    return text.strip() + "\n"


def render_all() -> dict[str, str]:
    """Return {output_filename: rendered_text} for every mapped source."""
    rendered: dict[str, str] = {}
    for skill_name, out_name, h1 in MAPPING:
        src = SKILLS_DIR / skill_name / "SKILL.md"
        if not src.is_file():
            sys.exit(f"error: source skill not found: {src}")
        rendered[out_name] = transform(src.read_text(encoding="utf-8"), h1)
    return rendered


# --- validation ---------------------------------------------------------------
# These guard against a skills/ edit silently breaking a generated prompt — the
# real risk now that prompts/ and skills/ are committed in parallel.

def validate(name: str, text: str) -> list[str]:
    lines = text.splitlines()
    errors: list[str] = []

    if text.startswith("---"):
        errors.append("has YAML frontmatter")
    if not lines or not lines[0].startswith("# "):
        errors.append("does not start with a level-1 (#) heading")
    if name != SYSTEM_INSTRUCTION:
        for section in REQUIRED_SECTIONS:
            if not any(ln.strip() == section for ln in lines):
                errors.append(f"missing required section '{section}'")
    for token in FORBIDDEN_TOKENS:
        if token in text:
            errors.append(f"not self-contained: references '{token}'")
    for i, ln in enumerate(lines, start=1):
        if _BULLET.match(ln):
            errors.append(f"line {i} relies on a bullet/numbered list")
    words = len(_WORD.findall(text))
    lo, hi = (400, 600) if name == SYSTEM_INSTRUCTION else (150, 600)
    if not (lo <= words <= hi):
        errors.append(f"word count {words} outside [{lo}, {hi}]")
    return errors


def report_validation(rendered: dict[str, str]) -> bool:
    """Print per-file results; return True if all valid."""
    ok = True
    for name, text in rendered.items():
        errors = validate(name, text)
        if errors:
            ok = False
            for err in errors:
                print(f"INVALID {name}: {err}")
        else:
            print(f"ok   {name} ({len(_WORD.findall(text))} words)")
    return ok


# --- commands -----------------------------------------------------------------

def cmd_write(rendered: dict[str, str]) -> int:
    PROMPTS_DIR.mkdir(exist_ok=True)
    for out_name, text in rendered.items():
        (PROMPTS_DIR / out_name).write_text(text, encoding="utf-8", newline="\n")
    valid = report_validation(rendered)
    print("\n" + ("all prompts written and valid" if valid else "written, but VALIDATION FAILED"))
    return 0 if valid else 1


def cmd_check(rendered: dict[str, str]) -> int:
    valid = report_validation(rendered)
    drift = False
    for out_name, text in rendered.items():
        target = PROMPTS_DIR / out_name
        if not target.is_file():
            print(f"DRIFT: prompts/{out_name} is missing")
            drift = True
        elif target.read_text(encoding="utf-8") != text:
            print(f"DRIFT: prompts/{out_name} differs from the skill source")
            drift = True
    if drift:
        print("prompts/ is out of date. Run: python scripts/export_prompts.py")
    print("\n" + ("ok: prompts/ valid and in sync" if valid and not drift else "CHECK FAILED"))
    return 0 if valid and not drift else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate and verify prompts/ is in sync, without writing",
    )
    args = parser.parse_args(argv)
    rendered = render_all()
    return cmd_check(rendered) if args.check else cmd_write(rendered)


if __name__ == "__main__":
    raise SystemExit(main())
