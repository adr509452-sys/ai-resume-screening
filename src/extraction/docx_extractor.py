
"""DOCX text extraction module with resource limits."""

from docx import Document
from src.preprocessing.text_cleaner import clean_text


MAX_DOCX_ITEMS = 20_000
MAX_DOCX_TEXT_CHARS = 1_000_000


def extract_text_from_docx(file_path):
    """Extract and clean text from a DOCX file."""

    try:
        document = Document(file_path)

        extracted_text = []
        item_count = 0
        total_chars = 0

        def add_text(text):
            nonlocal item_count, total_chars

            if not text.strip():
                return

            item_count += 1
            total_chars += len(text)

            if item_count > MAX_DOCX_ITEMS:
                raise ValueError("DOCX contains too many text elements.")

            if total_chars > MAX_DOCX_TEXT_CHARS:
                raise ValueError("DOCX extracted text exceeds the allowed limit.")

            extracted_text.append(text)

        # Extract paragraphs
        for paragraph in document.paragraphs:
            add_text(paragraph.text)

        # Extract table content
        for table in document.tables:
            for row in table.rows:
                for cell in row.cells:
                    add_text(cell.text)

        return clean_text("\n".join(extracted_text))

    except Exception as error:
        raise RuntimeError(
            f"DOCX extraction failed: {error}"
        ) from error
