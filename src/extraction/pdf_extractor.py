
"""PDF text extraction with OCR support and resource limits."""

import io

import pymupdf
import pytesseract
from PIL import Image

from src.preprocessing.text_cleaner import clean_text


MAX_PDF_PAGES = 50
OCR_SCALE = 2
MAX_OCR_PIXELS = 15_000_000
OCR_TIMEOUT = 15


def extract_text_from_pdf(file_path):
    """Extract text from PDF, using OCR when necessary."""

    extracted_text = []

    try:
        with pymupdf.open(file_path) as pdf:

            if pdf.page_count > MAX_PDF_PAGES:
                raise ValueError(
                    f"PDF exceeds the maximum limit of {MAX_PDF_PAGES} pages."
                )

            for page in pdf:
                page_text = page.get_text().strip()

                if not page_text:
                    page_width = page.rect.width * OCR_SCALE
                    page_height = page.rect.height * OCR_SCALE

                    if page_width * page_height > MAX_OCR_PIXELS:
                        raise ValueError(
                            "PDF page is too large for OCR processing."
                        )

                    pix = page.get_pixmap(
                        matrix=pymupdf.Matrix(OCR_SCALE, OCR_SCALE),
                        alpha=False
                    )

                    image = Image.open(
                        io.BytesIO(pix.tobytes("png"))
                    )

                    page_text = pytesseract.image_to_string(
                        image,
                        lang="eng",
                        timeout=OCR_TIMEOUT
                    ).strip()

                extracted_text.append(page_text)

        return clean_text("\n".join(extracted_text))

    except Exception as error:
        raise RuntimeError(
            f"PDF extraction failed: {error}"
        ) from error
