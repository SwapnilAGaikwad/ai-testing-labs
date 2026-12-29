import json
import os
from pathlib import Path
import pytest
from ailab.checks import rule_check
from ailab.llm import ask
from ailab.rag import answer

GOLDEN = json.loads(Path("data/golden.json").read_text())

def test_checker_fails_a_confident_wrong_answer():
    row = GOLDEN[0]
    wrong = "You have 60 days to request a refund."
    assert rule_check(wrong, row["must"], row["never"]) == ["missing: 30", "forbidden: 60"]

@pytest.mark.live
@pytest.mark.skipif(not os.getenv("GROQ_API_KEY"), reason="no GROQ_API_KEY")
@pytest.mark.parametrize("row", GOLDEN, ids=lambda r: r["q"])
def test_golden(row):
    result = answer(row["q"], ask)
    assert rule_check(result["answer"], row["must"], row["never"]) == []
