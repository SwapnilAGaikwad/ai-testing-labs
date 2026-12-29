import os
import pytest
from deepeval import assert_test
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric
from deepeval.test_case import LLMTestCase
from ailab.judge import GroqJudge
from ailab.llm import ask
from ailab.rag import answer

pytestmark = [pytest.mark.live,
              pytest.mark.skipif(not os.getenv("GROQ_API_KEY"), reason="no GROQ_API_KEY")]

def test_refund_answer_is_grounded():
    question = "How long do approved refunds take?"
    result = answer(question, ask)
    case = LLMTestCase(input=question, actual_output=result["answer"],
                       retrieval_context=result["context"])
    judge = GroqJudge()
    assert_test(case, [AnswerRelevancyMetric(threshold=0.7, model=judge, async_mode=False),
                       FaithfulnessMetric(threshold=0.8, model=judge, async_mode=False)],
                run_async=False)
