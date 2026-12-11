
"""PDF text extraction with OCR support."""

import pymupdf
import pytesseract
from PIL import Image
import io
from src.preprocessing.text_cleaner import clean_text


def extract_text_from_pdf(file_path):
    """Extract text from PDF, using OCR when necessary."""

    extracted_text = []

    try:
        with pymupdf.open(file_path) as pdf:
            for page in pdf:
                page_text = page.get_text().strip()

                if not page_text:
                    pix = page.get_pixmap(
                        matrix=pymupdf.Matrix(2, 2)
                    )

                    image = Image.open(
                        io.BytesIO(pix.tobytes("png"))
                    )

                    page_text = pytesseract.image_to_string(
                        image,
                        lang="eng"
                    ).strip()

                extracted_text.append(page_text)

        return clean_text("\n".join(extracted_text))

    except Exception as error:
        raise RuntimeError(
            f"PDF extraction failed: {error}"
        ) from error
