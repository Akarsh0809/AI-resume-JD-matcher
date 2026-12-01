
import pytest

from src.matcher import (
    calculate_match_score,
    calculate_skill_coverage
)


def test_identical_text():
    """Identical documents should have 100% text similarity."""

    text = "Python SQL Machine Learning"

    assert calculate_match_score(text, text) == 100.0


def test_unrelated_text():
    """Unrelated documents should have zero similarity."""

    assert calculate_match_score("Python", "Cooking") == 0.0


def test_empty_input():
    """Empty documents should return zero without crashing."""

    assert calculate_match_score("", "Python") == 0.0


def test_full_skill_coverage():
    """All matched skills should produce 100% coverage."""

    results = [
        {"priority": "required", "status": "matched"},
        {"priority": "preferred", "status": "matched"}
    ]

    assert calculate_skill_coverage(results) == 100.0


def test_weighted_skill_coverage():
    """Required skills should carry more weight."""

    results = [
        {"priority": "required", "status": "matched"},
        {"priority": "preferred", "status": "not_found"}
    ]

    assert calculate_skill_coverage(results) == pytest.approx(
        66.67
    )


def test_partial_match():
    """Partial matches should receive half credit."""

    results = [
        {"priority": "required", "status": "partial"}
    ]

    assert calculate_skill_coverage(results) == 50.0


def test_no_requirements():
    """An empty requirement list should return zero."""

    assert calculate_skill_coverage([]) == 0.0
