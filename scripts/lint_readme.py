#!/usr/bin/env python3
"""Lint a generated README.md against readme-generator quality rules."""

import re
import sys
from pathlib import Path

EMOJI_PATTERN = re.compile(
    "["
    "\U0001F300-\U0001F5FF"  # symbols & pictographs
    "\U0001F600-\U0001F64F"  # emoticons
    "\U0001F680-\U0001F6FF"  # transport & map symbols
    "\U0001F700-\U0001F77F"  # alchemical symbols
    "\U0001F900-\U0001F9FF"  # supplemental symbols & pictographs
    "\U0001FA00-\U0001FAFF"  # extended-A
    "\u2600-\u26FF"          # misc symbols
    "\u2700-\u27BF"          # dingbats
    "]"
)

LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
BADGE_PATTERN = re.compile(r"img\.shields\.io|badgen\.net")


def strip_fenced_code_blocks(lines: list[str]) -> list[tuple[int, str]]:
    """Return (1-based line_num, line) pairs outside fenced code blocks."""
    result: list[tuple[int, str]] = []
    in_fence = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if not in_fence:
            result.append((idx, line))
    return result


def check_readme(readme_path: Path) -> tuple[list[str], list[str]]:
    """Validate README.md and return (errors, warnings)."""
    errors: list[str] = []
    warnings: list[str] = []

    if not readme_path.is_file():
        return [f"File not found: {readme_path}"], []

    text = readme_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    outside_code = strip_fenced_code_blocks(lines)

    # 1. H1 check
    has_h1 = any(re.match(r"^#\s+\S+", line) for _, line in outside_code)
    if not has_h1:
        errors.append("Missing H1 heading (# Project Name).")

    # 2. Emoji check across entire file
    for idx, line in enumerate(lines, start=1):
        matches = EMOJI_PATTERN.findall(line)
        if matches:
            unique_chars = " ".join(sorted(set(matches)))
            errors.append(f"Line {idx}: Disallowed emoji/icon character(s) found: {unique_chars}")

    # 3. Badge count check
    badge_count = sum(len(BADGE_PATTERN.findall(line)) for _, line in outside_code)
    if badge_count > 4:
        errors.append(f"Too many badges ({badge_count} > 4). Keep only essential status badges.")

    # 4. Relative link existence check
    base_dir = readme_path.resolve().parent
    for idx, line in outside_code:
        for target in LINK_PATTERN.findall(line):
            target = target.strip().split()[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path_str = target.split("#", 1)[0]
            if not target_path_str:
                continue
            resolved = (base_dir / target_path_str).resolve()
            if not resolved.exists():
                warnings.append(f"Line {idx}: Relative link target does not exist yet: {target}")

    return errors, warnings


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python lint_readme.py <path-to-README.md>")
        return 1

    readme_path = Path(sys.argv[1])
    errors, warnings = check_readme(readme_path)

    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[FAIL] {e}")

    if errors:
        print(f"\nResult: FAILED ({len(errors)} error(s), {len(warnings)} warning(s))")
        return 1

    print(f"Result: PASSED (0 errors, {len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
