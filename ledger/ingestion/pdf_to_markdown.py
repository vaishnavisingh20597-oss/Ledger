from pathlib import Path

import pymupdf4llm


def convert_pdf(pdf_path, output_dir="data/markdown"):
    """Convert a PDF into a Markdown file and return the path of the new file."""
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    markdown = pymupdf4llm.to_markdown(str(pdf_path))
    markdown_path = output_dir / f"{pdf_path.stem}.md"
    markdown_path.write_text(markdown, encoding="utf-8")
    return markdown_path