
import pytest

from src.ranking.candidate_ranker import rank_candidates


def test_candidate_ranking():
    candidates = [
        {
            "file_name": "candidate_a.pdf",
            "semantic_similarity": 80.0,
            "skill_analysis": {"skill_coverage": 60.0},
        },
        {
            "file_name": "candidate_b.pdf",
            "semantic_similarity": 90.0,
            "skill_analysis": {"skill_coverage": 80.0},
        },
    ]

    result = rank_candidates(candidates)

    assert len(result) == 2
    assert result[0]["file_name"] == "candidate_b.pdf"
    assert result[0]["rank"] == 1
    assert result[1]["rank"] == 2
    assert result[0]["matching_indicator"] == 85.0


def test_negative_weights_raise_error():
    with pytest.raises(ValueError):
        rank_candidates([], semantic_weight=-0.1)


def test_zero_weights_raise_error():
    with pytest.raises(ValueError):
        rank_candidates([], semantic_weight=0, skill_weight=0)
