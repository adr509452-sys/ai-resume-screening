
"""Secure resume file validation module."""

from pathlib import Path
import zipfile


ALLOWED_EXTENSIONS = {".pdf", ".docx"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB
MAX_DOCX_UNCOMPRESSED_SIZE = 25 * 1024 * 1024  # 25 MB
MAX_DOCX_FILES = 1000


def validate_resume_file(file_path):
    """Validate resume format, size and basic file structure."""

    path = Path(file_path)

    if not path.exists():
        return False, "File does not exist."

    if not path.is_file():
        return False, "Path is not a file."

    if path.suffix.lower() not in ALLOWED_EXTENSIONS:
        return False, "Only PDF and DOCX files are supported."

    try:
        file_size = path.stat().st_size

        if file_size == 0:
            return False, "File is empty."

        if file_size > MAX_FILE_SIZE:
            return False, "File size exceeds 5 MB."

        if path.suffix.lower() == ".pdf":
            with path.open("rb") as file:
                header = file.read(1024)

            if b"%PDF-" not in header:
                return False, "Invalid PDF file format."

        elif path.suffix.lower() == ".docx":
            if not zipfile.is_zipfile(path):
                return False, "Invalid DOCX file format."

            with zipfile.ZipFile(path, "r") as archive:
                files = archive.infolist()

                if len(files) > MAX_DOCX_FILES:
                    return False, "DOCX contains too many files."

                total_size = sum(item.file_size for item in files)

                if total_size > MAX_DOCX_UNCOMPRESSED_SIZE:
                    return False, "DOCX uncompressed size exceeds limit."

                required_files = {
                    "[Content_Types].xml",
                    "word/document.xml",
                }

                if not required_files.issubset(archive.namelist()):
                    return False, "Invalid DOCX document structure."

                for name in required_files:
                    if archive.getinfo(name).file_size > 5 * 1024 * 1024:
                        return False, "DOCX document component is too large."

    except (OSError, zipfile.BadZipFile, zipfile.LargeZipFile):
        return False, "File could not be validated."

    return True, "File is valid."
