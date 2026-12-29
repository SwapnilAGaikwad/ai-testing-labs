from typing import Callable, TypedDict
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt

MAX_RUNS = 3

class State(TypedDict, total=False):
    test: str
    runs: int
    passed: bool
    verdict: str
    ticket: str

def build(run_test: Callable[[str], bool], create_ticket: Callable[[str], str]):
    def execute(state: State):
        return {"passed": run_test(state["test"]), "runs": state.get("runs", 0) + 1}

    def route(state: State):
        if state["passed"] or state["runs"] >= MAX_RUNS:
            return "judge"
        return "execute"

    def judge(state: State):
        if not state["passed"]:
            return {"verdict": "bug"}
        return {"verdict": "pass" if state["runs"] == 1 else "flaky"}

    def approve(state: State):
        ok = interrupt(f"Create a ticket for {state['test']}?")
        return {"ticket": create_ticket(state["test"]) if ok else "declined"}

    graph = StateGraph(State)
    graph.add_node("execute", execute)
    graph.add_node("judge", judge)
    graph.add_node("approve", approve)
    graph.add_edge(START, "execute")
    graph.add_conditional_edges("execute", route, ["execute", "judge"])
    graph.add_conditional_edges(
        "judge", lambda s: "approve" if s["verdict"] == "bug" else END, ["approve", END])
    graph.add_edge("approve", END)
    return graph.compile(checkpointer=InMemorySaver())
