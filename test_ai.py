import json
from pathlib import Path

import pytest


TEST_CASES_FILE = Path(__file__).parent / "test_cases.json"


def load_test_cases():
    """Load and validate the Vietnamese clothing answer scenarios."""
    with TEST_CASES_FILE.open(encoding="utf-8") as file:
        cases = json.load(file)

    if not isinstance(cases, list):
        raise ValueError("test_cases.json must contain a list")

    for case in cases:
        for field in ("id", "question", "ai_output", "expected_keywords"):
            if field not in case:
                raise ValueError(f"Test case is missing required field: {field}")
        if not isinstance(case["expected_keywords"], list) or not case["expected_keywords"]:
            raise ValueError(f"{case['id']} must have at least one expected keyword")
        if not isinstance(case.get("forbidden_keywords", []), list):
            raise ValueError(f"{case['id']} forbidden_keywords must be a list")
    return cases


def evaluate_output(ai_output, expected_keywords, forbidden_keywords=None):
    """Check required and forbidden phrases in an AI response."""
    if not isinstance(ai_output, str) or not ai_output.strip():
        return "Wrong"

    output = ai_output.casefold()
    expected_keywords = expected_keywords or []
    forbidden_keywords = forbidden_keywords or []

    if any(not isinstance(term, str) or not term.strip() for term in expected_keywords):
        return "Wrong"
    if any(not isinstance(term, str) or not term.strip() for term in forbidden_keywords):
        return "Wrong"
    if not all(term.casefold() in output for term in expected_keywords):
        return "Wrong"
    if any(term.casefold() in output for term in forbidden_keywords):
        return "Wrong"
    return "Correct"


@pytest.mark.parametrize("case", load_test_cases(), ids=lambda case: case["id"])
def test_ai_output(case):
    if not isinstance(case["ai_output"], str) or not case["ai_output"].strip():
        pytest.skip("Paste this case's AI response into ai_output to run the check")

    result = evaluate_output(
        case["ai_output"],
        case["expected_keywords"],
        case.get("forbidden_keywords"),
    )
    assert result == "Correct", f"{case['id']} failed for question: {case['question']}"


def test_missing_expected_keyword_is_rejected():
    assert evaluate_output("Soft cotton tee", ["cotton", "available in blue"]) == "Wrong"


def test_forbidden_keyword_is_rejected_case_insensitively():
    assert evaluate_output("This item is FINAL SALE", ["sale"], ["final sale"]) == "Wrong"


@pytest.mark.parametrize("invalid_output", ["", "   ", None, 12])
def test_empty_or_non_text_output_is_rejected(invalid_output):
    assert evaluate_output(invalid_output, ["shirt"]) == "Wrong"
