"""
Tools package initialization.
Exports the public interface for the AI Agent.
"""

from .base import get_tool_schemas, execute_tool, get_langchain_tools, get_llm
from .scheduler import tool_get_schedule, tool_add_event
from .summarizer import tool_summarize_chat
from .memory import tool_save_memory, tool_get_memories
from .web import tool_read_link

# The actual list to be used by the agent can be derived from the registry 
# or explicitly exported here.
# For now, base.py's TOOLS registry manages them, 
# but we must import the modules so decorators run.

__all__ = ["get_tool_schemas", "execute_tool", "get_langchain_tools", "get_llm"]
