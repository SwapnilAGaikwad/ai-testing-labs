import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

def ask(prompt: str, system: str = "You are a precise QA assistant.",
        temperature: float = 0) -> str:
    client = OpenAI(api_key=os.environ["GROQ_API_KEY"],
                    base_url="https://api.groq.com/openai/v1")
    reply = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
        temperature=temperature,
        messages=[{"role": "system", "content": system},
                  {"role": "user", "content": prompt}],
    )
    return reply.choices[0].message.content or ""

if __name__ == "__main__":
    print(ask("Name three boundary values for a field that accepts 1 to 100."))
