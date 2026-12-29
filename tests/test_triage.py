from langgraph.types import Command
from ailab.triage import build

def start(results, tickets):
    outcomes = iter(results)
    def create_ticket(name):
        tickets.append(name)
        return "QA-1"
    app = build(lambda name: next(outcomes), create_ticket)
    config = {"configurable": {"thread_id": "run-1"}}
    return app, config, app.invoke({"test": "checkout"}, config)

def test_fail_then_pass_is_flaky():
    _, _, state = start([False, True], [])
    assert (state["verdict"], state["runs"]) == ("flaky", 2)

def test_retries_stop_at_three_and_wait_for_a_person():
    tickets = []
    app, config, state = start([False] * 9, tickets)
    assert state["runs"] == 3
    assert "__interrupt__" in state and tickets == []
    final = app.invoke(Command(resume=True), config)
    assert final["ticket"] == "QA-1" and tickets == ["checkout"]

def test_a_no_creates_nothing():
    tickets = []
    app, config, _ = start([False] * 3, tickets)
    assert app.invoke(Command(resume=False), config)["ticket"] == "declined"
    assert tickets == []
