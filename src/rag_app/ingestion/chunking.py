from rag_app.core.config import settings
from rag_app.ingestion.loaders import read_pdf

HEADINGS = ["Product details", "Product description", "Return policy"]


def chunk_by_section(text: str, product_id: str) -> list[dict]:
    chunks = []
    current = None
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    product_name = lines[0]
    for line in lines:
        if line in HEADINGS:
            current = {
                "product_id": product_id,
                "section": line,
                "text": f"Product: {product_name}\n",
            }
            chunks.append(current)
        elif current:
            current["text"] += line + "\n"
    return chunks


def load_chunks() -> list[dict]:
    chunks = []
    for path in sorted(settings.pdf_dir.glob("*.pdf")):
        product_id = path.name.split("_")[0]
        chunks.extend(chunk_by_section(read_pdf(path), product_id))
    return chunks