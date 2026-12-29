import asyncio
import pytest
from fastmcp import Client
from fastmcp.exceptions import ToolError
from ailab.mcp_server import mcp

def call(name, args):
    async def go():
        async with Client(mcp) as client:
            return (await client.call_tool(name, args)).data
    return asyncio.run(go())

def test_finds_a_case_by_id():
    assert call("get_case", {"case_id": "TC-1"})["module"] == "refunds"

def test_error_names_the_valid_ids():
    with pytest.raises(ToolError, match="TC-1"):
        call("get_case", {"case_id": "TC-99"})

def test_limit_zero_is_rejected():
    with pytest.raises(ToolError, match="between 1 and 20"):
        call("search_cases", {"text": "refund", "limit": 0})
