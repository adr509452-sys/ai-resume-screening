
from pathlib import Path

import pytest

from src.extraction.resume_extractor import extract_resume


def test_unsupported_file_format(tmp_path):
    resume = tmp_path / "resume.txt"
    resume.write_text("Sample resume")

    with pytest.raises(ValueError, match="Only PDF and DOCX"):
        extract_resume(resume)


def test_missing_file(tmp_path):
    resume = tmp_path / "missing.pdf"

    with pytest.raises(ValueError, match="File does not exist"):
        extract_resume(resume)


def test_empty_pdf_file(tmp_path):
    resume = tmp_path / "empty.pdf"
    resume.write_bytes(b"")

    with pytest.raises(ValueError, match="File is empty"):
        extract_resume(resume)
