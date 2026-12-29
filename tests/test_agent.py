from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from ailab.agent import build_agent, pass_rate

class ScriptedModel(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self

def test_bad_input_returns_a_readable_error():
    assert pass_rate.invoke({"passed": 5, "total": 0}).startswith("ERROR")

def test_agent_runs_the_tool():
    model = ScriptedModel(messages=iter([
        AIMessage(content="", tool_calls=[
            {"name": "pass_rate", "args": {"passed": 188, "total": 200}, "id": "1"}]),
        AIMessage(content="The pass rate is 94.0%."),
    ]))
    messages = build_agent(model).invoke({"messages": [("user", "188 of 200?")]})["messages"]
    assert [m.content for m in messages if m.type == "tool"] == ["94.0%"]
