from deepeval.models import DeepEvalBaseLLM
from ailab.llm import ask

class GroqJudge(DeepEvalBaseLLM):
    def load_model(self):
        return self

    def generate(self, prompt: str) -> str:
        return ask(prompt, system="You are a strict evaluator. Reply with JSON only.")

    async def a_generate(self, prompt: str) -> str:
        return self.generate(prompt)

    def get_model_name(self) -> str:
        return "groq-judge"
