
from src import matcher


def test_reject_fabricated_evidence(monkeypatch):
    """Reject AI-generated evidence absent from the resume."""

    # Simulate a job requirement.
    monkeypatch.setattr(
        matcher,
        "extract_requirements",
        lambda text: [
            {"skill": "Python", "priority": "required"}
        ]
    )

    # Simulate retrieved resume evidence.
    monkeypatch.setattr(
        matcher,
        "retrieve_evidence",
        lambda resume, skill: ["Experienced in SQL."]
    )

    # Simulate an incorrect Gemini evaluation.
    monkeypatch.setattr(
        matcher,
        "evaluate_requirements",
        lambda requirements: [
            {
                "skill": "Python",
                "status": "matched",
                "evidence": "Developed Python applications.",
                "reason": "Candidate knows Python."
            }
        ]
    )

    # Execute the pipeline.
    results = matcher.analyze_resume(
        "Experienced in SQL.",
        "Python required."
    )

    # Confirm that fabricated evidence is rejected.
    assert results[0]["status"] == "not_found"
    assert results[0]["evidence"] == ""
