from pathlib import Path

from pypdf import PdfReader


def read_pdf(path: Path) -> str:
    return "\n".join(page.extract_text() for page in PdfReader(path).pages)