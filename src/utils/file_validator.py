"""File validation module."""

from pathlib import Path


ALLOWED_EXTENSIONS = {".pdf", ".docx"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB


def validate_resume_file(file_path):
    """Validate resume file format, size and readability."""

    path = Path(file_path)

    if not path.exists():
        return False, "File does not exist."

    if not path.is_file():
        return False, "Path is not a file."

    if path.suffix.lower() not in ALLOWED_EXTENSIONS:
        return False, "Only PDF and DOCX files are supported."

    if path.stat().st_size == 0:
        return False, "File is empty."

    if path.stat().st_size > MAX_FILE_SIZE:
        return False, "File size exceeds 5 MB."

    try:
        with open(path, "rb") as file:
            file.read(1)

    except OSError:
        return False, "File is not readable."

    return True, "File is valid."
