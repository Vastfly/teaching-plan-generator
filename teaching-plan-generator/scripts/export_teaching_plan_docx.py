#!/usr/bin/env python3
"""Export Teaching Plan Generator JSON to a formatted .docx file."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt


SECTION_RE = re.compile(r"^(一|二|三|四|五|六|七|八|九|十)、")
SUBSECTION_RE = re.compile(r"^\d+[.．、]")
TABLE_SEPARATOR_RE = re.compile(r"^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?$")


Block = tuple[str, str | list[list[str]]]


def set_run_font(run, east_asia: str, size_pt: int, bold: bool = False) -> None:
    run.font.name = east_asia
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east_asia)
    run.font.size = Pt(size_pt)
    run.bold = bold


def set_paragraph_format(paragraph) -> None:
    fmt = paragraph.paragraph_format
    fmt.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    fmt.space_before = Pt(6)
    fmt.space_after = Pt(6)


def ensure_style(document: Document, name: str, font: str, size_pt: int, bold: bool) -> None:
    style = document.styles[name]
    style.font.name = font
    style._element.rPr.rFonts.set(qn("w:eastAsia"), font)
    style.font.size = Pt(size_pt)
    style.font.bold = bold
    if style.type == WD_STYLE_TYPE.PARAGRAPH:
        fmt = style.paragraph_format
        fmt.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        fmt.space_before = Pt(6)
        fmt.space_after = Pt(6)


def add_toc(paragraph) -> None:
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = 'TOC \\o "1-2" \\h \\z \\u'
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.extend([fld_begin, instr, fld_sep, fld_end])


def add_paragraph(document: Document, text: str, style: str | None = None) -> None:
    paragraph = document.add_paragraph(style=style)
    set_paragraph_format(paragraph)
    run = paragraph.add_run(text)
    if style == "Heading 1":
        set_run_font(run, "黑体", 16, True)
    elif style == "Heading 2":
        set_run_font(run, "黑体", 14, True)
    elif style == "Title":
        set_run_font(run, "黑体", 16, True)
    else:
        set_run_font(run, "宋体", 12, False)


def split_table_row(line: str) -> list[str]:
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|"):
        text = text[:-1]
    return [cell.strip().replace("<br>", "\n") for cell in text.split("|")]


def is_table_line(line: str) -> bool:
    text = line.strip()
    return text.startswith("|") and text.endswith("|") and text.count("|") >= 2


def add_table(document: Document, rows: list[list[str]]) -> None:
    if not rows:
        return

    col_count = max(len(row) for row in rows)
    table = document.add_table(rows=len(rows), cols=col_count)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"

    for row_index, row in enumerate(rows):
        for col_index in range(col_count):
            cell = table.cell(row_index, col_index)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            text = row[col_index] if col_index < len(row) else ""
            paragraph = cell.paragraphs[0]
            set_paragraph_format(paragraph)
            run = paragraph.add_run(text)
            set_run_font(run, "宋体", 11, row_index == 0)


def content_blocks(content: str) -> list[Block]:
    blocks: list[Block] = []
    lines = content.splitlines()
    i = 0

    while i < len(lines):
        text = lines[i].strip()
        if not text:
            i += 1
            continue

        if is_table_line(text):
            rows: list[list[str]] = []
            while i < len(lines) and is_table_line(lines[i].strip()):
                table_line = lines[i].strip()
                if not TABLE_SEPARATOR_RE.match(table_line):
                    rows.append(split_table_row(table_line))
                i += 1
            blocks.append(("table", rows))
            continue

        if text.startswith("# "):
            blocks.append(("title", text[2:].strip()))
        elif text.startswith("## "):
            blocks.append(("h1", text[3:].strip()))
        elif text.startswith("### "):
            blocks.append(("h2", text[4:].strip()))
        elif SECTION_RE.match(text):
            blocks.append(("h1", text))
        elif SUBSECTION_RE.match(text):
            blocks.append(("h2", text))
        else:
            blocks.append(("body", text))
        i += 1

    return blocks


def export_docx(input_path: Path, output_path: Path) -> None:
    data = json.loads(input_path.read_text(encoding="utf-8"))
    content = data.get("word_document_content", "")
    if not isinstance(content, str) or not content.strip():
        raise ValueError("word_document_content must be a non-empty string")

    document = Document()
    ensure_style(document, "Normal", "宋体", 12, False)
    ensure_style(document, "Heading 1", "黑体", 16, True)
    ensure_style(document, "Heading 2", "黑体", 14, True)
    ensure_style(document, "Title", "黑体", 16, True)

    title = data.get("title") or "AI家教备课教案"
    add_paragraph(document, str(title), "Title")

    meta = (
        f"科目：{data.get('subject', '')}    年级：{data.get('grade', '')}    "
        f"授课时长：{data.get('duration', '')}    学生水平：{data.get('student_level', '')}"
    )
    add_paragraph(document, meta)

    add_paragraph(document, "目录", "Heading 1")
    toc_paragraph = document.add_paragraph()
    set_paragraph_format(toc_paragraph)
    add_toc(toc_paragraph)
    document.add_page_break()

    for kind, value in content_blocks(content):
        if kind == "title":
            continue
        if kind == "h1":
            add_paragraph(document, str(value), "Heading 1")
        elif kind == "h2":
            add_paragraph(document, str(value), "Heading 2")
        elif kind == "table":
            add_table(document, value)  # type: ignore[arg-type]
        else:
            add_paragraph(document, str(value))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    document.save(output_path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path, help="Input JSON path")
    parser.add_argument("--output", required=True, type=Path, help="Output .docx path")
    args = parser.parse_args()
    export_docx(args.input, args.output)


if __name__ == "__main__":
    main()
