from typing import Callable, Literal
from pydantic import BaseModel, Field
from ailab.prompts import test_case_prompt

class TestCase(BaseModel):
    __test__ = False  # stops pytest from collecting this class
    title: str = Field(min_length=5)
    steps: list[str] = Field(min_length=1)
    expected: str
    kind: Literal["valid", "invalid", "boundary"]

class Suite(BaseModel):
    cases: list[TestCase] = Field(min_length=3)

def generate_cases(requirement: str, ask: Callable[[str], str]) -> Suite:
    raw = ask(test_case_prompt(requirement))
    return Suite.model_validate_json(raw)
