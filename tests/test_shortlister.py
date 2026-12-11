
import pytest

from src.ranking.shortlister import shortlist_candidates


def test_shortlist_candidates():
    candidates = [
        {"file_name": "candidate_a.pdf", "matching_indicator": 80.0},
        {"file_name": "candidate_b.pdf", "matching_indicator": 30.0},
        {"file_name": "candidate_c.pdf", "matching_indicator": 50.0},
    ]

    result = shortlist_candidates(candidates, threshold=40.0)

    assert result["total_shortlisted"] == 2
    assert result["total_not_shortlisted"] == 1
    assert len(result["shortlisted"]) == 2
    assert len(result["not_shortlisted"]) == 1


def test_invalid_threshold_raises_error():
    with pytest.raises(ValueError):
        shortlist_candidates([], threshold=110.0)


def test_missing_matching_indicator_raises_error():
    candidates = [{"file_name": "candidate.pdf"}]

    with pytest.raises(ValueError):
        shortlist_candidates(candidates)

