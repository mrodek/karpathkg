import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.md_to_pdf import build_pdf, convert_markdown_to_text, convert_file


def test_convert_markdown_to_text_preserves_core_content() -> None:
    markdown = """# Sample Title

This is a [link](https://example.com) with `code`.

- first item
- second item

```python
print("hello")
```
"""
    lines = convert_markdown_to_text(markdown)

    assert "SAMPLE TITLE" in lines
    assert any("link (https://example.com) with code." in line for line in lines)
    assert any(line.startswith("- first item") for line in lines)
    assert any("print(\"hello\")" in line for line in lines)


def test_build_pdf_has_pdf_header() -> None:
    pdf_bytes = build_pdf(["Hello world"])

    assert pdf_bytes.startswith(b"%PDF-1.4")
    assert b"Hello world" in pdf_bytes


def test_convert_file_writes_pdf(tmp_path: Path) -> None:
    input_path = tmp_path / "note.md"
    output_path = tmp_path / "note.pdf"
    input_path.write_text("# Heading\n\nBody text", encoding="utf-8")

    convert_file(input_path, output_path)

    assert output_path.exists()
    assert output_path.read_bytes().startswith(b"%PDF-1.4")
