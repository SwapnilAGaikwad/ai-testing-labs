import json
import pytest
from pydantic import ValidationError
from ailab.schema import generate_cases

def case(kind):
    return {"title": f"A {kind} age", "steps": ["Enter age", "Submit"],
            "expected": "The form responds", "kind": kind}

def test_accepts_a_complete_suite():
    fake = lambda prompt: json.dumps(
        {"cases": [case("valid"), case("invalid"), case("boundary")]})
    suite = generate_cases("Age must be 18 to 60", fake)
    assert {c.kind for c in suite.cases} == {"valid", "invalid", "boundary"}

def test_rejects_a_made_up_kind():
    fake = lambda prompt: json.dumps({"cases": [case("valid")] * 2 + [case("smoke")]})
    with pytest.raises(ValidationError):
        generate_cases("Age must be 18 to 60", fake)
