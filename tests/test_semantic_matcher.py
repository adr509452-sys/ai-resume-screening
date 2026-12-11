from src.embeddings.semantic_matcher import SemanticMatcher


def test_semantic_similarity():
    matcher = SemanticMatcher()

    resume = "Python developer with machine learning experience"
    job = "Experienced in Python programming and ML"

    score = matcher.calculate_similarity(resume, job)

    print(f"\nSimilarity Score: {score:.4f}")

    assert 0.0 <= score <= 1.0
    assert score > 0.5
