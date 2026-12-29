FALLBACK = "Insufficient information to determine."

def test_case_prompt(requirement: str) -> str:
    return f"""ROLE: You are a senior functional tester.
INSTRUCTIONS: Write test cases for the requirement below.
Cover one valid case, one invalid case and one boundary case.
CONTEXT: <requirement>{requirement}</requirement>
EXAMPLE: {{"title": "Reject empty email", "steps": ["Leave email blank", "Submit"],
"expected": "An error is shown", "kind": "invalid"}}
PARAMETERS: Use only facts in the requirement. If a value is missing,
write exactly "{FALLBACK}"
OUTPUT: JSON only, shaped as {{"cases": [...]}}.
TONE: Technical and brief."""
