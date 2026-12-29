import json
from pathlib import Path
from fastmcp import FastMCP
from fastmcp.exceptions import ToolError

mcp = FastMCP("test-cases")
CASES = json.loads(Path("data/cases.json").read_text())

@mcp.tool
def search_cases(text: str, limit: int = 5) -> list[dict]:
    """Find test cases whose title contains the text. Limit is 1 to 20."""
    if not 1 <= limit <= 20:
        raise ToolError("limit must be between 1 and 20")
    return [c for c in CASES if text.lower() in c["title"].lower()][:limit]

@mcp.tool
def get_case(case_id: str) -> dict:
    """Get one test case by its exact id, for example TC-1."""
    for case in CASES:
        if case["id"] == case_id:
            return case
    raise ToolError(f"No case {case_id}. Known ids: {[c['id'] for c in CASES]}")

@mcp.resource("cases://modules")
def modules() -> str:
    """List the module names."""
    return json.dumps(sorted({c["module"] for c in CASES}))

if __name__ == "__main__":
    mcp.run()
