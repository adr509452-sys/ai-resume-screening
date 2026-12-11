
"""Semantic similarity engine for resume and job description matching."""

from sentence_transformers import SentenceTransformer, util


class SemanticMatcher:
    """Calculate semantic similarity between two text documents."""

    def __init__(self, model_name="sentence-transformers/all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def calculate_similarity(self, resume_text, job_description):
        """Return semantic similarity as a score between 0 and 1."""

        if not resume_text.strip() or not job_description.strip():
            raise ValueError("Resume text and job description cannot be empty.")

        resume_embedding = self.model.encode(
            resume_text,
            convert_to_tensor=True
        )

        job_embedding = self.model.encode(
            job_description,
            convert_to_tensor=True
        )

        similarity = util.cos_sim(
            resume_embedding,
            job_embedding
        ).item()

        return max(0.0, min(1.0, similarity))
