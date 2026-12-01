
import pymupdf


def extract_resume_text(pdf_bytes: bytes) -> str:
    """Extract readable text from an uploaded PDF resume."""

    # Open the PDF directly from memory without saving it.
    with pymupdf.open(stream=pdf_bytes, filetype="pdf") as document:

        # Extract text from every page.
        pages = [page.get_text() for page in document]

    # Combine all pages into a single string.
    return "\n".join(pages).strip()
