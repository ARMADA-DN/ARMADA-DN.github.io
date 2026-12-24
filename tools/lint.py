#!/usr/bin/env python3
"""Static checks for the site, run from the repository root.

Checks the rules in docs/design.md and docs/adding-content.md that can be
checked without a browser or the network. Exits non-zero when any fails.

    python3 tools/lint.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

VOID = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "source",
    "track",
    "wbr",
    "path",
    "circle",
    "rect",
    "line",
    "polygon",
    "polyline",
    "ellipse",
    "stop",
}

# Presentation lives in the stylesheet: docs/design.md and the site rules.
PRESENTATION_ATTRS = {
    "style",
    "fill",
    "stroke",
    "stroke-width",
    "fill-opacity",
    "stop-color",
    "opacity",
    "align",
    "bgcolor",
    "border",
}

# Classes that come from outside styles.css and need no rule of their own.
EXTERNAL_CLASS = re.compile(r"^(pure-.*|fa[srb]?|fa-.*)$")

EXTERNAL_URL = re.compile(r"^(https?:|mailto:|#)")


class _Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, int]] = []
        self.errors: list[str] = []
        self.refs: list[tuple[str, int]] = []
        self.classes: set[str] = set()
        self.head: dict[str, str] = {}
        self._in_title = False
        self.title = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        line = self.getpos()[0]
        a = {k: (v or "") for k, v in attrs}
        if tag == "style":
            self.errors.append(f"line {line}: <style> element")
        for name in a:
            if name in PRESENTATION_ATTRS:
                self.errors.append(f"line {line}: presentation attribute {name} on <{tag}>")
        for name in ("href", "src"):
            if a.get(name) and not EXTERNAL_URL.match(a[name]):
                self.refs.append((a[name], line))
        self.classes.update(a.get("class", "").split())
        if tag == "meta":
            key = a.get("name") or a.get("property") or ("charset" if "charset" in a else "")
            if key:
                self.head[key] = a.get("content", a.get("charset", ""))
        if tag == "link" and a.get("rel") in ("canonical", "icon"):
            self.head[a["rel"]] = a.get("href", "")
        if tag == "title":
            self._in_title = True
        if tag not in VOID:
            self.stack.append((tag, line))

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.stack.pop()

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        if tag in VOID:
            return
        line = self.getpos()[0]
        if not self.stack or self.stack[-1][0] != tag:
            opened = (
                f"<{self.stack[-1][0]}> from line {self.stack[-1][1]}" if self.stack else "nothing"
            )
            self.errors.append(f"line {line}: </{tag}> closes {opened}")
            return
        self.stack.pop()

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data


def _check_page(path: Path, known_classes: set[str], titles: dict[str, str]) -> list[str]:
    page = _Page()
    page.feed(path.read_text(encoding="utf-8"))
    page.close()
    errors = list(page.errors)
    errors += [f"line {line}: <{tag}> never closed" for tag, line in page.stack]

    for ref, line in page.refs:
        if not ref.startswith("/"):
            errors.append(f"line {line}: {ref} is not root-relative")
        target = ref.split("#")[0].split("?")[0].lstrip("/")
        if target and not (ROOT / target).exists():
            errors.append(f"line {line}: {ref} does not exist")

    # The head pattern in docs/adding-content.md.
    for key in (
        "charset",
        "viewport",
        "description",
        "canonical",
        "icon",
        "og:title",
        "og:description",
        "og:url",
        "og:image",
    ):
        if not page.head.get(key):
            errors.append(f"head: no {key}")
    title = " ".join(page.title.split())
    if not title.startswith("ARMADA"):
        errors.append(f"head: title {title!r} does not start with ARMADA")
    if title in titles:
        errors.append(f"head: title {title!r} is also the title of {titles[title]}")
    titles[title] = str(path.relative_to(ROOT))

    for name in sorted(page.classes):
        if not EXTERNAL_CLASS.match(name) and name not in known_classes:
            errors.append(f"class {name!r} is not styled in styles.css or named in docs/design.md")
    return errors


def _check_css(css: str) -> list[str]:
    errors = []
    root_end = css.index("}", css.index(":root"))
    for match in re.finditer(r"#[0-9a-fA-F]{3,8}\b", css[root_end:]):
        line = css.count("\n", 0, root_end + match.start()) + 1
        errors.append(f"line {line}: hex value {match.group()} outside :root")
    defined = set(re.findall(r"(--[\w-]+)\s*:", css))
    for name in sorted(set(re.findall(r"var\((--[\w-]+)", css)) - defined):
        errors.append(f"custom property {name} is used but never defined")
    return errors


def _check_asset_table() -> list[str]:
    """Every tracked root entry is classified in the README's asset table,
    so the deploy decides on purpose whether it is published."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    listed = set()
    for row in readme.splitlines():
        cells = row.split("|")
        if len(cells) > 3 and cells[2].strip() in ("site", "doc"):
            listed.update(p.strip(" `/") for p in cells[1].split(","))
    tracked = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.split()
    roots = {path.split("/")[0] for path in tracked}
    return [
        f"{entry} is tracked but not in the README's asset table"
        for entry in sorted(roots - listed)
    ]


def main() -> int:
    css = (ROOT / "styles.css").read_text(encoding="utf-8")
    design = (ROOT / "docs" / "design.md").read_text(encoding="utf-8")
    known_classes = set(re.findall(r"\.([a-zA-Z][\w-]*)", css))
    known_classes |= set(re.findall(r"\.([a-zA-Z][\w-]*)", design))
    known_classes |= set(re.findall(r"`([a-zA-Z][\w-]*)`", design))
    for value in re.findall(r'class="([^"]+)"', design):
        known_classes.update(value.split())

    report: dict[str, list[str]] = {}
    titles: dict[str, str] = {}
    pages = sorted(ROOT.glob("*.html")) + sorted(ROOT.glob("blog/*.html"))
    for page in pages:
        report[str(page.relative_to(ROOT))] = _check_page(page, known_classes, titles)
    report["styles.css"] = _check_css(css)
    report["README.md"] = _check_asset_table()

    failed = 0
    for name, errors in report.items():
        for error in errors:
            print(f"{name}: {error}")
        failed += len(errors)
    print(f"{failed} problem(s) in {len(report)} file(s)" if failed else "lint: OK")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
