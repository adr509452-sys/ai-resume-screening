"""Unified resume extraction module."""

from pathlib import Path

from src.extraction.pdf_extractor import extract_text_from_pdf
from src.extraction.docx_extractor import extract_text_from_docx
from src.utils.file_validator import validate_resume_file


def extract_resume(file_path):
    """Validate and extract text from PDF or DOCX resume."""

    is_valid, message = validate_resume_file(file_path)

    if not is_valid:
        raise ValueError(message)

    path = Path(file_path)
    extension = path.suffix.lower()

    if extension == ".pdf":
        return extract_text_from_pdf(path)

    elif extension == ".docx":
        return extract_text_from_docx(path)

    raise ValueError("Unsupported file format.")
