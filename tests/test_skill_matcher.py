
from src.matching.skill_matcher import match_skills


def test_skill_matching():
    resume_skills = ["Python", "SQL", "Machine Learning"]

    job_description = """
    Requirements:
    - Python
    - SQL
    - Django
    - Machine Learning
    """

    result = match_skills(resume_skills, job_description)

    assert "Python" in result["matched_skills"]
    assert "SQL" in result["matched_skills"]
    assert "Machine Learning" in result["matched_skills"]
    assert "Django" in result["missing_skills"]
    assert result["total_required"] == 4
    assert result["total_matched"] == 3
    assert result["skill_coverage"] == 75.0
