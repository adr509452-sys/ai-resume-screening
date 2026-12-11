"""Skill matching module for resume screening."""

from src.nlp.skill_extractor import extract_skills


def match_skills(resume_skills, job_description):
    """Compare resume skills with job requirements."""

    # Extract required skills from job description
    required_skills = set(extract_skills(job_description))

    # Convert resume skills into a set
    candidate_skills = set(resume_skills)

    # Find matched and missing skills
    matched_skills = candidate_skills & required_skills
    missing_skills = required_skills - candidate_skills

    # Calculate skill coverage
    total_required = len(required_skills)

    if total_required > 0:
        skill_coverage = (
            len(matched_skills) / total_required
        ) * 100
    else:
        skill_coverage = 0.0

    return {
        "required_skills": sorted(required_skills),
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "total_required": total_required,
        "total_matched": len(matched_skills),
        "skill_coverage": round(skill_coverage, 2),
    }
