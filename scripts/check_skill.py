#!/usr/bin/env python3
"""Checks the literal-mode skill: frontmatter, reader-describing wording, test cases."""

import re
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIRECTORY = REPOSITORY_ROOT / "skills"

ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "allowed-tools",
    "metadata",
    "compatibility",
}
MAXIMUM_NAME_LENGTH = 64
MAXIMUM_DESCRIPTION_LENGTH = 1024
KEBAB_CASE_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

# NOTE: the skill must describe the text, never the reader (see README).
READER_DESCRIBING_PATTERN = re.compile(
    r"autis|asperger|neurodiver|neurotyp|adhd|disabilit|diagnos|accessib",
    re.IGNORECASE,
)


def read_frontmatter(skill_file):
    lines = skill_file.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        return None
    try:
        closing_line_number = lines.index("---", 1)
    except ValueError:
        return None
    value_by_key = {}
    for line in lines[1:closing_line_number]:
        key_match = re.match(r"^([A-Za-z-]+):\s*(.*)$", line)
        if key_match:
            value_by_key[key_match.group(1)] = key_match.group(2).strip()
    return value_by_key


def check_frontmatter(skill_directory):
    skill_file = skill_directory / "SKILL.md"
    if not skill_file.is_file():
        return [f"{skill_directory}: SKILL.md is missing"]
    value_by_key = read_frontmatter(skill_file)
    if value_by_key is None:
        return [f"{skill_file}: frontmatter block is missing or not closed"]

    problems = []
    unknown_keys = sorted(set(value_by_key) - ALLOWED_FRONTMATTER_KEYS)
    if unknown_keys:
        problems.append(f"{skill_file}: unknown frontmatter keys {unknown_keys}")

    skill_name = value_by_key.get("name", "")
    if skill_name != skill_directory.name:
        problems.append(
            f"{skill_file}: name '{skill_name}' differs from folder '{skill_directory.name}'"
        )
    if not KEBAB_CASE_PATTERN.match(skill_name) or len(skill_name) > MAXIMUM_NAME_LENGTH:
        problems.append(f"{skill_file}: name must be kebab-case, at most {MAXIMUM_NAME_LENGTH} characters")

    description = value_by_key.get("description", "")
    if not description:
        problems.append(f"{skill_file}: description is empty")
    if len(description) > MAXIMUM_DESCRIPTION_LENGTH:
        problems.append(
            f"{skill_file}: description has {len(description)} characters, "
            f"maximum is {MAXIMUM_DESCRIPTION_LENGTH}"
        )
    return problems


def check_reader_describing_wording(skill_directory):
    problems = []
    for text_file in sorted(skill_directory.rglob("*")):
        if not text_file.is_file():
            continue
        if READER_DESCRIBING_PATTERN.search(str(text_file.relative_to(SKILLS_DIRECTORY))):
            problems.append(f"{text_file}: reader-describing wording in the file path")
        file_lines = text_file.read_text(encoding="utf-8").splitlines()
        for line_number, line in enumerate(file_lines, start=1):
            wording_match = READER_DESCRIBING_PATTERN.search(line)
            if wording_match:
                problems.append(
                    f"{text_file}:{line_number}: reader-describing wording "
                    f"'{wording_match.group(0)}'"
                )
    return problems


def check_test_cases(skill_directory):
    evals_directory = skill_directory / "evals"
    if not evals_directory.is_dir():
        return [f"{skill_directory}: evals/ is missing"]
    problems = []
    case_directories = sorted(path for path in evals_directory.iterdir() if path.is_dir())
    if not case_directories:
        problems.append(f"{evals_directory}: no test cases")
    for case_directory in case_directories:
        for required_file_name in ("prompt.md", "case.yaml"):
            if not (case_directory / required_file_name).is_file():
                problems.append(f"{case_directory}: {required_file_name} is missing")
        if not list((case_directory / "graders").glob("*.md")):
            problems.append(f"{case_directory}: graders/ has no assertion file")
    return problems


def main():
    skill_directories = sorted(path for path in SKILLS_DIRECTORY.iterdir() if path.is_dir())
    if not skill_directories:
        print(f"{SKILLS_DIRECTORY}: no skill folder found")
        return 1

    problems = []
    for skill_directory in skill_directories:
        problems += check_frontmatter(skill_directory)
        problems += check_reader_describing_wording(skill_directory)
        problems += check_test_cases(skill_directory)

    for problem in problems:
        print(problem)
    if problems:
        print(f"\n{len(problems)} problem(s) found")
        return 1
    print(f"OK: {len(skill_directories)} skill folder(s) checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
