
import pytest
import pymupdf

from src.extraction.resume_extractor import extract_resume
from src.extraction import pdf_extractor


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


def test_pdf_page_limit(tmp_path, monkeypatch):
    resume = tmp_path / "large.pdf"

    document = pymupdf.open()
    document.new_page()
    document.new_page()
    document.save(resume)
    document.close()

    monkeypatch.setattr(pdf_extractor, "MAX_PDF_PAGES", 1)

    with pytest.raises(RuntimeError, match="maximum limit"):
        pdf_extractor.extract_text_from_pdf(resume)


def test_pdf_ocr_timeout(tmp_path, monkeypatch):
    resume = tmp_path / "scanned.pdf"

    document = pymupdf.open()
    document.new_page()
    document.save(resume)
    document.close()

    def simulate_ocr_timeout(*args, **kwargs):
        raise RuntimeError("OCR timed out")

    monkeypatch.setattr(
        pdf_extractor.pytesseract,
        "image_to_string",
        simulate_ocr_timeout
    )

    with pytest.raises(RuntimeError, match="OCR timed out"):
        pdf_extractor.extract_text_from_pdf(resume)
from docx import Document
from src.extraction import docx_extractor


def test_valid_docx_extraction(tmp_path):
    resume = tmp_path / "resume.docx"

    document = Document()
    document.add_paragraph("Python Developer")
    document.save(resume)

    result = docx_extractor.extract_text_from_docx(resume)

    assert "Python Developer" in result


def test_docx_item_limit(tmp_path, monkeypatch):
    resume = tmp_path / "large.docx"

    document = Document()
    document.add_paragraph("Python")
    document.add_paragraph("Django")
    document.save(resume)

    monkeypatch.setattr(docx_extractor, "MAX_DOCX_ITEMS", 1)

    with pytest.raises(RuntimeError, match="too many text elements"):
        docx_extractor.extract_text_from_docx(resume)


def test_docx_text_limit(tmp_path, monkeypatch):
    resume = tmp_path / "large_text.docx"

    document = Document()
    document.add_paragraph("Python Developer")
    document.save(resume)

    monkeypatch.setattr(docx_extractor, "MAX_DOCX_TEXT_CHARS", 5)

    with pytest.raises(RuntimeError, match="exceeds the allowed limit"):
        docx_extractor.extract_text_from_docx(resume)