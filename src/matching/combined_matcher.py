
"""Combined matching module for resume screening."""

from src.embeddings.semantic_matcher import SemanticMatcher
from src.matching.skill_matcher import match_skills


class CombinedMatcher:
    """Combine semantic similarity and skill coverage analysis."""

    def __init__(self, semantic_model=None):
        self.semantic_matcher = SemanticMatcher(
            model_name=semantic_model or
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    def analyze(self, resume_text, resume_skills, job_description):
        """Analyze resume against a job description."""

        if not resume_text.strip():
            raise ValueError("Resume text cannot be empty.")

        if not job_description.strip():
            raise ValueError("Job description cannot be empty.")

        skill_results = match_skills(
            resume_skills,
            job_description
        )

        semantic_similarity = (
            self.semantic_matcher.calculate_similarity(
                resume_text,
                job_description
            )
        )

        return {
            "semantic_similarity": round(
                semantic_similarity * 100, 2
            ),
            "skill_analysis": skill_results,
        }
