"""DOCX text extraction module."""

from docx import Document
from src.preprocessing.text_cleaner import clean_text


def extract_text_from_docx(file_path):
    """Extract and clean text from a DOCX file."""

    try:
        document = Document(file_path)

        extracted_text = []

        # Extract paragraphs
        for paragraph in document.paragraphs:
            if paragraph.text.strip():
                extracted_text.append(paragraph.text)

        # Extract table content
        for table in document.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        extracted_text.append(cell.text)

        return clean_text("\n".join(extracted_text))

    except Exception as error:
        raise RuntimeError(
            f"DOCX extraction failed: {error}"
        ) from error
