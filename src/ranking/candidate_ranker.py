
"""Candidate ranking module for resume screening."""


def rank_candidates(
    candidates,
    semantic_weight=0.5,
    skill_weight=0.5
):
    """Rank candidates using configurable matching indicators.

    The matching indicator is experimental and is not a
    prediction of job performance or hiring success.
    """

    if semantic_weight < 0 or skill_weight < 0:
        raise ValueError("Weights cannot be negative.")

    total_weight = semantic_weight + skill_weight

    if total_weight == 0:
        raise ValueError("At least one weight must be positive.")

    ranked_candidates = []

    for candidate in candidates:
        semantic_score = candidate["semantic_similarity"]
        skill_score = candidate["skill_analysis"]["skill_coverage"]

        if not 0 <= semantic_score <= 100:
            raise ValueError("Semantic similarity must be between 0 and 100.")

        if not 0 <= skill_score <= 100:
            raise ValueError("Skill coverage must be between 0 and 100.")

        matching_indicator = (
            semantic_score * semantic_weight
            + skill_score * skill_weight
        ) / total_weight

        ranked_candidate = candidate.copy()
        ranked_candidate["matching_indicator"] = round(
            matching_indicator, 2
        )

        ranked_candidates.append(ranked_candidate)

    ranked_candidates.sort(
        key=lambda item: item["matching_indicator"],
        reverse=True
    )

    for position, candidate in enumerate(ranked_candidates, start=1):
        candidate["rank"] = position

    return ranked_candidates
