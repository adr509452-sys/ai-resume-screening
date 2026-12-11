"""Resume processing pipeline."""

from pathlib import Path

from src.extraction.resume_extractor import extract_resume
from src.nlp.skill_extractor import extract_skills


def process_resume(file_path):
    """Extract resume text and identify skills."""

    path = Path(file_path)

    # Extract resume text
    resume_text = extract_resume(path)

    if not resume_text.strip():
        raise ValueError("No readable text found in resume.")

    # Extract skills
    skills = extract_skills(resume_text)

    return {
        "file_name": path.name,
        "resume_text": resume_text,
        "skills": skills,
        "total_skills": len(skills),
    }
