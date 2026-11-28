#!/usr/bin/env python3
"""Builds docs/index.html from the page template and the interview prompts. --check only compares."""

import json
import sys
from pathlib import Path

DOCS_DIRECTORY = Path(__file__).resolve().parent.parent / "docs"
PAGE_FILE = DOCS_DIRECTORY / "index.html"
PLACEHOLDER = "/*PROMPTS*/"


def build_page():
    prompt_by_language = {
        language: (DOCS_DIRECTORY / "prompts" / f"interview.{language}.txt").read_text(encoding="utf-8")
        for language in ("pt-BR", "en")
    }
    for language, prompt in prompt_by_language.items():
        for field in ("[LANGUAGE]", "[LIMIT]"):
            if prompt.count(field) != 1:
                raise ValueError(f"interview.{language}.txt must contain {field} exactly once")
    template = (DOCS_DIRECTORY / "page-template.html").read_text(encoding="utf-8")
    if template.count(PLACEHOLDER) != 1:
        raise ValueError(f"page-template.html must contain {PLACEHOLDER} exactly once")
    prompts_json = json.dumps(prompt_by_language, ensure_ascii=False).replace("<", "\\u003c")
    return template.replace(PLACEHOLDER, prompts_json)


def main():
    page = build_page()
    if "--check" in sys.argv[1:]:
        if not PAGE_FILE.is_file() or PAGE_FILE.read_text(encoding="utf-8") != page:
            print("docs/index.html is out of date: run python3 scripts/build_page.py")
            return 1
        print("OK: docs/index.html is up to date")
        return 0
    PAGE_FILE.write_text(page, encoding="utf-8")
    print(f"wrote {PAGE_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
