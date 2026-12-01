
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.skill_extractor import extract_requirements
from src.retriever import retrieve_evidence
from src.evaluator import evaluate_requirements


def calculate_match_score(
    resume_text: str, job_description: str
) -> float:
    """Calculate traditional TF-IDF text similarity."""

    if not resume_text.strip() or not job_description.strip():
        return 0.0

    vectorizer = TfidfVectorizer(stop_words="english")

    try:
        vectors = vectorizer.fit_transform(
            [resume_text, job_description]
        )
    except ValueError:
        return 0.0

    similarity = cosine_similarity(
        vectors[0:1], vectors[1:2]
    )[0][0]

    return round(float(similarity) * 100, 2)


def analyze_resume(
    resume_text: str, job_description: str
) -> list[dict]:
    """Execute the complete evidence-based matching pipeline."""

    # Step 1: Extract requirements from the job description.
    requirements = extract_requirements(job_description)

    # Step 2: Retrieve resume evidence for each requirement.
    for requirement in requirements:
        requirement["resume_evidence"] = retrieve_evidence(
            resume_text, requirement["skill"]
        )

    # Step 3: Ask Gemini to evaluate the retrieved evidence.
    evaluations = evaluate_requirements(requirements)

    # Organize evaluations by skill name for easy lookup.
    evaluation_lookup = {
        item["skill"].casefold(): item
        for item in evaluations
    }

    results = []

    # Step 4: Validate results against the original evidence.
    for requirement in requirements:

        result = evaluation_lookup.get(
            requirement["skill"].casefold()
        )

        # Do not silently ignore missing evaluations.
        if result is None:
            raise ValueError("A requirement was not evaluated.")

        result["priority"] = requirement["priority"]

        evidence = result["evidence"].strip()

        # Confirm that quoted evidence actually exists.
        valid_evidence = bool(evidence) and any(
            evidence.casefold() in line.casefold()
            for line in requirement["resume_evidence"]
        )

        # Reject unsupported positive evaluations.
        if result["status"] in ("matched", "partial"):
            if not valid_evidence:
                result["status"] = "not_found"
                result["evidence"] = ""
                result["reason"] = "Supporting evidence could not be verified."

        if result["status"] == "not_found":
            result["evidence"] = ""

        results.append(result)

    return results


def calculate_skill_coverage(results: list[dict]) -> float:
    """Calculate weighted skill coverage."""

    earned_score = 0
    maximum_score = 0

    for result in results:

        # Required skills receive twice the weight.
        weight = 2 if result["priority"] == "required" else 1

        maximum_score += weight

        # Award full or partial credit based on status.
        if result["status"] == "matched":
            earned_score += weight

        elif result["status"] == "partial":
            earned_score += weight * 0.5

    # Prevent division by zero.
    if maximum_score == 0:
        return 0.0

    return round((earned_score / maximum_score) * 100, 2)
