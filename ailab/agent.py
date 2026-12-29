from langchain.agents import create_agent
from langchain.tools import tool

@tool
def pass_rate(passed: int, total: int) -> str:
    """Work out a test pass rate. Use for any pass-rate question."""
    if total <= 0:
        return "ERROR: total must be above 0. Ask the user for the total."
    return f"{passed / total:.1%}"

def build_agent(model):
    return create_agent(model, tools=[pass_rate],
                        system_prompt="You report QA metrics. Never do arithmetic yourself.")

if __name__ == "__main__":
    from dotenv import load_dotenv
    from langchain_groq import ChatGroq
    load_dotenv()
    agent = build_agent(ChatGroq(model="openai/gpt-oss-120b", temperature=0))
    result = agent.invoke({"messages": [("user", "188 of 200 tests passed. Pass rate?")]})
    print(result["messages"][-1].text)
