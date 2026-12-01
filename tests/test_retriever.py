
from src.retriever import retrieve_evidence


def test_exact_keyword_retrieval():
    """Verify that exact technical keywords are retrieved."""

    resume = """
    Developed Python applications.
    Built ETL/ELT data pipelines.
    Created Power BI dashboards.
    """

    results = retrieve_evidence(resume, "ETL/ELT", top_k=1)

    assert "ETL/ELT" in results[0]


def test_semantic_retrieval():
    """Verify retrieval of semantically related evidence."""

    resume = """
    Built automated data pipelines.
    Designed website layouts.
    Managed employee schedules.
    """

    results = retrieve_evidence(
        resume, "Data integration", top_k=1
    )

    assert "data pipelines" in results[0]


def test_empty_resume():
    """An empty resume should return no evidence."""

    assert retrieve_evidence("", "Python") == []


def test_top_k_limit():
    """Verify that retrieval respects the requested limit."""

    resume = "Python\nSQL\nAWS\nDocker\nJava"

    results = retrieve_evidence(resume, "Python", top_k=2)

    assert len(results) == 2


def test_duplicate_evidence():
    """Verify that duplicate evidence is removed."""

    resume = "Python development\nPython development"

    results = retrieve_evidence(resume, "Python")

    assert len(results) == 1
