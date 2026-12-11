
import pytest

from src.utils.file_validator import validate_resume_file, MAX_FILE_SIZE


def test_valid_pdf_file(tmp_path):
    file = tmp_path / "resume.pdf"
    file.write_bytes(b"%PDF-1.4 sample")

    result = validate_resume_file(file)

    assert result == (True, "File is valid.")


def test_valid_docx_file(tmp_path):
    file = tmp_path / "resume.docx"
    file.write_bytes(b"sample docx data")

    result = validate_resume_file(file)

    assert result == (True, "File is valid.")


def test_empty_file(tmp_path):
    file = tmp_path / "empty.pdf"
    file.write_bytes(b"")

    result = validate_resume_file(file)

    assert result == (False, "File is empty.")


def test_unsupported_file(tmp_path):
    file = tmp_path / "resume.txt"
    file.write_text("sample")

    result = validate_resume_file(file)

    assert result == (False, "Only PDF and DOCX files are supported.")


def test_missing_file(tmp_path):
    file = tmp_path / "missing.pdf"

    result = validate_resume_file(file)

    assert result == (False, "File does not exist.")


def test_oversized_file(tmp_path):
    file = tmp_path / "large.pdf"
    file.write_bytes(b"x" * (MAX_FILE_SIZE + 1))

    result = validate_resume_file(file)

    assert result == (False, "File size exceeds 5 MB.")
