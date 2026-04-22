"""Convert Markdown files into simple text-first PDFs.

This helper intentionally avoids external dependencies so it can run in the
repo's lightweight, markdown-first environment.
"""

from __future__ import annotations

import argparse
import re
import textwrap
from pathlib import Path
from typing import Iterable

LETTER_WIDTH = 612
LETTER_HEIGHT = 792
MARGIN_X = 54
MARGIN_Y = 54
FONT_SIZE = 11
LINE_HEIGHT = 14
WRAP_WIDTH = 88


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert a Markdown file into a simple text-style PDF."
    )
    parser.add_argument("input", type=Path, help="Path to the input Markdown file")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Path to the output PDF file. Defaults to the input stem with .pdf",
    )
    return parser.parse_args()


def convert_markdown_to_text(markdown: str) -> list[str]:
    lines: list[str] = []
    in_code_block = False

    for raw_line in markdown.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        stripped = raw_line.strip()

        if stripped.startswith("```"):
            in_code_block = not in_code_block
            if not in_code_block:
                lines.append("")
            continue

        if in_code_block:
            code_text = raw_line.rstrip()
            lines.append(f"    {code_text}" if code_text else "")
            continue

        if not stripped:
            if not lines or lines[-1] != "":
                lines.append("")
            continue

        if re.fullmatch(r"[-*_]{3,}", stripped):
            lines.extend(["-" * 40, ""])
            continue

        prefix = ""
        content = stripped

        if stripped.startswith("#"):
            content = stripped.lstrip("#").strip().upper()
        elif re.match(r"^[-*+]\s+", stripped):
            content = re.sub(r"^[-*+]\s+", "", stripped)
            prefix = "- "
        elif re.match(r"^\d+\.\s+", stripped):
            match = re.match(r"^(\d+\.)\s+(.*)$", stripped)
            assert match is not None
            prefix = f"{match.group(1)} "
            content = match.group(2)
        elif stripped.startswith(">"):
            content = stripped.lstrip(">").strip()
            prefix = "| "

        content = markdown_inline_to_text(content)

        wrapped = textwrap.wrap(
            f"{prefix}{content}" if prefix else content,
            width=WRAP_WIDTH,
            replace_whitespace=False,
            drop_whitespace=True,
            subsequent_indent=" " * len(prefix) if prefix else "",
        )
        lines.extend(wrapped or [""])

        if stripped.startswith("#"):
            lines.append("")

    while lines and lines[-1] == "":
        lines.pop()

    return lines


def markdown_inline_to_text(text: str) -> str:
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r"[Image: \1] (\2)", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"(\*\*|__)(.*?)\1", r"\2", text)
    text = re.sub(r"(\*|_)(.*?)\1", r"\2", text)
    return text


def paginate(lines: Iterable[str]) -> list[list[str]]:
    usable_height = LETTER_HEIGHT - (2 * MARGIN_Y)
    lines_per_page = max(1, usable_height // LINE_HEIGHT)

    pages: list[list[str]] = []
    current_page: list[str] = []

    for line in lines:
        current_page.append(line)
        if len(current_page) >= lines_per_page:
            pages.append(current_page)
            current_page = []

    if current_page or not pages:
        pages.append(current_page)

    return pages


def build_pdf(lines: list[str]) -> bytes:
    pages = paginate(lines)
    objects: list[bytes] = []

    def add_object(payload: bytes) -> int:
        objects.append(payload)
        return len(objects)

    font_object_id = add_object(
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"
    )

    page_ids: list[int] = []
    content_ids: list[int] = []

    for page_lines in pages:
        stream = build_content_stream(page_lines)
        content_id = add_object(
            f"<< /Length {len(stream)} >>\nstream\n".encode("ascii")
            + stream
            + b"\nendstream"
        )
        content_ids.append(content_id)
        page_ids.append(0)

    kids = " ".join(f"{page_id} 0 R" for page_id in page_ids)
    pages_object_id = add_object(
        f"<< /Type /Pages /Kids [{' '.join('0 0 R' for _ in page_ids)}] /Count {len(page_ids)} >>".encode(
            "ascii"
        )
    )

    for idx, content_id in enumerate(content_ids):
        page_object_id = add_object(
            (
                f"<< /Type /Page /Parent {pages_object_id} 0 R "
                f"/MediaBox [0 0 {LETTER_WIDTH} {LETTER_HEIGHT}] "
                f"/Resources << /Font << /F1 {font_object_id} 0 R >> >> "
                f"/Contents {content_id} 0 R >>"
            ).encode("ascii")
        )
        page_ids[idx] = page_object_id

    kids = " ".join(f"{page_id} 0 R" for page_id in page_ids)
    objects[pages_object_id - 1] = (
        f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>".encode("ascii")
    )

    catalog_object_id = add_object(
        f"<< /Type /Catalog /Pages {pages_object_id} 0 R >>".encode("ascii")
    )

    return assemble_pdf(objects, catalog_object_id)


def build_content_stream(lines: list[str]) -> bytes:
    start_y = LETTER_HEIGHT - MARGIN_Y - FONT_SIZE
    content = [
        "BT",
        f"/F1 {FONT_SIZE} Tf",
        f"{MARGIN_X} {start_y} Td",
    ]

    for index, line in enumerate(lines):
        escaped = escape_pdf_text(line)
        if index == 0:
            content.append(f"({escaped}) Tj")
        else:
            content.append(f"0 -{LINE_HEIGHT} Td")
            content.append(f"({escaped}) Tj")

    content.append("ET")
    return "\n".join(content).encode("latin-1", errors="replace")


def escape_pdf_text(text: str) -> str:
    safe = text.encode("latin-1", errors="replace").decode("latin-1")
    return safe.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def assemble_pdf(objects: list[bytes], catalog_object_id: int) -> bytes:
    header = b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"
    parts = [header]
    offsets = [0]
    cursor = len(header)

    for object_id, payload in enumerate(objects, start=1):
        obj = f"{object_id} 0 obj\n".encode("ascii") + payload + b"\nendobj\n"
        offsets.append(cursor)
        parts.append(obj)
        cursor += len(obj)

    xref_offset = cursor
    xref_lines = [f"0 {len(objects) + 1}", "0000000000 65535 f "]
    xref_lines.extend(f"{offset:010d} 00000 n " for offset in offsets[1:])
    xref = ("xref\n" + "\n".join(xref_lines) + "\n").encode("ascii")
    trailer = (
        f"trailer\n<< /Size {len(objects) + 1} /Root {catalog_object_id} 0 R >>\n"
        f"startxref\n{xref_offset}\n%%EOF\n"
    ).encode("ascii")

    parts.extend([xref, trailer])
    return b"".join(parts)


def convert_file(input_path: Path, output_path: Path) -> None:
    markdown = input_path.read_text(encoding="utf-8")
    lines = convert_markdown_to_text(markdown)
    pdf_bytes = build_pdf(lines)
    output_path.write_bytes(pdf_bytes)


def main() -> int:
    args = parse_args()
    input_path = args.input.resolve()
    output_path = (args.output or input_path.with_suffix(".pdf")).resolve()

    if input_path.suffix.lower() != ".md":
        raise SystemExit("Input file must be a .md file")

    convert_file(input_path, output_path)
    print(f"Wrote PDF to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
