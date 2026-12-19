#!/usr/bin/env python3
"""AURION GUARDIAN 001 — read-only local-link and HTML integrity checks.

Uses only the Python standard library. It does not modify repository files,
call external services, access secrets, or publish/deploy anything.
"""
from __future__ import annotations

import os
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".github", "node_modules", "vendor", ".venv", "__pycache__"}
HTML_EXTENSIONS = {".html", ".htm"}
ERRORS: list[str] = []
WARNINGS: list[str] = []
CHECKED_LINKS = 0


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.links: list[tuple[str, str, str | None]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        for key in ("id", "name"):
            value = values.get(key)
            if value:
                self.ids.add(value)
        for attr in ("href", "src"):
            value = values.get(attr)
            if value:
                self.links.append((value.strip(), tag, values.get("target")))


def html_files() -> list[Path]:
    found: list[Path] = []
    for current, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for filename in files:
            path = Path(current) / filename
            if path.suffix.lower() in HTML_EXTENSIONS:
                found.append(path)
    return sorted(found)


def relative_target(source: Path, raw_url: str) -> tuple[Path | None, str]:
    parsed = urlsplit(raw_url)
    if parsed.scheme or parsed.netloc:
        return None, ""
    raw_path = unquote(parsed.path)
    if not raw_path:
        target = source
    elif raw_path.startswith("/"):
        target = ROOT / raw_path.lstrip("/")
    else:
        target = source.parent / raw_path
    target = target.resolve()
    try:
        target.relative_to(ROOT)
    except ValueError:
        return target, parsed.fragment
    if raw_path.endswith("/") or (target.exists() and target.is_dir()):
        target = target / "index.html"
    return target, unquote(parsed.fragment)


def main() -> int:
    global CHECKED_LINKS
    pages = html_files()
    if not pages:
        print("ERROR: no HTML pages found.")
        return 1

    parsed_pages: dict[Path, PageParser] = {}
    for page in pages:
        parser = PageParser()
        try:
            parser.feed(page.read_text(encoding="utf-8"))
            parser.close()
        except (OSError, UnicodeError) as exc:
            ERRORS.append(f"{page.relative_to(ROOT)}: cannot parse UTF-8 HTML: {exc}")
            continue
        parsed_pages[page.resolve()] = parser

    for page, parser in parsed_pages.items():
        for raw_url, tag, target_attr in parser.links:
            CHECKED_LINKS += 1
            if raw_url.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
                if raw_url.startswith("#"):
                    fragment = unquote(raw_url[1:])
                    if fragment and fragment not in parser.ids:
                        ERRORS.append(f"{page.relative_to(ROOT)}: missing same-page anchor #{fragment}")
                continue
            if raw_url.startswith("//"):
                continue
            target, fragment = relative_target(page, raw_url)
            if target is None:
                continue
            try:
                target.relative_to(ROOT)
            except ValueError:
                ERRORS.append(f"{page.relative_to(ROOT)}: local {tag} URL escapes repository: {raw_url}")
                continue
            if not target.is_file():
                ERRORS.append(f"{page.relative_to(ROOT)}: broken local {tag} target: {raw_url}")
                continue
            if fragment and target.suffix.lower() in HTML_EXTENSIONS:
                target_parser = parsed_pages.get(target.resolve())
                if target_parser is None:
                    target_parser = PageParser()
                    try:
                        target_parser.feed(target.read_text(encoding="utf-8"))
                        target_parser.close()
                    except (OSError, UnicodeError):
                        WARNINGS.append(f"{target.relative_to(ROOT)}: fragment target could not be parsed")
                        continue
                if fragment not in target_parser.ids:
                    ERRORS.append(f"{page.relative_to(ROOT)}: missing target anchor in {target.relative_to(ROOT)}#{fragment}")
            if target_attr == "_blank":
                # Security recommendation only; do not fail legacy pages.
                pass

    print("# AURION GUARDIAN 001 — integrity report")
    print(f"- HTML pages inspected: {len(parsed_pages)}")
    print(f"- Local and same-page references inspected: {CHECKED_LINKS}")
    print(f"- Errors: {len(ERRORS)}")
    print(f"- Warnings: {len(WARNINGS)}")
    for item in ERRORS:
        print(f"\nERROR: {item}")
    for item in WARNINGS:
        print(f"\nWARNING: {item}")
    if ERRORS:
        print("\nResult: FAIL — human review required; no files were changed.")
        return 1
    print("\nResult: PASS — static integrity checks passed; this is not a security certification.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
