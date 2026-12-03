#!/usr/bin/env python3
"""Build topic-specific worksheet pages from the question tree.

Reads _data/worksheet_topics.yml and, for each chapter, assembles
.build/worksheets/chapter-<n>/index.md from the questions it lists (published
at /worksheets/chapter-<n>/; see compose.BUILD_DIR). There is no
worksheets/ landing page -- the site links each chapter directly. Questions come
straight out of src/ via scripts/compose.py -- the same route
scripts/build_exam_pages.py takes -- so a worksheet and an exam page render an
identical question identically, and no generated page is ever parsed to recover
its contents.

Problem IDs are <term>-<exam>/q<NN>, e.g. sp26-mt1/q02, which is also that
question's path: src/sp26-mt1/q02/. Every entry must be such an id; the
old {id, pdf} form for PDF-only mock problems is gone, and is rejected rather
than silently skipped.

No third-party dependencies: the YAML subset used by worksheet_topics.yml
is parsed directly, so CI needs nothing but Python.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import compose  # noqa: E402
import miniyaml  # noqa: E402
from generate_exam_markdown import (  # noqa: E402
    EXAM_NAV_HTML,
)

TOPICS_YML = REPO_ROOT / "_data" / "worksheet_topics.yml"
WORKSHEETS_DIR = compose.WORKSHEETS_DIR


# ===> Topic file <=== #

def load_topics() -> list[dict]:
    """Chapters from _data/worksheet_topics.yml, shape-checked."""
    chapters = miniyaml.load_file(TOPICS_YML)
    if not isinstance(chapters, list):
        raise SystemExit(f"{TOPICS_YML.name}: expected a list of chapters")
    for chapter in chapters:
        if not isinstance(chapter, dict) or not isinstance(chapter.get("chapter"), int):
            raise SystemExit(f"{TOPICS_YML.name}: every entry needs a numeric 'chapter', got {chapter!r}")
        chapter.setdefault("name", "")
        chapter.setdefault("summary", "")
        problems = chapter.get("problems") or []
        if not isinstance(problems, list):
            raise SystemExit(f"{TOPICS_YML.name}: chapter {chapter['chapter']}: 'problems' must be a list")
        for entry in problems:
            if not isinstance(entry, str):
                raise SystemExit(
                    f"{TOPICS_YML.name}: chapter {chapter['chapter']}: every problem must be "
                    f"a question id like sp26-mt1/q02, got {entry!r}"
                )
        chapter["problems"] = problems
    return chapters


# ===> Labels <=== #

def exam_label_for(exam_dir: str) -> str:
    term, _, exam = exam_dir.partition("-")
    exam_display = {"mt1": "MT1", "mt2": "MT2", "final": "Final"}.get(exam, exam.upper())
    return f"{term.upper()} {exam_display}"


# ===> Page assembly <=== #

def build_chapter_page(chapter: dict, exam_titles: dict[str, str]) -> str:
    title = f"Chapter {chapter['chapter']}: {chapter['name']}"
    sections: list[str] = []
    toc_lines: list[str] = ["## Problems", ""]
    page_dir = WORKSHEETS_DIR / f"chapter-{chapter['chapter']}"
    copied: set[Path] = set()

    for entry in chapter["problems"]:
        question = compose.read_question(entry)
        label = exam_label_for(question.exam)
        number = question.number
        heading_line, anchor = compose.render_heading(
            question, f"{label} · Problem {number}", exam_titles[question.exam]
        )
        toc_lines.append(f"- [{label} · Problem {number}](#{anchor})")
        source_note = (
            f'<p class="worksheet-source">From '
            f'<a href="/exams/{question.exam}/">{label}</a></p>'
        )
        rendered = compose.emit_question(
            question, page_dir, heading_line, note=source_note, copied_to=copied
        )
        sections.append(f"{rendered.rstrip()}\n\n---\n")
    compose.prune_images(page_dir, copied)

    parts = [
        "---",
        "layout: exam",
        "mathjax: true",
        f'title: "{title}"',
        f'description: "Practice problems for {title}."',
        "nav_exclude: true",
        "hide_footer_hr: true",
        "---",
        "",
        "{% raw %}",
        "",
        EXAM_NAV_HTML,
        "",
        f"# {title}",
        "",
    ]
    if chapter["summary"]:
        parts.extend([f"*Topics: {chapter['summary']}*", ""])
    parts.extend(
        [
            "Problems below are collected from past exams; each links back to its "
            "full exam. Solutions are in the dropdowns.",
            "",
            "\n".join(toc_lines),
            "",
            "---",
            "",
        ]
    )
    parts.extend(sections)
    parts.extend(["{% endraw %}", ""])
    return "\n".join(parts)


def build_practice_worksheet(manifest: Path) -> None:
    source = manifest.parent
    page_dir = WORKSHEETS_DIR / source.name
    worksheet = miniyaml.load_file(manifest)
    title = worksheet["title"]
    contents = []
    problems = []
    copied = set()
    display_number = 0
    for section in worksheet["sections"]:
        name = section["name"]
        problems.append(f"## {name}")
        links = []
        for number in section["problems"]:
            question = compose.read_question(f"{source.name}/{compose.question_filename(number)}")
            display_number += 1
            heading, anchor = compose.render_heading(
                question, f"Problem {display_number}", title, display_number=display_number
            )
            links.append(f"[{display_number}](#{anchor})")
            rendered = compose.emit_question(
                question, page_dir, heading, copied_to=copied, namespace_images=False
            )
            problems.extend([rendered, "---"])
        contents.append(f"- [{name}](#{compose.heading_anchor(name)}) · " + ", ".join(links))

    compose.prune_images(page_dir, copied)
    parts = [
        f"---\nlayout: exam\nmathjax: true\ntitle: {title}\nnav_exclude: true\n---",
        "{% raw %}", EXAM_NAV_HTML, f"# {title}",
        (source / "intro.md").read_text().strip(), "\n".join(contents), "---",
        *problems, (source / "credit.md").read_text().strip(), EXAM_NAV_HTML, "{% endraw %}",
    ]
    compose.write_if_changed(page_dir / "index.md", "\n\n".join(parts) + "\n")


def main() -> int:
    chapters = load_topics()
    if not chapters:
        raise SystemExit("worksheet_topics.yml defines no chapters")
    exam_titles = {entry["id"]: compose.exam_title(entry) for entry in compose.load_registry()}
    for chapter in chapters:
        out = WORKSHEETS_DIR / f"chapter-{chapter['chapter']}" / "index.md"
        compose.write_if_changed(out, build_chapter_page(chapter, exam_titles))
        print(f"chapter-{chapter['chapter']}: {len(chapter['problems'])} problems")
    print(f"Wrote {len(chapters)} worksheets to {WORKSHEETS_DIR.relative_to(REPO_ROOT)}/")
    for manifest in sorted(compose.QUESTIONS_DIR.glob("*/worksheet.yml")):
        build_practice_worksheet(manifest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
