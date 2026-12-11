
"""Candidate shortlisting module."""


def shortlist_candidates(candidates, threshold=40.0):
    """Filter candidates using a configurable matching threshold.

    Shortlisting is a review aid, not an automated hiring decision.
    """

    if not 0 <= threshold <= 100:
        raise ValueError("Threshold must be between 0 and 100.")

    shortlisted = []
    not_shortlisted = []

    for candidate in candidates:
        score = candidate.get("matching_indicator")

        if score is None or not 0 <= score <= 100:
            raise ValueError(
                "Each candidate must have a valid matching_indicator."
            )

        if score >= threshold:
            shortlisted.append(candidate)
        else:
            not_shortlisted.append(candidate)

    return {
        "threshold": threshold,
        "shortlisted": shortlisted,
        "not_shortlisted": not_shortlisted,
        "total_shortlisted": len(shortlisted),
        "total_not_shortlisted": len(not_shortlisted),
    }
